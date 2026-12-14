#!/usr/bin/env python3
"""Traducciones a mano de literales sueltos en C (sin texto oficial disponible).

Usa la terminología oficial (nombres de movimientos, estados, objetos).
Cada entrada sustituye el literal exacto "inglés" por "español" en su fichero.
Uso: python3 tools/traduccion/c_manual.py   (desde la raíz del repo)
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from c_manual_datos import TRAD

total = 0
for f, pares in TRAD.items():
    s = open(f, encoding='utf-8').read()
    n0 = 0
    for en, es in pares:
        a = '"' + en + '"'
        c = s.count(a)
        if c == 0:
            print(f'  [no encontrado] {f}: {en[:60]}')
            continue
        s = s.replace(a, '"' + es + '"')
        n0 += c
    open(f, 'w', encoding='utf-8').write(s)
    print(f'{f}: {n0}')
    total += n0
print('total', total)
