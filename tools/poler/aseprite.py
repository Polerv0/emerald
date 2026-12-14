#!/usr/bin/env python3
"""Lectura y escritura mínima de archivos .aseprite en modo indexado (8 bits).

Solo cubre lo que hace falta para los sprites de la GBA: una o varias capas
normales, celdas comprimidas o enlazadas, paleta y etiquetas de animación.
Formato: https://github.com/aseprite/aseprite/blob/main/docs/ase-file-specs.md
"""
import struct
import zlib

CHUNK_LAYER = 0x2004
CHUNK_CEL = 0x2005
CHUNK_TAGS = 0x2018
CHUNK_PALETTE = 0x2019
CHUNK_OLD_PALETTE = 0x0004


def _string(s):
    b = s.encode('utf-8')
    return struct.pack('<H', len(b)) + b


def _chunk(kind, data):
    return struct.pack('<IH', len(data) + 6, kind) + data


def escribir(path, width, height, palette, frames, durations, tags=(), layer_name='Sprite'):
    """palette: lista de (r, g, b) (el índice 0 es transparente).
    frames: lista de imágenes, cada una una lista de filas de índices, o un
    entero n para enlazar la celda con el fotograma n.
    durations: milisegundos por fotograma. tags: lista de (nombre, desde, hasta, dirección)."""
    body = b''
    for i, (frame, dur) in enumerate(zip(frames, durations)):
        chunks = []
        if i == 0:
            n = len(palette)
            pal = struct.pack('<III8x', n, 0, n - 1)
            for k, (r, g, b) in enumerate(palette):
                pal += struct.pack('<HBBBB', 0, r, g, b, 0 if k == 0 else 255)
            chunks.append(_chunk(CHUNK_PALETTE, pal))
            chunks.append(_chunk(CHUNK_LAYER, struct.pack('<HHHHHHB3x', 3, 0, 0, 0, 0, 0, 255) + _string(layer_name)))
            if tags:
                t = struct.pack('<H8x', len(tags))
                for name, a, b, direction in tags:
                    t += struct.pack('<HHBH6x3Bx', a, b, direction, 0, 0, 0, 0) + _string(name)
                chunks.append(_chunk(CHUNK_TAGS, t))
        if isinstance(frame, int):
            cel = struct.pack('<HhhBHh5x', 0, 0, 0, 255, 1, 0) + struct.pack('<H', frame)
        else:
            raw = bytes(v for row in frame for v in row)
            cel = struct.pack('<HhhBHh5x', 0, 0, 0, 255, 2, 0) + struct.pack('<HH', width, height) + zlib.compress(raw)
        chunks.append(_chunk(CHUNK_CEL, cel))
        data = b''.join(chunks)
        body += struct.pack('<IHHH2xI', len(data) + 16, 0xF1FA, len(chunks), dur, len(chunks)) + data
    header = struct.pack('<IHHHHHIHII', 128 + len(body), 0xA5E0, len(frames), width, height, 8, 1, 100, 0, 0)
    header += struct.pack('<B3xHBBhhHH84x', 0, len(palette), 1, 1, 0, 0, 16, 16)
    assert len(header) == 128
    with open(path, 'wb') as f:
        f.write(header + body)


def leer(path):
    """Devuelve (ancho, alto, paleta [(r,g,b)], fotogramas [filas de índices], etiquetas).
    Las capas visibles se combinan de abajo arriba; el índice 0 es transparente."""
    d = open(path, 'rb').read()
    _, magic, nframes, w, h, depth = struct.unpack_from('<IHHHHH', d, 0)
    if magic != 0xA5E0:
        raise ValueError('%s no es un archivo de Aseprite' % path)
    if depth != 8:
        raise ValueError('%s: el sprite tiene que estar en modo Indexado (Sprite > Modo de color > Indexado)' % path)
    transp = d[28]
    pos = 128
    palette, layers, tags, frames = [], [], [], []
    cels_by_frame = []
    for fi in range(nframes):
        size, fmagic, old_n, _dur = struct.unpack_from('<IHHH', d, pos)
        new_n = struct.unpack_from('<I', d, pos + 12)[0]
        n = new_n or old_n
        p = pos + 16
        cels = {}
        for _ in range(n):
            csize, ctype = struct.unpack_from('<IH', d, p)
            c = p + 6
            if ctype == CHUNK_PALETTE:
                total, first, last = struct.unpack_from('<III', d, c)
                palette += [(0, 0, 0)] * max(0, total - len(palette))
                q = c + 20
                for k in range(first, last + 1):
                    flags, r, g, b, a = struct.unpack_from('<HBBBB', d, q)
                    palette[k] = (r, g, b)
                    q += 6
                    if flags & 1:
                        q += 2 + struct.unpack_from('<H', d, q)[0]
            elif ctype == CHUNK_LAYER:
                flags, ltype = struct.unpack_from('<HH', d, c)
                layers.append({'visible': bool(flags & 1), 'type': ltype})
            elif ctype == CHUNK_TAGS:
                nt = struct.unpack_from('<H', d, c)[0]
                q = c + 10
                for _ in range(nt):
                    a, b = struct.unpack_from('<HH', d, q)
                    ln = struct.unpack_from('<H', d, q + 17)[0]
                    tags.append((d[q + 19:q + 19 + ln].decode('utf-8'), a, b))
                    q += 19 + ln
            elif ctype == CHUNK_CEL:
                li, x, y, _op, ctype2 = struct.unpack_from('<HhhBH', d, c)
                q = c + 16
                if ctype2 == 1:
                    cels[li] = ('link', struct.unpack_from('<H', d, q)[0])
                elif ctype2 in (0, 2):
                    cw, ch = struct.unpack_from('<HH', d, q)
                    raw = d[q + 4:p + csize]
                    if ctype2 == 2:
                        raw = zlib.decompress(raw)
                    cels[li] = ('img', x, y, cw, ch, raw)
            p += csize
        cels_by_frame.append(cels)
        pos += size
    for fi in range(nframes):
        img = [[transp] * w for _ in range(h)]
        for li, layer in enumerate(layers):
            if not layer['visible'] or layer['type'] != 0:
                continue
            cel = cels_by_frame[fi].get(li)
            if cel and cel[0] == 'link':
                cel = cels_by_frame[cel[1]].get(li)
            if not cel:
                continue
            _, x, y, cw, ch, raw = cel
            for yy in range(ch):
                for xx in range(cw):
                    v = raw[yy * cw + xx]
                    if v != transp and 0 <= x + xx < w and 0 <= y + yy < h:
                        img[y + yy][x + xx] = v
        if transp != 0:
            img = [[0 if v == transp else v for v in row] for row in img]
        frames.append(img)
    return w, h, palette, frames, tags
