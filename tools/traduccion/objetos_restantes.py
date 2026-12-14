#!/usr/bin/env python3
"""Porta de GVX las descripciones de objetos que siguen en inglés (sin filtro de ancho:
la bolsa usa GetFontIdToFit). Informa de las que no caben ni con la fuente más estrecha."""
import re, sys
sys.path.insert(0, 'tools/traduccion')
from anchos import ancho
GVX = '/home/user/goldervx/pokeemerald-gvx/src/data/items.h'
ES = re.compile(r"[áéíóúñ¡¿]|\b(de|el|la|que|se|su|un|una|es|al|del|y|en|los|las|con|por|para|tipo)\b", re.I)
DESC = r'\.description = COMPOUND_STRING\(\s*((?:"(?:[^"\\]|\\.)*"\s*)+)\)'

def items(s):
    out = {}
    for m in re.finditer(r'\[(ITEM_\w+)\]\s*=\s*\{(.*?)\n    \},', s, re.S):
        d = re.search(DESC, m.group(2))
        if d:
            out[m.group(1)] = (m.start(2) + d.start(), m.start(2) + d.end(),
                               ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', d.group(1))))
    return out

g = items(open(GVX, encoding='utf-8').read())
s = open('src/data/items.h', encoding='utf-8').read()
o = items(s)
cambios, anchas, sin = [], [], []
for k, (a, b, t) in sorted(o.items(), key=lambda x: -x[1][0]):
    plano = re.sub(r'\\n', ' ', t)
    if ES.search(plano) or '?????' in t:
        continue
    if k not in g or not ES.search(g[k][2].replace('\\n', ' ')):
        sin.append(k); continue
    nuevo = g[k][2]
    lineas = nuevo.split('\\n')
    if max(ancho(l, 'Narrower') for l in lineas) > 108 or len(lineas) > 3:
        anchas.append((k, nuevo)); continue
    cuerpo = '\n'.join('            "%s%s"' % (l, '\\n' if i < len(lineas) - 1 else '') for i, l in enumerate(lineas))
    s = s[:a] + '.description = COMPOUND_STRING(\n' + cuerpo + ')' + s[b:]
    cambios.append(k)
open('src/data/items.h', 'w', encoding='utf-8').write(s)
print(len(cambios), 'portadas')
print('no caben:', anchas)
print('sin GVX:', sin)
