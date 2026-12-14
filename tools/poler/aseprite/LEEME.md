# Sprites de POLER en Aseprite

Dos archivos, listos para abrir en Aseprite:

| Archivo | Tamaño | Qué es |
|---|---|---|
| `poler_combate.aseprite` | 64×64, 1 fotograma | Imagen de entrenador en los combates |
| `poler_mapa.aseprite` | 16×32, 13 fotogramas | Sprite que anda por el mapa |

## Reglas de la GBA (importante)

- **16 colores como máximo**, contando el transparente. Los archivos ya vienen en
  modo *Indexado* con su paleta de 16; no lo cambies a RGB.
- **El color 0 de la paleta es el transparente** (el fondo). No pintes con él nada visible.
- Puedes cambiar los colores de la paleta (doble clic en un color), pero no añadas más de 16.
- No cambies el tamaño del lienzo.
- Puedes usar varias capas mientras dibujas; al importar se combinan las visibles.

## Animación del mapa

En la línea de tiempo hay 4 etiquetas; pulsa Play sobre cada una para verla en bucle:

| Etiqueta | Fotogramas | Contenido |
|---|---|---|
| Abajo | 1–4 | quieto, paso 1, quieto, paso 2 |
| Arriba | 5–8 | igual, de espaldas |
| Izquierda | 9–12 | igual, de perfil |
| Pose extra | 13 | pose de frente con los brazos; la animación normal no la usa, va incluida para no perderla |

- **La derecha no se dibuja**: el juego voltea la de la izquierda.
- Los fotogramas "quieto" de cada dirección son **celdas enlazadas**: si retocas
  el fotograma 1, el 3 cambia solo (lo mismo con 5/7 y 9/11).
- Cada paso dura 133 ms, el mismo ritmo que al andar en el juego.

## Meterlos en el juego

Guarda en Aseprite (Ctrl+S, mismo nombre y carpeta) y, desde la raíz del repo:

```bash
python3 tools/poler/sprites_aseprite.py importar
```

```bash
make -j8
```

Eso reescribe `graphics/trainers/front_pics/poler.png`,
`graphics/object_events/pics/people/poler.png` y
`graphics/object_events/palettes/poler.pal`.

Si quieres volver a sacar los `.aseprite` desde los PNG del juego:

```bash
python3 tools/poler/sprites_aseprite.py exportar
```

Ojo: `tools/poler/sprites.py` genera la versión original a partir del
Entrenador Guay. Si lo vuelves a ejecutar, **pisa tus cambios**; una vez que
edites en Aseprite, usa solo `importar`.
