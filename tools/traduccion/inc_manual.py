#!/usr/bin/env python3
"""Sustituye bloques .string de .inc por traducciones hechas a mano
(tools/traduccion/inc_manual_datos.py), para textos sin versión oficial.
Corta las líneas por \\n, \\l y \\p y avisa si alguna supera 208 px.
Uso: python3 tools/traduccion/inc_manual.py fichero.inc [...]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from inc_manual_datos import TRAD
from anchos import ancho

RX = r'^(\w+)(::?)[ \t]*\n((?:[ \t]*\.string[ \t]+"(?:[^"\\]|\\.)*"[ \t]*\n?)+)'

def lineas(t):
    partes = re.split(r'(\\[nlp])', t)
    out, cur = [], ''
    for p in partes:
        cur += p
        if p in ('\\n', '\\l', '\\p'):
            out.append(cur); cur = ''
    if cur: out.append(cur)
    return out

usadas = set(); total = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read(); res = []; last = 0; n = 0
    for m in re.finditer(RX, s, re.M):
        k = m.group(1)
        if k not in TRAD: continue
        ls = lineas(TRAD[k])
        for l in ls:
            w = ancho(re.sub(r'\\[nlp]$', '', l).replace('$', ''))
            if w > 208: print(f'  [ancho {w}px] {k}: {l}')
        res += [s[last:m.start(3)], ''.join('\t.string "%s"\n' % l for l in ls)]
        last = m.end(3); n += 1; usadas.add(k)
    res.append(s[last:])
    if n:
        open(f, 'w', encoding='utf-8').write(''.join(res)); print(f, n); total += n
print('total', total)
for k in sorted(set(TRAD) - usadas): print('  [sin usar]', k)
