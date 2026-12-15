#!/usr/bin/env python3
"""Sprites de espaldas de POLER y ADRIAN para la exhibición de Ciudad Algaria
(el jugador combate como uno de ellos). Recoloreados a partir de los de STEVEN
(POLER: pelo negro y sudadera verde) y WALLY (ADRIAN: rubio y camiseta roja).
Mismo formato que el original: 64x256 indexado, 4 fotogramas.

Uso: python3 tools/poler/espaldas.py  (desde la raíz del repo)."""
from PIL import Image

SPRITES = {
    'poler': ('steven', {
        9: (90, 90, 110), 10: (41, 41, 54), 11: (16, 16, 24),     # pelo negro
        7: (72, 152, 72), 8: (40, 104, 48),                       # sudadera verde
        5: (82, 82, 90), 6: (49, 49, 57),                         # ojo y sombras de la cara (antes compartían color con el traje)
    }, {7: 5, 8: 6}),
    'adrian': ('wally', {
        7: (248, 216, 96), 8: (216, 176, 56), 10: (176, 136, 40), 11: (120, 88, 24),  # pelo rubio
        9: (216, 64, 64), 13: (168, 40, 40), 14: (240, 112, 104),                    # camiseta roja
        5: (72, 72, 80), 6: (40, 40, 48),                                            # cargos negros
    }, {}),
}


def main():
    for nombre, (base, cambios, cabeza) in SPRITES.items():
        im = Image.open(f'graphics/trainers/back_pics/{base}.png')
        px = im.load()
        # en la cabeza (las 38 primeras filas de cada fotograma) esos índices son la cara, no la ropa
        for y in range(im.height):
            if y % 64 < 38:
                for x in range(im.width):
                    if px[x, y] in cabeza:
                        px[x, y] = cabeza[px[x, y]]
        pal = im.getpalette()[:48]
        for i, rgb in cambios.items():
            pal[3 * i:3 * i + 3] = rgb
        im.putpalette(pal)
        im.save(f'graphics/trainers/back_pics/{nombre}.png', transparency=0)
        print('generado', nombre)


if __name__ == '__main__':
    main()
