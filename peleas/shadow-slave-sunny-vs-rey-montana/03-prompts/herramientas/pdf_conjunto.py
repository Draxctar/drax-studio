#!/usr/bin/env python3
"""Arma el PDF autónomo de un conjunto de video, para dárselo a cualquier IA de video.

Uso: python3 pdf_conjunto.py C24 --pose-dir DIR [--out DIR]

Lee, en llegada-pesadilla/:
  linea-temporal.md        tabla «Orden por toma» (solo momento, duración y entrada)
  conjuntos/<C>-novela.md  pasaje literal de la novela (1.ª línea = fuente)
  conjuntos/<C>-entrega.md texto de entrega sin rutas; [img:REF-nn] y [pose:CÓDIGO]
                           se sustituyen por la imagen incrustada.
Las REF salen de las carpetas referencias/ del repo; las poses, de PNG en --pose-dir
nombrados por su código (L08-P01.png). El PDF no lleva rutas ni enlaces.
"""
import argparse, base64, glob, html, io, os, re, subprocess, tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
LLEGADA = os.path.join(REPO, 'peleas', 'shadow-slave-sunny-vs-rey-montana', '02-secuencias', 'llegada-pesadilla')
CHROME = '/opt/pw-browsers/chromium'


def md2html(md):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html'], input=md, capture_output=True, text=True, check=True).stdout


def img64(path, maxw=1000):
    from PIL import Image
    im = Image.open(path).convert('RGB')
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


def find_ref(tag):
    """tag: 'REF-35' o 'REF-12 v3'. Con versión, solo vale esa versión exacta."""
    m = re.search(r'(\d+)(?:\s*v(\d+))?', tag)
    if not m:
        return None
    num, ver = int(m.group(1)), m.group(2)
    pats = sorted(glob.glob(os.path.join(REPO, 'biblioteca', '*', 'shadow-slave', 'referencias', f'ref-{num:02d}-*.png')))
    if ver:
        pats = [p for p in pats if p.endswith(f'-v{ver}.png')]
    return pats[-1] if pats else None


def timeline(lt, C):
    m = re.search(r'^### Orden por toma.*?\n(\|.*?)(?:\n\n|\Z)', lt, re.S | re.M)
    rows = [l for l in m.group(1).splitlines() if l.startswith('|')][2:]
    out = '<table class="tl"><tr><th>Conjunto</th><th>Qué pasa (página de la novela)</th><th>Se usa</th><th>Entra en</th></tr>'
    for r in rows:
        c = [x.strip() for x in r.strip('|').split('|')]
        num = int(c[0][1:])
        opc = 'OPC' in c[1]
        momento = re.sub(r'`[^`]*`', '', c[2]).strip()
        momento = re.sub(r'\b(?:REF|SS-FX|FX|SND|SS-SND)-\S+', '', momento)
        cls = ' class="aqui"' if c[0] == C else (' class="opc"' if opc else '')
        etiqueta = f'{num:02d}' + (' · opcional' if opc else '')
        out += f'<tr{cls}><td>{etiqueta}</td><td>{html.escape(momento)}</td><td>{html.escape(c[3])}</td><td>{html.escape(c[4])}</td></tr>'
    return out + '</table>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('conjunto'); ap.add_argument('--pose-dir', required=True)
    ap.add_argument('--out', default=os.path.join(LLEGADA, 'conjuntos'))
    a = ap.parse_args(); C = a.conjunto.upper()

    lt = open(os.path.join(LLEGADA, 'linea-temporal.md')).read()
    ent = open(os.path.join(LLEGADA, 'conjuntos', f'{C}-entrega.md')).read()
    nov = open(os.path.join(LLEGADA, 'conjuntos', f'{C}-novela.md')).read().strip().split('\n', 1)
    fuente, pasaje = nov[0].strip(), nov[1].strip()

    title = ent.splitlines()[0].lstrip('# ').strip()
    body = '\n'.join(ent.splitlines()[1:])
    # Las versiones superadas se quedan en el repo, no en el PDF de entrega
    body = re.sub(r'^#{2,4} [^\n]*v anterior[^\n]*\n.*?(?=^#{2,4} |\Z)', '', body, flags=re.S | re.M | re.I)
    h = md2html(body)

    seen = set()

    def sub_img(m):
        tag = m.group(1)
        if tag in seen and tag != 'inicial':
            p = find_ref(tag)
            return f'<img class="thumb" src="{img64(p, 400)}">' if p else ''
        seen.add(tag)
        if tag == 'inicial':
            return '<span class="ph">Se genera con el Prompt A</span>'
        p = find_ref(tag)
        return f'<img class="ref" src="{img64(p)}">' if p else '<span class="ph">Imagen pendiente de aprobar</span>'

    def sub_pose(m):
        p = os.path.join(a.pose_dir, m.group(1) + '.png')
        return f'<img class="pose" src="{img64(p, 600)}">' if os.path.exists(p) else ''

    h = re.sub(r'\[img:([^\]]+)\]', sub_img, h)
    h = re.sub(r'\[pose:([^\]]+)\]', sub_pose, h)
    h = re.sub(r'<a [^>]*>(.*?)</a>', r'\1', h)  # sin enlaces

    pas = ''.join(f'<p>{html.escape(p.strip())}</p>' for p in pasaje.split('\n\n') if p.strip())

    doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    @page {{ size:A4; margin:14mm 13mm 16mm }}
    body {{ font-family:'DejaVu Sans',sans-serif; font-size:9.6pt; color:#1b1f24; line-height:1.42 }}
    h1 {{ font-size:21pt; margin:0 0 2mm }} h2 {{ font-size:13pt; border-bottom:1.5px solid #8a6d3b; padding-bottom:1mm; margin-top:7mm; break-after:avoid }}
    h3 {{ font-size:10.5pt; break-after:avoid }} .kick {{ color:#8a6d3b; font-weight:bold; letter-spacing:.06em; font-size:8.5pt }}
    table {{ border-collapse:collapse; width:100%; font-size:8.4pt; margin:2mm 0 }} th,td {{ border:1px solid #cfd3d8; padding:1.2mm 1.8mm; vertical-align:top; text-align:left }}
    table.tl {{ font-size:7.9pt }} table.tl td, table.tl th {{ padding:0.7mm 1.6mm }}
    img.thumb {{ display:inline-block; height:22mm; margin:1mm 1.5mm; vertical-align:middle; border:1px solid #cfd3d8 }}
    th {{ background:#eef0f2 }} tr.aqui td {{ background:#ffe3a3; font-weight:bold }} tr.opc td {{ color:#7a8088 }}
    pre {{ white-space:pre-wrap; background:#f5f6f7; border-left:3px solid #8a6d3b; padding:3mm; font-size:8.7pt; font-family:'DejaVu Sans Mono',monospace; break-inside:auto }}
    img.ref {{ display:block; max-width:100%; max-height:95mm; margin:2mm 0 4mm; border:1px solid #cfd3d8 }}
    img.pose {{ display:block; max-width:60mm; max-height:45mm; margin:1.5mm 0 3mm; border:1px solid #cfd3d8 }}
    .ph {{ display:block; border:1.5px dashed #b0b5bb; padding:6mm; text-align:center; color:#6b7178; margin:2mm 0 4mm }}
    li {{ break-inside:avoid; margin-bottom:1.5mm }} .novela {{ background:#f3efe6; padding:3mm 4mm; font-family:'DejaVu Serif',serif; font-size:10pt }}
    .fuente {{ font-size:8.4pt; color:#5b6168 }} .brk {{ break-before:page }}
    </style></head><body>
    <div class="kick">DRAX STUDIO · SHADOW SLAVE (GUILTYTHREE) · LA LLEGADA</div>
    <h1>{html.escape(title)}</h1>
    <h2>Lugar en la línea de tiempo</h2>
    <p class="fuente">Orden de los hechos de la novela. La fila resaltada es este conjunto; las grises son opcionales.</p>
    {timeline(lt, C)}
    <h2 class="brk">Texto de la novela, tal cual</h2>
    <p class="fuente">{html.escape(fuente)}</p><div class="novela">{pas}</div>
    {h}
    </body></html>'''

    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, f'{C}.pdf')
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(doc); hp = f.name
    subprocess.run([CHROME, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={out}', 'file://' + hp], check=True, capture_output=True)
    os.unlink(hp)
    print(out)


if __name__ == '__main__':
    main()
