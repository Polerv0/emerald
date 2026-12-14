#!/usr/bin/env python3
"""Menús con nombres en mayúsculas inglesas ("KISS POSTER{CLEAR_TO 94}16BP", "BLUE FLUTE"):
se cambia el nombre por el nuestro ya traducido (objetos, movimientos, decoraciones) buscando
el nombre inglés original de upstream, y los sufijos BP→PB, COINS→FICHAS, 1,000→1.000.
Avisa si el nombre no cabe antes de la columna del precio (CLEAR_TO).
Uso: menu_nombres.py fichero..."""
import re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from anchos import ancho

def git(c, f): return subprocess.run(['git', 'show', f'{c}:{f}'], capture_output=True, text=True).stdout
def clave(n): return re.sub(r'[^A-Z0-9]', '', n.upper().replace('É', 'E'))

def nombres(texto, pref, campo='name'):
    d = {}
    for m in re.finditer(r'\[(%s\w+)\]\s*=\s*\{(.*?)\n    \},' % pref, texto, re.S):
        n = re.search(r'\.%s = (?:ITEM_NAME|COMPOUND_STRING|HANDLE_EXPANDED_MOVE_NAME|_)\(\s*"([^"]*)"' % campo, m.group(2))
        if n: d[m.group(1)] = n.group(1)
    return d

TABLA = {}
for f, pref in (('src/data/items.h', 'ITEM_'), ('src/data/moves_info.h', 'MOVE_'), ('src/data/decoration/header.h', 'DECOR_')):
    en, es = nombres(git('1c5ac486~1', f), pref), nombres(open(f, encoding='utf-8').read(), pref)
    for k in en:
        if k in es and es[k] != en[k]:
            TABLA.setdefault(clave(en[k]), es[k])
# nombres antiguos de 3.ª generación
for viejo, nuevo in (('ENERGYPOWDER', 'ENERGY POWDER'), ('BRIGHTPOWDER', 'BRIGHT POWDER'), ('THUNDERPUNCH', 'THUNDER PUNCH'),
                     ('SOFTBOILED', 'SOFT-BOILED'), ('DOUBLEEDGE', 'DOUBLE-EDGE'), ('SELFDESTRUCT', 'SELF-DESTRUCT')):
    if clave(nuevo) in TABLA: TABLA.setdefault(clave(viejo), TABLA[clave(nuevo)])

def sufijo(r):
    r = re.sub(r'(\d),(\d{3})', r'\1.\2', r)
    r = re.sub(r'(\d+)BP$', r'\1 PB', r)
    return re.sub(r'(\d[\d.]*) COINS$', r'\1 FICHAS', r)

for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read(); n = 0
    def sub(m):
        global n
        nombre, resto = m.group(1), m.group(2) or ''
        k = clave(nombre)
        if k not in TABLA: return m.group(0)
        es = TABLA[k]
        col = re.match(r'\{CLEAR_TO (\d+)\}', resto)
        if col and ancho(es) >= int(col.group(1)):
            print(f'NO CABE {f}: {es!r} ({ancho(es)} px) antes de {col.group(1)}')
        n += 1
        return '"%s%s"' % (es, sufijo(resto))
    s = re.sub(r'"([A-Z][A-Z0-9 \'.\-é]+?)((?:\{CLEAR_TO \d+\}.*?)?)"', sub, s)
    open(f, 'w', encoding='utf-8').write(s); print(n, f)
