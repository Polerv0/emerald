#!/usr/bin/env python3
"""Pasa los sprites de POLER entre el juego y Aseprite.

  python3 tools/poler/sprites_aseprite.py exportar   # PNG del juego -> tools/poler/aseprite/*.aseprite
  python3 tools/poler/sprites_aseprite.py importar   # *.aseprite -> PNG y paleta del juego

Ejecutar desde la raíz del repo. Ver tools/poler/aseprite/LEEME.md.
"""
import os
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aseprite  # noqa: E402

DIR = 'tools/poler/aseprite'
PIC_PNG = 'graphics/trainers/front_pics/poler.png'
OW_PNG = 'graphics/object_events/pics/people/poler.png'
OW_PAL = 'graphics/object_events/palettes/poler.pal'
PIC_ASE = os.path.join(DIR, 'poler_combate.aseprite')
OW_ASE = os.path.join(DIR, 'poler_mapa.aseprite')

# Línea de tiempo de Aseprite -> fotograma de la hoja del juego (16x32 cada uno).
# Hoja del juego: 0 quieto abajo, 1 quieto arriba, 2 quieto izquierda,
# 3-4 andar abajo, 5-6 andar arriba, 7-8 andar izquierda, 9 pose extra.
# La derecha no se dibuja: el juego voltea la izquierda.
TIMELINE = [0, 3, 0, 4, 1, 5, 1, 6, 2, 7, 2, 8, 9]
TAGS = [('Abajo', 0, 3, 0), ('Arriba', 4, 7, 0), ('Izquierda', 8, 11, 0), ('Pose extra', 12, 12, 0)]
PASO_MS = 133  # 8 fotogramas de la GBA por paso al andar


def paleta(im):
    pal = im.getpalette()[:48]
    pal += [0] * (48 - len(pal))
    return [tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]


def filas(im, x0=0, w=None):
    w = w or im.width
    p = im.load()
    return [[p[x0 + x, y] for x in range(w)] for y in range(im.height)]


def exportar():
    os.makedirs(DIR, exist_ok=True)
    pic = Image.open(PIC_PNG)
    aseprite.escribir(PIC_ASE, pic.width, pic.height, paleta(pic), [filas(pic)], [100],
                      layer_name='POLER')
    ow = Image.open(OW_PNG)
    hoja = [filas(ow, f * 16, 16) for f in range(ow.width // 16)]
    frames, visto = [], {}
    for i, f in enumerate(TIMELINE):
        if f in visto:              # celda enlazada: editas el quieto una vez y cambia en todas
            frames.append(visto[f])
        else:
            visto[f] = i
            frames.append(hoja[f])
    aseprite.escribir(OW_ASE, 16, 32, paleta(ow), frames, [PASO_MS] * len(frames),
                      tags=TAGS, layer_name='POLER')
    print('Creados', PIC_ASE, 'y', OW_ASE)


def a_png(w, h, pal, rows, path):
    if any(v > 15 for row in rows for v in row):
        sys.exit('%s: usa colores por encima del 16. La GBA solo admite 16 por sprite '
                 '(el primero es el transparente).' % path)
    im = Image.new('P', (w, h))
    im.putdata([v for row in rows for v in row])
    flat = [c for rgb in (pal + [(0, 0, 0)] * 16)[:16] for c in rgb]
    im.putpalette(flat + [0] * (768 - len(flat)))
    im.save(path)


def importar():
    w, h, pal, frames, _ = aseprite.leer(PIC_ASE)
    if (w, h) != (64, 64):
        sys.exit('%s tiene que medir 64x64 (mide %dx%d)' % (PIC_ASE, w, h))
    a_png(w, h, pal, frames[0], PIC_PNG)

    w, h, pal, frames, _ = aseprite.leer(OW_ASE)
    if (w, h) != (16, 32) or len(frames) != len(TIMELINE):
        sys.exit('%s tiene que medir 16x32 y tener %d fotogramas (tiene %dx%d y %d)'
                 % (OW_ASE, len(TIMELINE), w, h, len(frames)))
    hoja = {}
    for i, f in enumerate(TIMELINE):
        if f in hoja and hoja[f] != frames[i]:
            print('Aviso: el fotograma %d de Aseprite no coincide con el %d (los dos son el '
                  'mismo dibujo en el juego); se usa el primero.' % (i + 1, TIMELINE.index(f) + 1))
        hoja.setdefault(f, frames[i])
    n = max(TIMELINE) + 1
    rows = [sum((hoja[f][y] for f in range(n)), []) for y in range(32)]
    a_png(16 * n, 32, pal, rows, OW_PNG)
    with open(OW_PAL, 'w') as fh:
        fh.write('JASC-PAL\r\n0100\r\n16\r\n')
        for r, g, b in (pal + [(0, 0, 0)] * 16)[:16]:
            fh.write('%d %d %d\r\n' % (r, g, b))
    print('Actualizados', PIC_PNG, OW_PNG, 'y', OW_PAL, '- ahora compila con make')


if __name__ == '__main__':
    {'exportar': exportar, 'importar': importar}.get(
        sys.argv[1] if len(sys.argv) > 1 else '', lambda: sys.exit(__doc__))()
