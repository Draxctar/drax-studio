# Storyboard por columnas (ekonte) de «La llegada» (Shadow Slave, caps. 1–3) · Drax Studio · storyboard
# Lee el guion v2 (data.py, extra_act.py, extra_snd.py, extra_doc.py) y los fotogramas, y genera:
#   ekonte.html -> PDF (Chrome headless) y STORYBOARD-LA-LLEGADA.tsv
# Uso: python3 ekonte.py [--pdf]
#   Variables: DESGLOSE (carpeta con data.py…), FRAMES (fotogramas-ordenados), OUT (carpeta de salida)
import sys, os, re, html, base64, io, csv, glob, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('DESGLOSE', '/mnt/project-files/drax-studio/produccion/herramientas/desglose')
FR = os.environ.get('FRAMES', '/mnt/project-files/entregas/la-llegada-v2/fotogramas-ordenados')
OUT = os.environ.get('OUT', HERE)
sys.path.insert(0, SRC); sys.path.insert(0, HERE)
import data
from extra_act import ACT
from extra_snd import SND
from extra_doc import DECIS, FRAMES_NEW
from ekonte_cam import CAM_ADD, CAM_SET, IMPORTANT, MIN_DUR, WPS, WPS_DEFAULT, DEC_SHORT, UPD
from PIL import Image

e = html.escape
PROBLEMAS = []
KTAG = {'d': 'diálogo', 'fc': 'F.C.', 'p': 'pensamiento V.O.', 'h': 'Hechizo V.O.', 'n': 'narrador V.O.'}

# ---------- utilidades ----------
def nrm(t): return re.sub(r'\W', '', t.lower())
def quotes(d): return re.findall(r'"([^"]+)"', d)
def qmatch(line, q):
    ln = nrm(line)
    if not ln: return False
    if nrm(q) == ln: return True
    if '…' in q:
        frags = [nrm(f) for f in q.split('…') if nrm(f)]
        if len(''.join(frags)) < 6: return False
        pos = 0
        for f in frags:
            p = ln.find(f, pos)
            if p < 0: return False
            pos = p + len(f)
        return True
    return False
def words(t): return len(re.findall(r'\w+', t))
def r05(x): return max(1.0, round(x * 2) / 2)
def mmss(s): return f'{int(s // 60)}:{s % 60:04.1f}'.replace('.', ',')
def mmss0(s): return f'{int(s // 60)}:{int(round(s % 60)):02d}' if round(s % 60) < 60 else f'{int(s // 60) + 1}:00'
def strip_cit(t):
    t = upd(t)
    t = re.sub(r'\s*✅\s*(\(cap\. \d+\)\s*)?«[^»]*»', '', t)
    t = re.sub(r'\s*✅\s*\(texto:[^)]*\)', '', t)
    t = t.replace('✅', '').replace(' ,', ',').replace(' .', '.').replace(' ;', ';')
    return re.sub(r'\s+', ' ', t).strip()
ABBR = [('Gran plano general', 'GPG'), ('Plano general', 'PG'), ('plano general', 'PG'),
        ('Plano medio corto', 'PMC'), ('plano medio corto', 'PMC'), ('Plano medio amplio', 'PMA'),
        ('Plano medio', 'PM'), ('plano medio', 'PM'), ('Primer plano corto', 'PP corto'),
        ('Primer plano', 'PP'), ('primer plano', 'PP'), ('Plano detalle', 'Detalle'), ('Plano de reacción', 'Plano de reacción')]
def abbr(t):
    for a, b in ABBR: t = t.replace(a, b)
    return t
def upd(t):
    for a, b in UPD: t = t.replace(a, b)
    return t
def fx(t):
    t = e(upd(t))
    return t.replace('◇', '<span class="dz">◇</span>')

# ---------- fotogramas ----------
def frame_file(code):
    name = {'C11 I': 'C11 Inicial', 'C11 F': 'C11 Final', 'C24B': 'C24 B'}.get(code, code)
    fs = glob.glob(os.path.join(FR, name + ' *.png'))
    return fs[0] if fs else None
_thumbs = {}
def thumb(path):
    if path not in _thumbs:
        im = Image.open(path).convert('RGB'); im.thumbnail((640, 360))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=72, optimize=True)
        _thumbs[path] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return _thumbs[path]

# ---------- sonidos por corte ----------
def snd_codes(toma):
    if toma.strip() == 'toda': return ['*']
    if '→' in toma:
        a, b = [x.strip() for x in toma.split('→', 1)]
        return [b] if b in CODES else [a]
    return [x.strip() for x in re.split(r'\s*[/–,]\s*', toma) if x.strip()]
def clean_prop(t):
    t = re.sub(r',?\s*prop\.', '', t); t = re.sub(r'\s*\(\s*\)', '', t)
    return re.sub(r'\s*·\s*Voz:.*$', '', t).strip()
def short(t, n=80):
    t = clean_prop(t)
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
CODES = {it[1] for sc in data.SC for it in sc['items'] if it[0] in 'TRN'}
SNDBY = {}
for scn, rows in SND.items():
    for toma, desc, code, how in rows:
        if code.startswith('Voz') or code.startswith('Voces'): continue
        for c in snd_codes(toma):
            SNDBY.setdefault((scn, c), []).append((clean_prop(code), short(desc, 70)))

# ---------- cortes ----------
STATE = {'T': 'existe', 'R': 'rehacer', 'N': 'falta'}
NEWDESC = {a: c for a, b, c in FRAMES_NEW}
scenes = []
for s in data.SC:
    cuts = []; heads = []
    for it in s['items']:
        k = it[0]
        if k == 'H': heads.append(it[1]); continue
        if k in 'TRN':
            c = dict(code=it[1], st=STATE[k], note=(it[2] if k != 'T' else ''), heads=heads, items=[], scene=s['n'])
            heads = []
            if k == 'N': c['items'].append(('A', it[2]))
            cuts.append(c); continue
        if not cuts:
            PROBLEMAS.append(f'Escena {s["n"]}: elemento antes del primer corte: {it}'); continue
        cuts[-1]['items'].append(it)
    if heads: PROBLEMAS.append(f'Escena {s["n"]}: encabezado sin corte detrás: {heads}')
    scenes.append(dict(n=s['n'], title=s['title'], cuts=cuts))

# ---------- tiempos de la tabla de actuación ----------
def row_codes(m):
    if m.startswith('C11 I / C11 F'): return ['C11 I', 'C11 F']
    toks = m.split()
    if '→' in toks:
        nxt = toks[toks.index('→') + 1]
        if re.match(r'^(C\d+\w*|N\d+)$', nxt): return [nxt]
    return [toks[0]]
BEATS = {}
for scn, a in ACT.items():
    BEATS[scn] = [dict(m=r[0], dice=r[1], sub=r[2], body=r[3], lis=r[4], cam=r[5], codes=row_codes(r[0]), has_d=('"' in r[1] or 'HECHIZO' in r[1])) for r in a['rows']]
# ---------- paneles ----------
def kw(t): return {w for w in re.findall(r'\w+', t.lower()) if len(w) >= 4}
def overlap(txt, b): return len(kw(txt) & kw(b['body'] + ' ' + b['lis'] + ' ' + b['sub']))
ALLBEATS = [dict(b, scn=scn) for scn in sorted(BEATS) for b in BEATS[scn]]
def build_panels(stolen):
    """stolen: {(scn, momento): código del corte donde el guion pone esas líneas}"""
    newly = {}
    for sc_ in scenes:
        for cut in sc_['cuts']:
            beats = [b for b in ALLBEATS if (cut['code'] in b['codes'] and (b['scn'], b['m']) not in stolen) or stolen.get((b['scn'], b['m'])) == cut['code']]
            if not beats:
                beats = [dict(m=cut['code'], dice='—', sub='', body='', lis='', cam='', codes=[cut['code']], has_d=False, scn=sc_['n'])]
            for b in beats: used_beats.add((b['scn'], b['m']))
            pans = [dict(beats=[b], items=[]) for b in beats]
            cb = 0; buf = []  # acciones entre dos frases: se deciden al ver a qué momento va la frase siguiente
            def flush(to):
                for a in buf: pans[to]['items'].append(a)
                buf.clear()
            for it in cut['items']:
                k = it[0]
                if k == 'D':
                    m = None
                    if not it[4].startswith('('):
                        for j in range(cb, len(beats)):
                            if any(qmatch(it[4], q) for q in quotes(beats[j]['dice'])) or (it[2] == 'h' and 'HECHIZO' in beats[j]['dice']):
                                m = j; break
                        if m is None:
                            other = [b for b in ALLBEATS if b['scn'] == sc_['n'] and any(qmatch(it[4], q) for q in quotes(b['dice']))]
                            if other: newly[(other[0]['scn'], other[0]['m'])] = cut['code']
                            PROBLEMAS.append(f'{cut["code"]}: la línea «{it[4][:50]}» ({it[1]}) está en este corte en el guion, pero la tabla de actuación la pone en «{other[0]["m"]}»' if other else f'{cut["code"]}: la línea «{it[4][:50]}» ({it[1]}) no tiene momento en la tabla de actuación')
                    if m is not None and m != cb and buf:
                        # cada acción pendiente va con el momento cuya actuación se le parece más (empate: el anterior)
                        for a in buf:
                            to = m if overlap(a[1], beats[m]) > overlap(a[1], beats[cb]) else cb
                            pans[to]['items'].append(a)
                        buf.clear()
                    else:
                        flush(cb)
                    cb = m if m is not None else cb
                    pans[cb]['items'].append(it)
                elif k == 'A':
                    p = pans[cb]
                    hd = any(x[0] == 'D' for x in p['items']); ha = any(x[0] == 'A' for x in p['items']) or bool(buf)
                    if cb + 1 < len(beats) and not beats[cb + 1]['has_d'] and (hd or (ha and not beats[cb]['has_d'])):
                        flush(cb); cb += 1; pans[cb]['items'].append(it)
                    elif hd and cb + 1 < len(beats):
                        buf.append(it)
                    elif not hd and p['items'] and cb + 1 < len(beats) and beats[cb + 1]['has_d'] and overlap(it[1], beats[cb + 1]) > overlap(it[1], beats[cb]):
                        flush(cb); cb += 1; pans[cb]['items'].append(it)
                    else:
                        flush(cb); pans[cb]['items'].append(it)
                else:
                    flush(cb); pans[cb]['items'].append(it)
            flush(cb)
            out = []
            for i, p in enumerate(pans):
                if p['items']: out.append(p)
                elif out: out[-1]['beats'] += p['beats']
                else:
                    nxt = next((q for q in pans[i + 1:] if q['items']), None)
                    if nxt: nxt['beats'] = p['beats'] + nxt['beats']
            if not out: out = [dict(beats=beats, items=[])]
            cut['panels'] = out
    return newly
used_beats = set()
_p0 = len(PROBLEMAS)
stolen = build_panels({})
if stolen:
    del PROBLEMAS[_p0:]  # se repiten en la segunda pasada
    used_beats = set()
    build_panels(stolen)
    for (scn, m), code in stolen.items(): PROBLEMAS.append(f'Escena {scn}: el momento «{m}» de la tabla de actuación cae en {code} en el guion (sus líneas están después de la toma {code}); se usa allí')
for scn, bs in BEATS.items():
    for b in bs:
        if (scn, b['m']) not in used_beats:
            PROBLEMAS.append(f'Escena {scn}: el momento «{b["m"]}» de la tabla de actuación no corresponde a ningún corte del guion')

# ---------- duraciones ----------
def is_imp(t): return any(x in t for x in IMPORTANT)
def is_establishing(cut): return any('CONTINÚA' not in h for h in cut['heads']) and cut['heads']
for sc_ in scenes:
    for cut in sc_['cuts']:
        prev = None  # (who, txt) de la última línea del corte
        first_voice_done = False
        for pi, p in enumerate(cut['panels']):
            t = 0.0; voiced = False; pending_mid = 0; notes = []
            for it in p['items']:
                k = it[0]
                if k == 'A':
                    if voiced: pending_mid += 1
                    else: t += 2.0
                elif k == 'P':
                    t += max(4.0, len(it[1]) / 15); voiced = True
                elif k == 'X':
                    if 'NEGRO' in it[1]: t += 1.5 if 'SIN GOLPE' in it[1] else 1.0
                elif k == 'D':
                    who, kd, par, txt = it[1:5]
                    if not first_voice_done:
                        lead = (2.0 if is_establishing(cut) else 1.5)
                        if cut['code'] in ('C07', 'C32'): lead = 1.0
                        # el tiempo de imagen que ya han dado las acciones cuenta como espera
                        gap = max(0.0, lead - t)
                        first_voice_done = True
                    elif prev is None:
                        gap = 0.5
                    else:
                        gap = 0.5 if prev[0] != who else 0.3
                        if is_imp(prev[1]) or prev[2] == 'n': gap = max(gap, 1.0)
                    gap += 1.0 * pending_mid; pending_mid = 0
                    if txt.startswith('('): sp = 1.0
                    else: sp = words(txt) / WPS.get(who, WPS_DEFAULT)
                    if kd == 'h': sp += 1.5  # cola de brillo del Hechizo (SS-SND-22 A)
                    t += gap + sp; voiced = True; prev = (who, txt, kd)
            if voiced:
                t += 1.0 * pending_mid
                if pi == len(cut['panels']) - 1 and not pending_mid: t += 0.5
                if prev and pi == len(cut['panels']) - 1 and (is_imp(prev[1]) or prev[2] == 'n') and not pending_mid: t += 0.5
            mn = max(MIN_DUR.get(b['m'], 0) for b in p['beats'])
            p['dur'] = r05(max(t, mn, 1.0))
        cut['dur'] = sum(p['dur'] for p in cut['panels'])

# tiempo corrido
T = 0.0
for sc_ in scenes:
    sc_['start'] = T
    for cut in sc_['cuts']:
        cut['start'] = T
        for p in cut['panels']:
            p['start'] = T; T += p['dur']
    sc_['dur'] = T - sc_['start']
TOTAL = T

# estimación del guion (build.py) para comparar
def dur_guion(items):
    t = 0
    for it in items:
        if it[0] in 'TNR': t += 2
        if it[0] == 'A': t += 1.5
        if it[0] == 'D': t += 1.0 if it[4].startswith('(') else max(1.2, len(it[4].split()) / 2.3) + 0.9
        if it[0] == 'P': t += max(4, len(it[1]) / 15)
    return t
EST = {s['n']: int(dur_guion(s['items'])) for s in data.SC}

# ---------- comprobaciones con el guion de voz ----------
VOZ = '/mnt/project-files/entregas/la-llegada-v2/guion/VOZ-LA-LLEGADA.tsv'
if os.path.exists(VOZ):
    rows = list(csv.DictReader(open(VOZ, encoding='utf-8'), delimiter='\t'))
    mine = [(c['code'], it[1], it[4]) for s in scenes for c in s['cuts'] for p in c['panels'] for it in p['items'] if it[0] == 'D']
    if len(rows) != len(mine): PROBLEMAS.append(f'Guion de voz: {len(rows)} líneas en el TSV y {len(mine)} en el guion')
    for r, (code, who, txt) in zip(rows, mine):
        if r['texto'] != txt or r['quien'] != who: PROBLEMAS.append(f'Guion de voz, línea {r["n"]}: no coincide con el guion ({r["quien"]}: {r["texto"][:40]} / {who}: {txt[:40]})')
        if r['toma'] != code: PROBLEMAS.append(f'Guion de voz, línea {r["n"]}: toma {r["toma"]} en el TSV, {code} en el storyboard')
        if r['toma'] and r['toma'] not in [c['code'] for s in scenes for c in s['cuts']]: PROBLEMAS.append(f'Guion de voz, línea {r["n"]}: la toma {r["toma"]} no existe en el guion')
for s in scenes:
    for c in s['cuts']:
        if c['st'] != 'falta' and c['code'] != 'C07' and not frame_file(c['code']):
            PROBLEMAS.append(f'{c["code"]}: marcado como existente pero no hay archivo de fotograma')
codes_all = [c['code'] for s in scenes for c in s['cuts']]
for f in sorted(glob.glob(os.path.join(FR, '*.png'))):
    b = os.path.basename(f)
    if not any(frame_file(c) == f for c in codes_all): PROBLEMAS.append(f'Fotograma sin corte en el guion: {b}')

# ---------- HTML ----------
def img_cell(cut, first):
    code = cut['code']
    if not first:
        return f'<div class="contimg">↳ sigue {e(code)}<br><span>mismo corte, cambia el encuadre</span></div>'
    if code == 'C07':
        return '<div class="ph black"><b>NEGRO</b><span>Lo hace el montaje: negro total con el subtítulo plata del Hechizo.</span></div>'
    if cut['st'] == 'falta':
        d = cut['note']
        d = d if len(d) <= 230 else d[:230].rsplit(' ', 1)[0] + '…'
        return f'<div class="ph"><b>FALTA</b><span>{fx(d)}</span></div>'
    f = frame_file(code)
    tag = f'<i class="redo">REHACER</i>' if cut['st'] == 'rehacer' else ''
    why = f'<div class="why"><b>Rehacer:</b> {fx(cut["note"])}.</div>' if cut['st'] == 'rehacer' else ''
    return f'<div class="th"><img src="{thumb(f)}">{tag}</div>{why}'

def action_cell(cut, p, first):
    out = []
    cams = []
    for b in p['beats']:
        c = CAM_SET.get(b['m'], b['cam'])
        if c and c not in cams: cams.append(c)
    cam = ' → '.join(abbr(c) for c in cams)
    adds = [CAM_ADD[b['m']] for b in p['beats'] if b['m'] in CAM_ADD]
    camhtml = f'<div class="cam"><b>Cámara:</b> {fx(cam) if cam else "—"}' + ''.join(f' <span class="dzc">◇ {fx(a)}</span>' for a in adds) + '</div>'
    out.append(camhtml)
    for it in p['items']:
        if it[0] == 'A': out.append(f'<p class="a">{fx(it[1])}</p>')
        elif it[0] == 'X': out.append(f'<p class="x">{e(it[1])}</p>')
    acts = []
    for b in p['beats']:
        bd = strip_cit(b['body']); li = strip_cit(b['lis'])
        if bd and bd != '—': acts.append(f'<b>Actúa:</b> {fx(bd)}')
        if li and li != '—': acts.append(f'<b>Escucha:</b> {fx(li)}')
    if acts: out.append('<div class="actg">' + ' '.join(acts) + '</div>')
    return ''.join(out)

def voice_cell(cut, p, first):
    out = []
    for it in p['items']:
        if it[0] == 'D':
            who, kd, par, txt = it[1:5]
            parh = f' <span class="par">{e(par)}</span>' if par else ''
            if txt.startswith('('):
                out.append(f'<div class="v k{kd}"><span class="vt">{KTAG[kd]}</span> <b>{e(who)}</b>{parh} <span class="nt">{e(txt)}</span></div>')
            else:
                out.append(f'<div class="v k{kd}"><span class="vt">{KTAG[kd]}</span> <b>{e(who)}</b>{parh}<div class="tx">{e(txt)}</div></div>')
        elif it[0] == 'P':
            out.append('<div class="v scr"><span class="vt">EN PANTALLA</span> <b>runas del Hechizo</b> <span class="par">(texto literal de la novela; lo rotula el editor)</span><div class="tx">' + '<br>'.join(e(l) for l in it[1].split('\n')) + '</div></div>')
    if first:
        sn = SNDBY.get((cut['scene'], cut['code']), [])
        if sn: out.append('<div class="snd">' + ' · '.join(f'<b>{e(c)}</b> {e(d)}' for c, d in sn) + '</div>')
    return ''.join(out) or '<span class="nt">— (sin voz)</span>'

def scene_snd_all(n):
    sn = SNDBY.get((n, '*'), [])
    return ' · '.join(f'{c} {d}' for c, d in sn)

rows_html = []; tsv = []
for sc_ in scenes:
    sub = f'<span class="ssub">escena {mmss0(sc_["dur"])} · empieza en {mmss0(sc_["start"])}</span>'
    rows_html.append(f'<tr class="sch"><td colspan="5"><b>ESCENA {sc_["n"]}.</b> {e(sc_["title"])} {sub}' + (f'<div class="sall">Toda la escena: {e(scene_snd_all(sc_["n"]))}</div>' if scene_snd_all(sc_['n']) else '') + '</td></tr>')
    for cut in sc_['cuts']:
        for h in cut['heads']:
            rows_html.append(f'<tr class="hd"><td colspan="5">{e(h)}</td></tr>')
        n = len(cut['panels'])
        for pi, p in enumerate(cut['panels']):
            first = pi == 0
            st = {'existe': '', 'rehacer': '<i class="st r">REHACER</i>', 'falta': '<i class="st f">FALTA</i>'}[cut['st']]
            code = f'<div class="code">{e(cut["code"])}</div>{st}' if first else f'<div class="code small">{e(cut["code"])}</div>'
            pan = f'<div class="pn">panel {pi + 1}/{n}</div>' if n > 1 else ''
            secs = f'<div class="sec">{p["dur"]:.1f}'.replace('.', ',') + ' s</div>' + f'<div class="tc">inicio {mmss(p["start"])}</div>'
            if first and n > 1: secs += f'<div class="ct">corte: {cut["dur"]:.1f}'.replace('.', ',') + ' s</div>'
            cls = 'first' if first else 'cont'
            rows_html.append(f'<tr class="p {cls} {cut["st"]}"><td class="c1">{code}{pan}</td><td class="c2">{img_cell(cut, first)}</td><td class="c3">{action_cell(cut, p, first)}</td><td class="c4">{voice_cell(cut, p, first)}</td><td class="c5">{secs}</td></tr>')
            # TSV
            cams = []
            for b in p['beats']:
                c = CAM_SET.get(b['m'], b['cam'])
                if c and c not in cams: cams.append(abbr(c))
            adds = [CAM_ADD[b['m']] for b in p['beats'] if b['m'] in CAM_ADD]
            acc = upd(' '.join(it[1] for it in p['items'] if it[0] in 'AX'))
            vo = ' | '.join((f'{it[1]} [{KTAG[it[2]]}]{(" " + it[3]) if it[3] else ""}: {it[4]}') if it[0] == 'D' else ('EN PANTALLA: ' + it[1].replace('\n', ' / ')) for it in p['items'] if it[0] in 'DP')
            tsv.append([cut['code'], f'{pi + 1}/{n}', sc_['n'], cut['st'], ('Cámara: ' + ' → '.join(cams) + ''.join(' ◇ ' + a for a in adds) + '. Acción: ' + acc).strip(), vo, f'{p["dur"]:.1f}', mmss(p['start'])])
    rows_html.append(f'<tr class="subt"><td colspan="4">Subtotal escena {sc_["n"]} · {len(sc_["cuts"])} cortes, {sum(len(c["panels"]) for c in sc_["cuts"])} paneles · estimación del guion {mmss0(EST[sc_["n"]])}</td><td>{mmss0(sc_["dur"])}</td></tr>')

# ---------- portada ----------
allc = [c for s in scenes for c in s['cuts']]
nE = sum(1 for c in allc if c['st'] == 'existe'); nR = sum(1 for c in allc if c['st'] == 'rehacer'); nF = sum(1 for c in allc if c['st'] == 'falta')
npan = sum(len(c['panels']) for c in allc)
nlin = sum(1 for c in allc for p in c['panels'] for it in p['items'] if it[0] == 'D')
sumrows = ''.join(
    f'<tr><td>{s["n"]}</td><td>{e(s["title"])}</td><td>{len(s["cuts"])}</td><td>{sum(1 for c in s["cuts"] if c["st"]=="existe")}</td><td class="rr">{", ".join(c["code"] for c in s["cuts"] if c["st"]=="rehacer") or "—"}</td><td class="ff">{", ".join(c["code"] for c in s["cuts"] if c["st"]=="falta") or "—"}</td><td>{sum(len(c["panels"]) for c in s["cuts"])}</td><td>{mmss0(s["start"])}</td><td><b>{mmss0(s["dur"])}</b></td><td>{mmss0(EST[s["n"]])}</td></tr>'
    for s in scenes)
sumrows += f'<tr class="tot"><td></td><td>Total</td><td>{len(allc)}</td><td>{nE}</td><td class="rr">{nR}</td><td class="ff">{nF}</td><td>{npan}</td><td></td><td><b>{mmss0(TOTAL)}</b></td><td>{mmss0(sum(EST.values()))}</td></tr>'
assert len(DEC_SHORT) == len(DECIS)
dec_ap = ''.join(f'<li>{fx(x)}</li>' for x in DEC_SHORT)

cover = f'''<section class="cover">
<p class="k">SHADOW SLAVE · DRAX STUDIO · STORYBOARD v2</p>
<h1>La llegada</h1>
<p class="sub">Storyboard por columnas (ekonte) · caps. 1–3 de <i>Shadow Slave</i>, de Guiltythree</p>
<p class="meta">30 de noviembre de 2026 · storyboard (agente del estudio) · fuente: guion v2 (data.py), tablas de actuación y de sonido, decisiones aprobadas por Luis hoy · {len(allc)} cortes en {npan} paneles · {nlin} líneas de voz · duración estimada <b>{mmss0(TOTAL)}</b></p>
<div class="cols">
<div class="colL">
<h2>Cortes</h2>
<p class="big3"><span class="b e">{nE} existen</span> <span class="b r">{nR} rehacer</span> <span class="b f">{nF} faltan</span></p>
<p class="note">«Existen» incluye C07, que es negro de montaje (no lleva fotograma). Rehacer: {", ".join(c["code"] for c in allc if c["st"]=="rehacer")}. Faltan: {", ".join(c["code"] for c in allc if c["st"]=="falta")}. Opcionales que no están en el guion: C01b, C02b, C22c.</p>
<h2>Duración por escena</h2>
<table class="sum"><tr><th>Esc.</th><th>Título</th><th>Cortes</th><th>Existen</th><th>Rehacer</th><th>Faltan</th><th>Paneles</th><th>Empieza</th><th>Dura</th><th>Guion</th></tr>{sumrows}</table>
<p class="note">«Guion» = la estimación del guion v2 (build.py: 2 s por toma, 1,5 s por acción, palabras / 2,3 + 0,9 s por línea). La del storyboard se calcula con la norma de ritmo (ver leyenda).</p>
</div>
<div class="colR">
<h2>Cómo se lee</h2>
<table class="leg">
<tr><td><b>CORTE</b></td><td>Código de la toma, en el orden del guion (no se renumera). Un corte largo se parte en <b>paneles</b> (1/n, 2/n…): mismo fotograma, cambia el encuadre o el momento de actuación. Solo el panel 1 lleva la imagen.</td></tr>
<tr><td><b>IMAGEN</b></td><td>Fotograma actual. <i class="redo inl">REHACER</i> = existe pero hay que regenerarlo (motivo debajo). <span class="phs">FALTA</span> = no existe; lleva la descripción del guion. <span class="phs blk">NEGRO</span> = lo hace el montaje.</td></tr>
<tr><td><b>ACCIÓN / CÁMARA</b></td><td><b>Cámara</b>: tabla de actuación del guion; <span class="dzc">◇ en ámbar</span> = propuesta del storyboard (el guion no lo dice). Sin indicación de ángulo ni movimiento: <b>cámara fija a la altura de los ojos</b>. Debajo, la acción del guion y la actuación: <b>Actúa</b> (quien hace) y <b>Escucha</b> (la reacción del que escucha).</td></tr>
<tr><td><b>DIÁLOGO / VOZ</b></td><td>Texto exacto del guion. <span class="v kd vt2">diálogo</span> <span class="v kfc vt2">F.C.</span> fuera de cuadro <span class="v kp vt2">pensamiento V.O.</span> (boca cerrada) <span class="v kh vt2">Hechizo V.O.</span> <span class="v kn vt2">narrador V.O.</span> <span class="v scr vt2">EN PANTALLA</span> runas (rótulo plata #CFDAE8). En gris pequeño, los sonidos del corte con su código (biblioteca/sonidos.md).</td></tr>
<tr><td><b>SEGUNDOS</b></td><td>Duración del panel (redondeada a 0,5 s) e <b>inicio</b> (minuto:segundo). Voz: 2,5 palabras/s (Erudito 2,3; Hechizo 2 + 1,5 s de cola de brillo). Ritmo: 1,5 s de imagen antes de la primera voz del corte (2 s si es un lugar nuevo); 0,5 s entre personajes distintos (0,3 s si sigue el mismo); 1 s después de una respuesta importante y por cada acción entre frases; 2 s por acción sin voz; runas en pantalla, 1 s por cada 15 caracteres.</td></tr>
</table>
<h2>Abreviaturas</h2>
<p class="abbr"><b>GPG</b> gran plano general · <b>PG</b> plano general · <b>PMA</b> plano medio amplio · <b>PM</b> plano medio · <b>PMC</b> plano medio corto · <b>PP</b> primer plano · <b>PPP</b> primerísimo primer plano · <b>Detalle</b> plano detalle · <b>subjetivo</b> lo que ve Sunny · <b>picado / contrapicado</b> cámara desde arriba / desde abajo · <b>paneo</b> la cámara gira sobre su eje · <b>travelling</b> la cámara se desplaza · <b>empuje</b> travelling hacia el personaje · <b>F.C.</b> fuera de cuadro · <b>V.O.</b> voz en off.</p>
</div></div>
<h2>Decisiones aplicadas (aprobadas por Luis el 30-nov-2026, opción recomendada)</h2>
<ol class="dec">{dec_ap}</ol>
</section>'''

css = open(os.path.join(HERE, 'ekonte.css'), encoding='utf-8').read()
thead = '<thead><tr><th class="c1">CORTE</th><th class="c2">IMAGEN</th><th class="c3">ACCIÓN / CÁMARA</th><th class="c4">DIÁLOGO / VOZ</th><th class="c5">SEG.</th></tr></thead>'
doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La llegada - storyboard por columnas</title><style>{css}</style></head><body>{cover}<table class="ek">{thead}<tbody>{"".join(rows_html)}</tbody></table></body></html>'
open(os.path.join(OUT, 'ekonte.html'), 'w', encoding='utf-8').write(doc)
with open(os.path.join(OUT, 'STORYBOARD-LA-LLEGADA.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['corte', 'panel', 'escena', 'estado', 'accion_camara', 'voces', 'segundos', 'minuto_inicio'])
    w.writerows(tsv)

print(f'cortes {len(allc)} (existen {nE}, rehacer {nR}, faltan {nF}) · paneles {npan} · líneas {nlin} · total {mmss0(TOTAL)} (guion {mmss0(sum(EST.values()))})')
for s in scenes: print(f'  escena {s["n"]}: {mmss0(s["dur"])} (guion {mmss0(EST[s["n"]])})  ' + ' '.join(f'{c["code"]}={c["dur"]:g}' for c in s['cuts']))
for p in PROBLEMAS: print('AVISO:', p)
if '--pdf' in sys.argv:
    pdf = os.path.join(OUT, 'ekonte.pdf')
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', 'file://' + os.path.join(OUT, 'ekonte.html')], stderr=subprocess.DEVNULL, check=True)
    print(subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout)
