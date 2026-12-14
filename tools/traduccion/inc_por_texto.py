#!/usr/bin/env python3
"""Traduce bloques .string de .inc buscando su texto inglés exacto en la base
inglesa de GVX (712e0877) y copiando el bloque español oficial de GVX.
Sirve para textos cuya etiqueta cambió de nombre entre versiones.
Uso: python3 tools/traduccion/inc_por_texto.py fichero.inc [...]"""
import re, subprocess, sys
G = '/home/user/goldervx/pokeemerald-gvx'; BASE = '712e0877'
RX = r'^(\w+)(::?)[ \t]*\n((?:[ \t]*\.string[ \t]+"(?:[^"\\]|\\.)*"[ \t]*\n?)+)'
def bloques(s):
    return {m.group(1): m for m in re.finditer(RX, s, re.M)}
def texto(m): return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3)))
files = subprocess.run(['git', '-C', G, 'ls-files', 'data/*.inc', 'data/maps/*/scripts.inc',
                        'data/scripts/*.inc', 'data/text/*.inc'], capture_output=True, text=True).stdout.split()
dic = {}
for f in files:
    es = bloques(open(G + '/' + f, encoding='utf-8', errors='ignore').read())
    r = subprocess.run(['git', '-C', G, 'show', f'{BASE}:{f}'], capture_output=True, text=True)
    if r.returncode: continue
    en = bloques(r.stdout)
    for k in es:
        if k in en and texto(en[k]) != texto(es[k]):
            dic.setdefault(texto(en[k]), set()).add(es[k].group(3))
total = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read(); out = []; last = 0; n = 0
    for m in re.finditer(RX, s, re.M):
        cands = dic.get(texto(m))
        if cands and len(cands) == 1:
            out.append(s[last:m.start(3)]); out.append(next(iter(cands)))
            if not out[-1].endswith('\n'): out[-1] += '\n'
            last = m.end(3); n += 1
    out.append(s[last:])
    if n:
        open(f, 'w', encoding='utf-8').write(''.join(out)); print(f, n); total += n
print('total', total)
