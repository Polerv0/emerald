#!/usr/bin/env python3
"""Crea los sprites de ADRIAN (combate y mapa): pelo corto rubio con corte crop
(lados degradados y flequillo corto) y pantalones cargo negros. Bases: Cuidapájaros (combate, sin la jaula)
y man_3 (mapa).
Uso: python3 tools/adrian/sprites.py [carpeta_salida]  (desde la raíz del repo)."""
import sys, os
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else None
def out(path):
    if not OUT:
        return path
    os.makedirs(os.path.join(OUT, os.path.dirname(path)), exist_ok=True)
    return os.path.join(OUT, path)

# ---------- imagen de combate (64x64) ----------
im = Image.open('graphics/trainers/front_pics/bird_keeper.png').copy()
p = im.load()
W, H = im.size
pal = im.getpalette()[:48]
def setc(i, rgb): pal[i*3:i*3+3] = list(rgb)
src = [[p[x, y] for x in range(W)] for y in range(H)]

for y in range(H):
    for x in range(W):
        c = src[y][x]
        if x < 31 and y >= 33:            # fuera la jaula
            p[x, y] = 0
        elif y <= 20:                     # pelo: grises -> dorados
            p[x, y] = {5: 5, 6: 9, 7: 11, 11: 4}.get(c, c)
        elif c == 9:                      # el gris claro queda libre para el pelo
            p[x, y] = 14 if y < 40 else 6

# Pelo corto "crop": se quita el peinado original y se dibuja uno pegado a la
# cabeza, con textura arriba, flequillo corto y recto y los lados degradados.
PIEL = (1, 2, 3)
def toca_piel(x, y):
    return any(src[y+dy][x+dx] in PIEL for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
for y in range(0, 15):
    for x in range(W):
        if src[y][x] in (5, 6, 7, 8, 11) or (src[y][x] == 15 and y <= 12):
            p[x, y] = 15 if toca_piel(x, y) else 0
for y in (15, 16):                       # patilla: degradado oscuro
    for x in range(W):
        if src[y][x] in (5, 6, 7, 11):
            p[x, y] = 11 if src[y][x] != 11 else 4

# ('.' no toca; O contorno, D oscuro/degradado, M medio, L brillo). Columna 0 = x 30.
PELO = {
    7:  ".....OOOOOOOOO......",
    8:  "....OLLMLLMLMMOO....",
    9:  "...OLMMLMMLMMMMDO...",
    10: "...OMMMMMMMMMMMDDO..",
    11: "...OMMDMMMDMMMDDDO..",
    12: "...OMDMMDMMDMMODDO..",
    13: "....OMOMOOMOMO.ODO..",
    14: "...............OO...",
}
for y, fila in PELO.items():
    for col, ch in enumerate(fila):
        if ch != '.':
            p[30 + col, y] = {'O': 4, 'D': 11, 'M': 9, 'L': 5}[ch]

# bolsillos cargo
for x in range(35, 39): p[x, 46] = 8; p[x, 50] = 8
for y in range(47, 50): p[35, y] = 8; p[38, y] = 8
for x in range(42, 45): p[x, 48] = 15; p[x, 52] = 15
for y in range(49, 52): p[42, y] = 15

setc(5, (255, 230, 123)); setc(9, (230, 172, 49)); setc(11, (164, 106, 24))   # pelo dorado
setc(4, (98, 57, 32))                                                         # contorno pelo / sombra piel
setc(6, (66, 66, 77)); setc(7, (45, 45, 54)); setc(8, (28, 28, 36))           # cargo negros
im.putpalette(pal + [0] * (768 - 48))
im.save(out('graphics/trainers/front_pics/adrian.png'))

# ---------- sprite de mapa ----------
ow = Image.open('graphics/object_events/pics/people/man_3.png').copy()
q = ow.load()
opal = ow.getpalette()[:48]
def seto(i, rgb): opal[i*3:i*3+3] = list(rgb)
w, h = ow.size
for f in range(w // 16):
    for y in range(27, 32):                   # piernas: rojos -> negros
        for x in range(f * 16, f * 16 + 16):
            q[x, y] = {10: 11, 9: 12}.get(q[x, y], q[x, y])
seto(11, (66, 66, 77)); seto(12, (45, 45, 54)); seto(13, (24, 24, 32))       # cargo negros
ow.putpalette(opal + [0] * (768 - 48))
ow.save(out('graphics/object_events/pics/people/adrian.png'))
with open(out('graphics/object_events/palettes/adrian.pal'), 'w') as fh:
    fh.write('JASC-PAL\r\n0100\r\n16\r\n')
    for i in range(16):
        fh.write('%d %d %d\r\n' % tuple(opal[i*3:i*3+3]))
print('ok')
