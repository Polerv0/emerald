"""Ancho en píxeles de un texto con las fuentes del juego (src/fonts.c + charmap.txt)."""
import re, os
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..')

def _charmap():
    m = {}
    for l in open(os.path.join(RAIZ, 'charmap.txt'), encoding='utf-8'):
        r = re.match(r"^'(.)'\s*=\s*([0-9A-Fa-f]{2})\s*$", l.split('@')[0].strip())
        if r and r.group(1) not in m:
            m[r.group(1)] = int(r.group(2), 16)
    return m
CM = _charmap()

def _tabla(nombre):
    s = open(os.path.join(RAIZ, 'src/fonts.c'), encoding='utf-8').read()
    b = re.search(nombre + r'\[\] = \{(.*?)\};', s, re.S).group(1)
    return [int(x) for x in re.findall(r'\b\d+\b', b)]
TABLAS = {}

def ancho(texto, fuente='Normal'):
    if fuente not in TABLAS:
        TABLAS[fuente] = _tabla(f'gFont{fuente}LatinGlyphWidths')
    t = TABLAS[fuente]
    texto = re.sub(r'\{[^}]*\}', '', texto)
    return sum(t[CM[c]] if c in CM and CM[c] < len(t) else 6 for c in texto)
