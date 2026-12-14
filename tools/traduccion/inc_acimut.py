#!/usr/bin/env python3
"""Traduce bloques .string de .inc con los textos oficiales de RFVH en español
del proyecto Acimut (pokefirered, rama pret_europe): empareja por etiqueta
data/text/X.inc (inglés) con data/text/spanish/X.inc, y data/maps/M/text.inc
con text_es.inc, y aplica por texto inglés exacto (normalizando comillas).
Uso: python3 tools/traduccion/inc_acimut.py fichero.inc [...]"""
import re, sys, glob, os
A = '/home/user/acimut/pokefirered'
RX = r'^(\w+)(::?)[ \t]*\n((?:[ \t]*\.string[ \t]+"(?:[^"\\]|\\.)*"[ \t]*\n?)+)'
def bloques(s): return {m.group(1): m for m in re.finditer(RX, s, re.M)}
def texto(m): return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3)))
def norm(t): return t.replace('’', "'").replace('‘', "'")
pares = []
for es in glob.glob(A + '/data/text/spanish/*.inc'):
    pares.append((A + '/data/text/' + os.path.basename(es), es))
for es in glob.glob(A + '/data/maps/*/text_es.inc'):
    pares.append((os.path.dirname(es) + '/text.inc', es))
dic = {}
for en_f, es_f in pares:
    if not os.path.exists(en_f): continue
    en = bloques(open(en_f, encoding='utf-8').read()); es = bloques(open(es_f, encoding='utf-8').read())
    for k in en:
        if k in es and texto(en[k]) != texto(es[k]):
            dic.setdefault(norm(texto(en[k])), set()).add(es[k].group(3))
if __name__ == '__main__':
    total = 0
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); out = []; last = 0; n = 0
        for m in re.finditer(RX, s, re.M):
            c = dic.get(norm(texto(m)))
            if c and len(c) == 1:
                out += [s[last:m.start(3)], next(iter(c))]
                if not out[-1].endswith('\n'): out[-1] += '\n'
                last = m.end(3); n += 1
        out.append(s[last:])
        if n:
            open(f, 'w', encoding='utf-8').write(''.join(out)); print(f, n); total += n
    print('total', total, '(diccionario:', len(dic), ')')
