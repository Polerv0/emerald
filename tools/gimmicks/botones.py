#!/usr/bin/env python3
"""Redibuja los indicadores de mecánicas de combate (mega, Z, ultraexplosión,
Dinamax, Tera) como botones claros: "START" arriba y el nombre de la mecánica
debajo. Fotograma 0 = apagado (gris), fotograma 1 = activado (color).

Cada PNG es 32x64 indexado (dos fotogramas de 32x32). El botón ocupa las filas
1-18 de cada fotograma, que es lo que asoma junto a la barra de vida.

Uso: python3 tools/gimmicks/botones.py
"""
import os
from PIL import Image

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

FUENTE = {  # 3x5
    'A': ['.#.', '#.#', '###', '#.#', '#.#'],
    'D': ['##.', '#.#', '#.#', '#.#', '##.'],
    'E': ['###', '#..', '##.', '#..', '###'],
    'G': ['.##', '#..', '#.#', '#.#', '.##'],
    'L': ['#..', '#..', '#..', '#..', '###'],
    'M': ['#.#', '###', '###', '#.#', '#.#'],
    'R': ['##.', '#.#', '##.', '#.#', '#.#'],
    'S': ['.##', '#..', '.#.', '..#', '##.'],
    'T': ['###', '.#.', '.#.', '.#.', '.#.'],
    'U': ['#.#', '#.#', '#.#', '#.#', '###'],
    'X': ['#.#', '#.#', '.#.', '#.#', '#.#'],
    'Z': ['###', '..#', '.#.', '#..', '###'],
}

FUENTE4 = {  # 4x5, para el nombre de la mecánica
    'A': ['.##.', '#..#', '####', '#..#', '#..#'],
    'D': ['###.', '#..#', '#..#', '#..#', '###.'],
    'E': ['####', '#...', '###.', '#...', '####'],
    'G': ['.###', '#...', '#.##', '#..#', '.###'],
    'L': ['#...', '#...', '#...', '#...', '####'],
    'M': ['#..#', '####', '####', '#..#', '#..#'],
    'R': ['###.', '#..#', '###.', '#.#.', '#..#'],
    'T': ['####', '.##.', '.##.', '.##.', '.##.'],
    'U': ['#..#', '#..#', '#..#', '#..#', '.##.'],
    'X': ['#..#', '#..#', '.##.', '#..#', '#..#'],
    'Z': ['####', '..#.', '.#..', '#...', '####'],
}

BOTONES = {  # archivo: (texto, color encendido)
    'mega_trigger': ('MEGA', (200, 56, 168)),
    'z_move_trigger': ('Z', (224, 144, 24)),
    'burst_trigger': ('ULTRA', (232, 200, 40)),
    'dynamax_trigger': ('DMAX', (216, 40, 64)),
    'tera_trigger': ('TERA', (40, 160, 216)),
}

# 0 transparente, 1 borde, 2 cuerpo apagado, 3 texto apagado, 4 pastilla START,
# 5 cuerpo encendido, 6 texto encendido, 7 sombra, 8 borde encendido
def paleta(color):
    p = [(255, 0, 255), (40, 40, 48), (184, 184, 176), (56, 56, 64), (248, 248, 248),
         color, (255, 255, 255), (104, 104, 112), (255, 216, 72)]
    p += [(0, 0, 0)] * (16 - len(p))
    return [c for rgb in p for c in rgb]


def texto(px, s, x0, y0, c, fuente=FUENTE):
    x = x0
    for ch in s:
        g = fuente[ch]
        for yy in range(5):
            for xx in range(len(g[0])):
                if g[yy][xx] == '#':
                    px[x + xx, y0 + yy] = c
        x += len(g[0]) + 1


def ancho(s, fuente=FUENTE):
    return sum(len(fuente[ch][0]) + 1 for ch in s) - 1


def fotograma(px, oy, etiqueta, encendido):
    cuerpo, borde, letra = (5, 8, 6) if encendido else (2, 1, 3)
    if encendido and etiqueta in ('ULTRA', 'Z'):
        letra = 1
    x0, x1, y0, y1 = 0, 31, oy + 1, oy + 18
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            esquina = (x in (x0, x1)) and (y in (y0, y1))
            if esquina:
                continue
            borde_px = x in (x0, x1) or y in (y0, y1)
            px[x, y] = borde if borde_px else cuerpo
    # sombra inferior
    for x in range(x0 + 1, x1):
        px[x, y1 + 1] = 7
    # pastilla blanca con START
    for y in range(oy + 3, oy + 10):
        for x in range(5, 27):
            if (x in (5, 26)) and (y in (oy + 3, oy + 9)):
                continue
            px[x, y] = 4
    texto(px, 'START', 16 - ancho('START') // 2 - 1, oy + 4, 3)
    # nombre de la mecánica con la fuente de 4x5
    texto(px, etiqueta, 16 - (ancho(etiqueta, FUENTE4) + 1) // 2, oy + 11, letra, FUENTE4)


def main():
    for nombre, (etiqueta, color) in BOTONES.items():
        im = Image.new('P', (32, 64), 0)
        im.putpalette(paleta(color))
        px = im.load()
        fotograma(px, 0, etiqueta, False)
        fotograma(px, 32, etiqueta, True)
        im.save(f'{R}/graphics/battle_interface/{nombre}.png', transparency=0)
        print('generado', nombre)


if __name__ == '__main__':
    main()
