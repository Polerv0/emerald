#!/usr/bin/env python3
"""Crea los sprites de POLER (combate y mapa) a partir del Entrenador Guay:
sudadera verde, pantalones cargo negros, pelo corto negro y cara más
llena con cejas gruesas, bigote fino y perilla.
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

# ---------- imagen de combate (64x64) ----------
im = Image.open('graphics/trainers/front_pics/cooltrainer_m.png').copy()
p = im.load()
W, H = im.size
pal = im.getpalette()[:48]
def setc(i, rgb): pal[i*3:i*3+3] = list(rgb)
src = [[p[x, y] for x in range(W)] for y in range(H)]

def in_ball(x, y): return 34 <= x <= 44 and 14 <= y <= 21
def touches_bg(x, y):
    return any(0 <= x+dx < W and 0 <= y+dy < H and src[y+dy][x+dx] == 0
               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))

for y in range(H):
    for x in range(W):
        c = src[y][x]
        if in_ball(x, y):
            if c in (12, 13): p[x, y] = 14    # mitad inferior de la Ball -> blanco
            elif c in (5, 6): p[x, y] = 12    # mitad superior de la Ball -> rojo
            continue
        if 18 <= y <= 35:                     # sudadera
            if c == 8: p[x, y] = 15 if touches_bg(x, y) else 7
            elif c == 13 or c == 12: p[x, y] = 14 if y <= 22 else 6   # cordones / franja
        elif y >= 36:                         # pantalón cargo
            if c in (5, 6, 13, 12): p[x, y] = 13
            elif c == 7: p[x, y] = 8
            elif c == 8: p[x, y] = 15

# bolsillos cargo (lateral de cada pierna)
for x in range(36, 40): p[x, 45] = 8; p[x, 49] = 8
for y in range(46, 49): p[36, y] = 8; p[39, y] = 8
for x in range(28, 31): p[x, 44] = 15; p[x, 48] = 15
for y in range(45, 48): p[28, y] = 15

# pelo corto negro: se quita el peinado de arriba y se dibuja un corte pegado a la
# cabeza, con un flequillo corto; los lados quedan degradados en oscuro. ('.' no toca; O contorno, D oscuro, M medio, L brillo)
for y in range(9):
    for x in range(W):
        if src[y][x] in (9, 10, 11, 15) and not in_ball(x, y): p[x, y] = 0
PIEL = (1, 2, 3, 4)
def toca_piel(x, y):
    return any(src[y+dy][x+dx] in PIEL for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
for y in range(9, 18):                   # nuca rapada: fuera el pelo largo de detrás
    for x in range(W):
        if src[y][x] in (9, 10, 11) or (src[y][x] == 15 and x < 26):
            if y <= 13 and x >= 21:
                p[x, y] = 9                # nuca corta, en oscuro
            else:
                p[x, y] = 15 if toca_piel(x, y) else 0
for y in range(9, 15):                   # contorno de la nuca
    for x in range(1, 26):
        if p[x, y] == 9 and (p[x - 1, y] == 0 or p[x, y + 1] == 0):
            p[x, y] = 15
PELO = {   # columna 0 = x 18
    4:  "......OOOOOOOOOO.....",
    5:  "....OOLLMLLMLMMMOO...",
    6:  "...OLMMLMMLMMMMMMMO..",
    7:  "...ODMMMMMMMMMMMMMMO.",
    8:  "...ODMMMDMMMMDMMMMMO.",
    9:  "...ODDOMMOMMOMMOMMO..",
    10: "...ODO.OO.OO.OO.OO...",
    11: "...OO................",
}
for y, fila in PELO.items():
    for col, ch in enumerate(fila):
        if ch != '.':
            p[18 + col, y] = {'O': 15, 'D': 9, 'M': 11, 'L': 10}[ch]

# cara: cejas gruesas, bigote fino, perilla y mandíbula algo más ancha
for x in (27, 28, 29, 30, 32): p[x, 11] = 9
for x in (28, 29, 30): p[x, 16] = 4   # bigote fino
p[28, 17] = 3; p[29, 17] = 3
p[29, 18] = 9; p[30, 18] = 9
p[25, 17] = 3; p[26, 18] = 3; p[25, 18] = 15

setc(5, (148, 205, 115)); setc(6, (90, 164, 74)); setc(7, (49, 115, 49))   # verde
setc(8, (41, 41, 52)); setc(13, (74, 74, 86))                                # negro
setc(9, (16, 16, 24)); setc(11, (41, 41, 54)); setc(10, (90, 90, 110))     # pelo negro
setc(12, (230, 49, 41))                                                      # Ball
im.putpalette(pal + [0] * (768 - 48))
im.save(out('graphics/trainers/front_pics/poler.png'))

# ---------- sprite de mapa (16x32 x 9 fotogramas) ----------
ow = Image.open('graphics/object_events/pics/people/cooltrainer_m.png').copy()
q = ow.load()
opal = ow.getpalette()[:48]
def seto(i, rgb): opal[i*3:i*3+3] = list(rgb)
w, h = ow.size
for f in range(w // 16):
    for y in range(22, 32):
        for x in range(f * 16, f * 16 + 16):
            c = q[x, y]
            if y >= 26 or c == 10:            # pantalón y zapatos
                q[x, y] = {10: 5, 11: 6, 12: 7, 13: 14}.get(c, c)
seto(8, (90, 90, 110)); seto(9, (41, 41, 54)); seto(10, (16, 16, 24))       # pelo negro
seto(11, (115, 189, 90)); seto(12, (74, 148, 66)); seto(13, (41, 98, 41))     # sudadera
seto(5, (33, 33, 41)); seto(6, (82, 82, 96)); seto(7, (57, 57, 70)); seto(14, (41, 41, 52))  # cargo
ow.putpalette(opal + [0] * (768 - 48))
ow.save(out('graphics/object_events/pics/people/poler.png'))
with open(out('graphics/object_events/palettes/poler.pal'), 'w') as fh:
    fh.write('JASC-PAL\r\n0100\r\n16\r\n')
    for i in range(16):
        fh.write('%d %d %d\r\n' % tuple(opal[i*3:i*3+3]))
print('ok')
