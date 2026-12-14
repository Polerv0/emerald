#!/usr/bin/env python3
"""Diccionario inglés→español a partir de GVX: etiquetas de .inc/strings.c y literales de C
emparejados por clave con la base inglesa 712e0877. Se aplica a cualquier grupo de literales
nuestro idéntico a una entrada inglesa no ambigua (todas sus traducciones coinciden).
Uso: diccionario_c.py fichero... [--dry]"""
import re, subprocess, sys, os, glob
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from transferir_c import scan, JAPONES
G = '/home/user/goldervx/pokeemerald-gvx'; BASE = '712e0877'
def etiquetas(leer, ficheros):
    d = {}
    for f in ficheros:
        t = leer(f)
        if t is None: continue
        if f.endswith('.inc'):
            for m in re.finditer(r'^(\w+)::?\s*\n((?:[ \t]*\.string[^\n]*\n)+)', t, re.M):
                s = ''.join(re.findall(r'\.string\s+"((?:[^"\\]|\\.)*)"', m.group(2)))
                d[m.group(1)] = s[:-1] if s.endswith('$') else s
        else:
            for m in re.finditer(r'(?:const\s+)?u8\s+(\w+)\[\]\s*=\s*_\(\s*((?:"(?:[^"\\]|\\.)*"\s*)+)\)', t):
                d[m.group(1)] = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2)))
    return d


def leer_gvx(f):
    p = os.path.join(G, f)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else None
def leer_base(f):
    r = subprocess.run(['git', '-C', G, 'show', f'{BASE}:{f}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def norm(t):
    """{CLEAR_TO 0x5E} -> {CLEAR_TO 94}: la base usa hex y nosotros decimal."""
    return re.sub(r'\{([A-Z_]+(?: [A-Z_]+)*) 0x([0-9A-Fa-f]+)\}', lambda m: '{%s %d}' % (m.group(1), int(m.group(2), 16)), t)

pares = defaultdict(set)
fuentes = [os.path.relpath(p, G) for p in glob.glob(G + '/data/text/*.inc') + glob.glob(G + '/data/*.inc')] + ['src/strings.c']
ES, EN = etiquetas(leer_gvx, fuentes), etiquetas(leer_base, fuentes)
for k in ES:
    if k in EN and ES[k] != EN[k]: pares[norm(EN[k])].add(norm(ES[k]))
cfs = subprocess.run(['git', '-C', G, 'ls-files', 'src/*.c', 'src/*.h'], capture_output=True, text=True).stdout.split()
for f in cfs:
    t, b = leer_gvx(f), leer_base(f)
    if not t or not b: continue
    T = {k: c for k, s, e, c in scan(t)}
    sb = scan(b)
    cuenta = defaultdict(int)
    for k, *_ in sb: cuenta[k[:3]] += 1
    for k, s, e, c in sb:
        # solo claves fiables: con designador, o variable con un único texto (no posicionales)
        if not (k[1] or (k[0] and cuenta[k[:3]] == 1)): continue
        if k in T and T[k] != c and not JAPONES.search(T[k]):
            pares[norm(c)].add(norm(T[k]))

def util(en):
    return len(re.findall(r'[A-Za-z]{2,}', re.sub(r'\{[^}]*\}', '', en))) >= 2 or len(en) >= 8

EXCLUIR = {"{STR_VAR_1}'s nickname?", 'PROF. BIRCH', '2005 02 21 11:10'}
DIC = {en: next(iter(v)) for en, v in pares.items() if len(v) == 1 and util(en) and en not in EXCLUIR}
dry = '--dry' in sys.argv
total = 0
for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s = open(f, encoding='utf-8').read(); repl = []
    for k, a, b, c in scan(s):
        if c in DIC and DIC[c] != c:
            # sustituye el grupo completo por un único literal
            repl.append((a, b, '"' + DIC[c].replace('\\n\\n', '\\n') + '"', c))
    if dry:
        for a, b, n, c in repl: print(f'{f}\t{c[:50]!r} -> {n[:60]}')
    else:
        for a, b, n, c in sorted(repl, reverse=True): s = s[:a] + n + s[b:]
        if repl: open(f, 'w', encoding='utf-8').write(s)
    total += len(repl)
print('total', total, 'entradas diccionario', len(DIC), file=sys.stderr)
