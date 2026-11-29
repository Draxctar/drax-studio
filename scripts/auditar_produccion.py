#!/usr/bin/env python3
"""Auditoría determinista y de solo lectura. No invoca agentes ni motores de IA.

Por defecto analiza una captura explícitamente parcial. --checkout verifica los
blobs fuente y las 64 imágenes contra una copia real, sin aprobar su apariencia.
Salida: 0 sin hallazgos bloqueantes; 1 con hallazgos; 2 entrada inválida.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / 'produccion/agentes/evidencia/DS-CTX-001.json'


def number(value: Any) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f'No es un número: {value!r}')
    return Fraction(str(value))


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def safe_path(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f'Ruta fuera del repositorio: {relative}')
    return path


def unique_object(pairs: list[tuple[str, Any]]) -> dict:
    out: dict = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f'Clave JSON repetida: {key}')
        out[key] = value
    return out


def load_snapshot(path: Path) -> dict:
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_object)
    for ident, ref in data.get('references', {}).items():
        if isinstance(ref, list):
            if len(ref) != 2:
                raise ValueError('Referencia compacta inválida')
            data['references'][ident] = dict(path=ref[0], git_blob_sha=ref[1])
    columns = ['clip', 'shot', 'montage_s', 'ideal_s', 'alternative_s', 'in_s', 'out_s', 'editorial_frames']
    if 'budget_columns' in data:
        if data['budget_columns'] != columns:
            raise ValueError('Columnas de presupuesto desconocidas')
        if any(not isinstance(r, list) or len(r) != len(columns) for r in data['budget']):
            raise ValueError('Fila compacta inválida')
        data['budget'] = [dict(zip(columns, row)) for row in data['budget']]
    return data


def audit(data: dict, checkout: Path | None = None) -> dict:
    if data.get('schema_version') != 1:
        raise ValueError('schema_version debe ser 1')
    for field in ('references', 'declared', 'source_blobs', 'gates'):
        if not isinstance(data.get(field), dict) or not data[field]:
            raise ValueError(f'Falta el objeto no vacío {field}')
    for field in ('budget', 'pilot', 'video_shot_ids_in_prompts'):
        if not isinstance(data.get(field), list) or not data[field]:
            raise ValueError(f'Falta la lista no vacía {field}')
    if not re.fullmatch(r'[0-9a-f]{40}', data.get('commit', '')):
        raise ValueError('Commit de origen inválido')
    fps, handle = number(data['fps']), number(data['handle_s'])
    if fps <= 0 or handle < 0:
        raise ValueError('FPS o margen inválidos')
    issues: list[dict] = []

    def flag(code: str, target: str, detail: str, severity: str = 'error') -> None:
        issues.append(dict(code=code, target=target, severity=severity, detail=detail))

    refs = data['references']
    expected_refs = {f'REF-{i:02}' for i in range(1, data['declared']['references'] + 1)}
    if set(refs) != expected_refs:
        flag('REF_SET', 'references', 'IDs ausentes o inesperados')
    paths = [ref['path'] for ref in refs.values()]
    if len(paths) != len(set(paths)):
        flag('REF_PATH_DUPLICATE', 'references', 'Dos IDs apuntan a la misma ruta')
    for ident, ref in refs.items():
        if not re.fullmatch(r'[0-9a-f]{40}', ref['git_blob_sha']):
            flag('REF_SHA', ident, 'SHA de blob inválido')
        if not Path(ref['path']).name.startswith(ident.lower() + '-'):
            flag('REF_PATH_ID', ident, 'El nombre de archivo no corresponde al ID')
        safe_path(ROOT, ref['path'])
    # Las notas no se transforman en aprobaciones automáticas.
    for conflict in data.get('approval_conflicts', []):
        if conflict['prompt_table'] != conflict['register']:
            flag('APPROVAL_CONFLICT', conflict['id'], conflict['action'])

    if checkout is not None:
        files = dict(data['source_blobs'])
        files.update({r['path']: r['git_blob_sha'] for r in refs.values()})
        for relative, expected in files.items():
            path = safe_path(checkout, relative)
            if not path.is_file():
                flag('CHECKOUT_MISSING', relative, 'Archivo ausente; no verificado')
            elif git_blob_sha(path) != expected:
                flag('CHECKOUT_STALE', relative, 'Blob distinto de la captura; renovar evidencia')

    rows = data['budget']
    by_clip: dict[str, list] = defaultdict(list)
    ids = [r['shot'] for r in rows]
    if len(ids) != len(set(ids)):
        flag('SHOT_DUPLICATE', 'budget', 'Plano duplicado')
    prompt_ids = data['video_shot_ids_in_prompts']
    if len(prompt_ids) != len(set(prompt_ids)) or set(ids) != set(prompt_ids):
        flag('VIDEO_SET', 'budget', 'La lista de planos de video no coincide con prompts')
    for row in rows:
        if not re.fullmatch(r'C\d{2}b?', row['clip']) or not re.fullmatch(r'B[A-Z]-P\d+', row['shot']):
            raise ValueError('ID de plano o clip inválido')
        by_clip[row['clip']].append(row)
        for key in ('montage_s', 'ideal_s', 'alternative_s'):
            if number(row[key]) <= 0:
                raise ValueError(f'{row["shot"]}: {key} debe ser positivo')
        if number(row['editorial_frames']) < 0 or number(row['editorial_frames']).denominator != 1:
            raise ValueError('editorial_frames debe ser un entero no negativo')
        start, end = row['in_s'], row['out_s']
        if (start is None) != (end is None):
            raise ValueError('Intervalo parcial: faltan entrada o salida')
        if start is None:
            flag('EVENT_ANCHOR', row['shot'], 'Ancla dependiente del contacto/final; medir en el render', 'review')
            continue
        start, end = number(start), number(end)
        if start < 0 or end <= start:
            raise ValueError('Intervalo vacío, negativo o invertido')
        if end - start + number(row['editorial_frames']) / fps != number(row['montage_s']):
            flag('MONTAGE_DURATION', row['shot'], 'Tramo más inserción editorial no coincide con montaje')
        if start < handle:
            flag('HEAD_HANDLE', row['shot'], 'No conserva el margen inicial', 'warning')
        for variant in ('ideal_s', 'alternative_s'):
            length = number(row[variant])
            target = f'{row["clip"]}/{row["shot"]}/{variant}'
            if end > length:
                flag('OUT_OF_RANGE', target, f'Salida {float(end):g} s supera clip de {float(length):g} s')
            elif end + handle > length:
                flag('TAIL_HANDLE', target, 'No conserva el margen final de medio segundo', 'warning')
    for clip, group in by_clip.items():
        if len({(r['ideal_s'], r['alternative_s']) for r in group}) != 1:
            flag('CLIP_DURATION_CONFLICT', clip, 'Duraciones distintas dentro del mismo clip')
        intervals = sorted((r['in_s'], r['out_s']) for r in group if r['in_s'] is not None)
        if any(a[1] > b[0] for a, b in zip(intervals, intervals[1:])):
            flag('CLIP_OVERLAP', clip, 'Tramos solapados; justificar reutilización antes de aceptar')
    montage = sum((number(r['montage_s']) for r in rows), Fraction())
    for key, actual in (('video_shots', len(rows)), ('clips', len(by_clip)), ('video_montage_s', montage)):
        if actual != number(data['declared'][key]):
            flag('COUNT_MISMATCH', key, f'Observado {actual}; declarado {data["declared"][key]}')
    pilot = data['pilot']
    if len({p['id'] for p in pilot}) != len(pilot):
        flag('PILOT_DUPLICATE', 'pilot', 'Plano duplicado')
    pilot_refs = set()
    for shot in pilot:
        if shot['plan'] not in ('still', 'video') or number(shot['duration_s']) <= 0:
            raise ValueError('Tipo o duración del piloto inválidos')
        for ident in shot['refs']:
            pilot_refs.add(ident)
            if ident not in refs:
                flag('PILOT_REFERENCE_MISSING', shot['id'], ident)
    pilot_seconds = sum(p['duration_s'] for p in pilot)
    if pilot_seconds != data['declared']['pilot_s']:
        flag('PILOT_DURATION', 'pilot', 'No coincide con el total declarado')
    unresolved = [i for i in data.get('manual_findings', []) if i['status'] != 'cerrado']
    return {
        'schema_version': 1, 'commit': data['commit'],
        'evidence_mode': ('checkout_inconsistent' if any(i['code'].startswith('CHECKOUT_') for i in issues) else 'checkout_hash_verified') if checkout is not None else 'snapshot_metadata',
        'limitations': ['No se han invocado subagentes independientes.', 'No inspecciona píxeles, renders, canon completo ni licencias.', 'Pasar tests del código no aprueba material artístico.', 'Las anclas de contacto requieren medición; no se inventan tiempos.'],
        'counts': {'references': len(refs), 'video_shots': len(rows), 'clips': len(by_clip), 'video_montage_s': float(montage), 'nominal_generated_s': sum(g[0]['ideal_s'] for g in by_clip.values()), 'clip_duration_distribution': dict(sorted(Counter(str(g[0]['ideal_s']) for g in by_clip.values()).items())), 'pilot_shots': len(pilot), 'pilot_seconds': pilot_seconds, 'pilot_references': len(pilot_refs)},
        'gates': data['gates'],
        'g2_recorded_approved': data['gates'].get('G2') == 'aprobada',
        'video_generation_authorized': False,  # Este auditor nunca concede autorización de gasto ni aprobación G2.
        'issues': issues, 'manual_review_pending': unresolved,
        'has_blocking_findings': any(i['severity'] == 'error' for i in issues) or any(i['severity'] in ('mayor', 'crítico') for i in unresolved)
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', type=Path, default=DEFAULT)
    parser.add_argument('--checkout', type=Path, help='Contrastar bytes contra el repositorio; no se hacen descargas')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        result = audit(load_snapshot(args.snapshot), args.checkout)
        text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text, encoding='utf-8')
        print(text, end='')
        return int(result['has_blocking_findings'])
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        print(f'ENTRADA NO VERIFICABLE: {exc}', file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
