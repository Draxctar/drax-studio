#!/usr/bin/env python3
"""Recorta del PDF del atlas la imagen de cada código (L08-P01…) usando la posición
de su etiqueta: la imagen es la que queda justo encima y en la misma columna.

Uso: python3 recortar_atlas.py OUT_DIR ATLAS.pdf [ATLAS2.pdf ...] [--codes L08-P01,L10-O31]
Sin --codes recorta todos los códigos de las conjuntos/*-entrega.md ([pose:...]).
"""
import argparse, glob, os, re, sys
import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
CONJ = os.path.join(HERE, '..', '..', '02-secuencias', 'llegada-pesadilla', 'conjuntos')
CODE = re.compile(r'^L\d{2}-[A-Z]\d{2,3}$')


def wanted_codes():
    s = set()
    for f in glob.glob(os.path.join(CONJ, '*-entrega.md')):
        s.update(re.findall(r'\[pose:([^\]]+)\]', open(f).read()))
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('pdfs', nargs='+'); ap.add_argument('--codes')
    a = ap.parse_args()
    want = set(a.codes.split(',')) if a.codes else wanted_codes()
    os.makedirs(a.out, exist_ok=True)
    found = set()
    from PIL import Image, ImageChops
    for pdf in a.pdfs:
        with pdfplumber.open(pdf) as doc:
            for page in doc.pages[2:]:  # salta portada e índice
                allw = page.extract_words()
                labels = [w for w in allw if CODE.match(w['text'])]
                todo = [w for w in labels if w['text'] in want and w['text'] not in found]
                if not todo:
                    continue
                R = 200 / 72.0
                pim = page.to_image(resolution=200).original.convert('RGB')
                for w in todo:
                    row = [l for l in labels if abs(l['top'] - w['top']) < 3 and l['x0'] > w['x0'] + 5]
                    right = min([l['x0'] for l in row], default=page.width - 30) - 4
                    left = w['x0'] - 4
                    above = [x for x in allw if x['bottom'] < w['top'] - 3 and x['x1'] > left and x['x0'] < right]
                    top = max([x['bottom'] for x in above], default=40) + 2
                    box = [int(left * R), int(top * R), int(right * R), int((w['top'] - 2) * R)]
                    if box[3] - box[1] < 20:
                        continue
                    c = pim.crop(box)
                    bg = Image.new('RGB', c.size, (255, 255, 255))
                    diff = ImageChops.difference(c, bg).convert('L').point(lambda v: 255 if v > 18 else 0)
                    bb = diff.getbbox()
                    if bb:
                        c = c.crop(bb)
                    # quita la raya gris del separador si quedó abajo
                    c.save(os.path.join(a.out, w['text'] + '.png'))
                    found.add(w['text'])
    missing = sorted(want - found)
    print(f'recortados {len(found)} de {len(want)}')
    if missing:
        print('sin encontrar:', ', '.join(missing))


if __name__ == '__main__':
    main()
