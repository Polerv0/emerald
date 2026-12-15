#!/usr/bin/env python3
"""Crea los sprites de POLER (combate y mapa), segundo diseño:
pelo negro, cazadora bomber roja sobre
camiseta negra, PANTALONES CARGO NEGROS con bolsillos laterales, cadena de
cartera plateada y zapatillas rojas de suela blanca.

  combate: a partir del Pokémon Ranger (pose con gorra y chaqueta).
  mapa:    a partir del Entrenador Guay.

Uso: python3 tools/poler/sprites.py [carpeta_salida]  (desde la raíz del repo;
sin carpeta escribe directamente en graphics/)."""
import sys, os
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else None
def out(path):
    if not OUT:
        return path
    os.makedirs(os.path.join(OUT, os.path.dirname(path)), exist_ok=True)
    return os.path.join(OUT, path)

ROJO = [(236, 74, 66), (184, 36, 44), (110, 20, 30)]       # claro, medio, oscuro
CARGO = [(84, 84, 98), (52, 52, 64), (28, 28, 36)]          # negro con brillo
AMARILLO = (250, 206, 64)
PLATA = (214, 216, 226)

# ---------- imagen de combate (64x64) ----------
# Paleta del Ranger: 1-4 piel (4 también zapato), 5 zapato, 6-8 pantalón y camiseta,
# 9 suela, A amarillo (logo y hebilla), B-D chaqueta y gorra, E blanco ojos, F negro.
im = Image.open('graphics/trainers/front_pics/pokemon_ranger_m.png').copy()
p = im.load()
W, H = im.size
src = [[p[x, y] for x in range(W)] for y in range(H)]
pal = im.getpalette()[:48]
def setc(i, rgb): pal[i*3:i*3+3] = list(rgb)

for y in range(H):
    for x in range(W):
        c = src[y][x]
        if y <= 15 and 26 <= x <= 46:                 # sin gorra: pelo negro con flequillo
            if c in (0xB, 0xC, 0xD):
                p[x, y] = {0xB: 7, 0xC: 8, 0xD: 8}[c] if y >= 14 else {0xB: 6, 0xC: 7, 0xD: 8}[c]
            elif c == 0xA:
                p[x, y] = 7
        elif 16 <= y <= 19 and c == 0xD:              # cejas
            p[x, y] = 0xF
        elif y >= 52 and c in (3, 4, 5):              # zapatillas rojas
            p[x, y] = {3: 0xB, 4: 0xC, 5: 0xD}[c]
        elif 33 <= y <= 51 and x >= 38 and c in (1, 3):   # la cuerda pasa a ser una cadena
            p[x, y] = 9 if c == 1 else 6

# pelo negro de puntas, dibujado encima de donde estaba la gorra del Ranger
# (O contorno, D oscuro, M medio, L brillo, S piel, s piel en sombra, B cejas)
for y in range(3, 16):
    for x in range(23, 43):
        if src[y][x] in (0xA, 0xB, 0xC, 0xD) or (y <= 13 and src[y][x] == 0xF):
            p[x, y] = 0
PELO = {   # columna 0 = x 24
    3:  "........O...O.......",
    4:  ".....O.OLO.OLO.O....",
    5:  "....OLOLMMOLMMOLO...",
    6:  "...OLMMLMMMMMMMMMO..",
    7:  "..OLMMMLMMMMMMMMMMO.",
    8:  "..OMMMLMMMMMMMMMDDO.",
    9:  ".OLMMLMMMMMMMMMMDDO.",
    10: ".OMMMMMMMMMMMMMMDDDO",
    11: ".OMMDMMMDMMMMMMDDDDO",
    12: "..OMDMDMMDMMMMMDDDDO",
    13: "..ODMSDMSDMMSDMDDDDO",
    14: "..ODSSSMSSSSSSDDDDDO",
    15: "..ODSBBBSSSBBBDDMO..",
}
for y, fila in PELO.items():
    for col, ch in enumerate(fila):
        if ch != '.':
            p[24 + col, y] = {'O': 0xF, 'D': 8, 'M': 7, 'L': 6, 'S': 2, 's': 3, 'B': 0xF}[ch]

# bolsillos cargo en el lateral de cada pierna
for x in range(23, 28): p[x, 44] = 8; p[x, 48] = 8
for y in range(45, 48): p[23, y] = 8; p[27, y] = 8
for x in range(24, 27): p[x, 45] = 6
for x in range(38, 41): p[x, 49] = 8
for y in range(50, 52): p[38, y] = 8

for i, rgb in zip((0xB, 0xC, 0xD), ROJO): setc(i, rgb)
for i, rgb in zip((6, 7, 8), CARGO): setc(i, rgb)
setc(9, PLATA); setc(0xA, AMARILLO)
im.putpalette(pal + [0] * (768 - 48))
im.save(out('graphics/trainers/front_pics/poler.png'), transparency=0)

# ---------- sprite de mapa (16x32 x 10 fotogramas) ----------
# Paleta del Entrenador Guay: 1-4 piel, 5-7 y E pantalón, 8-A pelo, B-D ropa, F negro.
ow = Image.open('graphics/object_events/pics/people/cooltrainer_m.png').copy()
q = ow.load()
w, h = ow.size
opal = ow.getpalette()[:48]
def seto(i, rgb): opal[i*3:i*3+3] = list(rgb)
PELO = (8, 9, 0xA)
# dirección de cada fotograma: abajo 0,3,4,9; arriba 1,5,6; izquierda 2,7,8
DIR = {0: 'ab', 3: 'ab', 4: 'ab', 9: 'ab', 1: 'ar', 5: 'ar', 6: 'ar', 2: 'iz', 7: 'iz', 8: 'iz'}

for f in range(w // 16):
    x0 = f * 16
    for y in range(h):                                 # pantalón y zapatos
        for x in range(x0, x0 + 16):
            c = q[x, y]
            if y >= 26 or c == 10:
                if y >= 22:
                    q[x, y] = {10: 5, 11: 6, 12: 7, 13: 5}.get(c, c)
            if c == 0xE:
                q[x, y] = 5                            # E queda libre para el logo

seto(8, (90, 90, 110)); seto(9, (41, 41, 54)); seto(10, (16, 16, 24))     # pelo negro
seto(11, ROJO[0]); seto(12, ROJO[1]); seto(13, ROJO[2])                    # cazadora
seto(5, CARGO[2]); seto(6, CARGO[0]); seto(7, CARGO[1])                    # cargo
seto(14, AMARILLO)
ow.putpalette(opal + [0] * (768 - 48))
ow.save(out('graphics/object_events/pics/people/poler.png'), transparency=0)
with open(out('graphics/object_events/palettes/poler.pal'), 'w') as fh:
    fh.write('JASC-PAL\r\n0100\r\n16\r\n')
    for i in range(16):
        fh.write('%d %d %d\r\n' % tuple(opal[i*3:i*3+3]))
print('ok')
