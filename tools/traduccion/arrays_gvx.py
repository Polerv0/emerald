#!/usr/bin/env python3
"""Arrays de textos: nosotros tenemos COMPOUND_STRING("...") en línea y GVX (base 1.13)
referencia etiquetas (BattleDome_Text_X) definidas en .inc o strings.c. Se alinean las
entradas por designador o posición y se sustituye solo si nuestro texto es idéntico al
inglés original de esa etiqueta en la base (712e0877), así no hay emparejamientos falsos.
Uso: arrays_gvx.py fichero.c [más ficheros]"""
import re, subprocess, sys, glob, os
G = '/home/user/goldervx/pokeemerald-gvx'
BASE = '712e0877'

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

fuentes = [os.path.relpath(p, G) for p in glob.glob(G + '/data/text/*.inc') + glob.glob(G + '/data/*.inc')] + ['src/strings.c']
ES = etiquetas(leer_gvx, fuentes)
EN = etiquetas(leer_base, fuentes)

def entradas(cuerpo):
    """Lista de (designador o índice, texto/identificador, inicio, fin) de los elementos del array."""
    out, i = [], 0
    for m in re.finditer(r'(?:\[(\w+)\]\s*=\s*)?(COMPOUND_STRING\(\s*((?:"(?:[^"\\]|\\.)*"\s*)+)\)|(\b[A-Za-z_]\w*\b))\s*,?', cuerpo):
        if m.group(4) and m.group(4) in ('COMPOUND_STRING', 'NULL'): continue
        clave = m.group(1) or i
        if m.group(3) is not None:
            out.append((clave, ('lit', ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(3)))), m.start(2), m.end(2)))
        else:
            out.append((clave, ('id', m.group(4)), m.start(2), m.end(2)))
        if not m.group(1): i += 1
    return out

def arrays(t):
    return {m.group(1): (m.start(2), m.end(2)) for m in
            re.finditer(r'(?:static\s+)?const\s+u8\s*\*\s*const\s+(\w+)\[[^\]]*\]\s*=\s*\{(.*?)\n\};', t, re.S)}

total = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read(); g = leer_gvx(f)
    if g is None: continue
    A, GA = arrays(s), arrays(g)
    repl = []
    for nombre, (a, b) in A.items():
        if nombre not in GA: continue
        ga, gb = GA[nombre]
        ge = {k: v for k, v, _, _ in entradas(g[ga:gb])}
        for k, (tipo, val), x, y in entradas(s[a:b]):
            if tipo != 'lit' or k not in ge: continue
            gt, gv = ge[k]
            if gt == 'id' and gv in ES and gv in EN and EN[gv] == val and ES[gv] != val:
                nuevo = ES[gv]
            elif gt == 'lit' and gv != val:
                continue  # literal también en GVX: lo cubre transferir_c.py
            else:
                continue
            repl.append((a + x, a + y, 'COMPOUND_STRING("%s")' % nuevo))
    for x, y, n in sorted(repl, reverse=True):
        s = s[:x] + n + s[y:]
    open(f, 'w', encoding='utf-8').write(s)
    print(len(repl), f); total += len(repl)
print('total', total)
