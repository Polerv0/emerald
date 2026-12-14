#!/usr/bin/env python3
"""Porta nombres y descripciones oficiales de bayas desde GVX (src/berry.c)."""
import re, sys
GVX = '/home/user/goldervx/pokeemerald-gvx/src/berry.c'
OUR = 'src/berry.c'

def bloques(txt, patron):
    out = {}
    ms = list(re.finditer(patron, txt))
    for i, m in enumerate(ms):
        fin = ms[i+1].start() if i+1 < len(ms) else len(txt)
        out[m.group(1)] = (m.start(), fin)
    return out

def campos(s):
    d = {}
    for k in ('name', 'description1', 'description2'):
        m = re.search(r'\.%s = (?:_|COMPOUND_STRING)\("((?:[^"\\]|\\.)*)"\)' % k, s)
        if m: d[k] = m.group(1)
    return d

g = open(GVX, encoding='utf-8').read()
g = g[:g.find('{.difficulty')] if '{.difficulty' in g else g
gb = bloques(g, r'\[ITEM_(\w+)_BERRY - FIRST_BERRY_INDEX\] =\s*\n')
gv = {k: campos(g[a:b]) for k, (a, b) in gb.items()}

o = open(OUR, encoding='utf-8').read()
ob = bloques(o, r'\[BERRY_ID_(\w+)\] =\s*\n')
cambios, falta = 0, []
for k, (a, b) in sorted(ob.items(), key=lambda x: -x[1][0]):
    if k not in gv:
        falta.append(k); continue
    seg = o[a:b]
    for campo, val in gv[k].items():
        seg2 = re.sub(r'(\.%s = (?:_|COMPOUND_STRING)\()"(?:[^"\\]|\\.)*"' % campo,
                      lambda m: m.group(1) + '"' + val + '"', seg, count=1)
        if seg2 != seg: cambios += 1
        seg = seg2
    o = o[:a] + seg + o[b:]
open(OUR, 'w', encoding='utf-8').write(o)
print(cambios, 'cambios; sin GVX:', falta)
