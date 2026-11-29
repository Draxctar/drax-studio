#!/usr/bin/env python3
"""Valida el contrato local de agentes. No ejecuta modelos ni consume créditos."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'productor', 'investigador-obra', 'investigador-visual',
    'investigador-tecnico', 'archivista-assets', 'guionista',
    'director-accion', 'storyboard', 'director-arte', 'artista-prompts',
    'generador-imagenes', 'generador-video', 'especialista-vfx',
    'editor', 'sonido-voz', 'marketing', 'supervisor-calidad',
}
REQUIRED_FILES = (
    'AGENTS.md', 'CLAUDE.md', 'produccion/agentes/README.md',
    'produccion/agentes/plantillas.md', 'produccion/agentes/pruebas.md',
    'produccion/contextos/sunny-rey-montana.md',
)
SECTIONS = ('## Especialidad y entrada', '## Método', '## Entrega',
            '## Criterio de aceptación', '## Colaboración')
ALLOWED_KEYS = {'name', 'description', 'model', 'permissionMode', 'tools'}

def validate(root: Path) -> tuple[list[str], int]:
    errors = []
    seen = set()
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f'Falta {relative}')
    for path in sorted((root / '.claude/agents').glob('*.md')):
        text = path.read_text(encoding='utf-8')
        parts = text.split('---', 2)
        if len(parts) != 3 or parts[0] != '':
            errors.append(f'{path.name}: cabecera ausente o mal delimitada')
            continue
        meta = {}
        for line in parts[1].strip().splitlines():
            if not line.strip():
                continue
            if ': ' not in line:
                errors.append(f'{path.name}: campo inválido {line!r}')
                continue
            key, value = line.split(': ', 1)
            if key in meta or key not in ALLOWED_KEYS:
                errors.append(f'{path.name}: campo duplicado o no admitido {key}')
            meta[key] = value
        name = meta.get('name', '')
        if name != path.stem or not re.fullmatch(r'[a-z][a-z0-9-]*', name):
            errors.append(f'{path.name}: nombre inválido')
        if name in seen:
            errors.append(f'{path.name}: nombre duplicado')
        seen.add(name)
        try:
            description = json.loads(meta.get('description', ''))
            if not isinstance(description, str) or not description.strip():
                raise ValueError('descripción vacía')
        except (ValueError, TypeError):
            errors.append(f'{path.name}: description debe ser texto entre comillas JSON válidas para YAML')
        if meta.get('model') != 'inherit':
            errors.append(f'{path.name}: modelo no heredado')
        if meta.get('permissionMode') != 'default':
            errors.append(f'{path.name}: permisos no estándar')
        for needle in (*SECTIONS, 'AGENTS.md', 'produccion/agentes/plantillas.md', 'No te autoapruebes'):
            if needle not in parts[2]:
                errors.append(f'{path.name}: falta {needle}')
        if name == 'supervisor-calidad' and meta.get('tools') != 'Read, Glob, Grep':
            errors.append('supervisor-calidad debe ser de lectura')
    if seen != EXPECTED:
        errors.append(f'Equipo incorrecto: faltan {sorted(EXPECTED-seen)}; sobran {sorted(seen-EXPECTED)}')
    return errors, len(seen)

if __name__ == '__main__':
    problems, count = validate(ROOT)
    if problems:
        print('VALIDACIÓN FALLIDA')
        for problem in problems:
            print('- ' + problem)
        sys.exit(1)
    print(f'OK: {count} perfiles, cabeceras, contratos, enlaces de arranque y permisos de revisión.')
    print('No verifica ejecución de subagentes, calidad multimedia, herramientas externas ni aprobaciones artísticas.')
