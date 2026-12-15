#!/usr/bin/env python3
"""Música original para POLER y ADRIAN. Genera los MIDI en sound/songs/midi/;
el build los convierte con mid2agb según sound/songs/midi/midi.cfg.

  mus_encounter_poler.mid  Encuentro con POLER (Mi menor, 140 ppm). Voicegroup encounter_cool.
  mus_encounter_adrian.mid Encuentro con ADRIAN (Re mayor, 120 ppm, orquestal con coro). Voicegroup adrian_epico.
  mus_vs_poler.mid         Combate contra POLER en la historia (Mi menor, 176 ppm, rock). Voicegroup poler_combate.
  mus_vs_poler_adrian.mid  Combate final POLER contra ADRIAN (Do menor, 184 ppm). Voicegroup poler_vs_adrian:
                           guitarras de POLER + orquesta y coro de ADRIAN; en el clímax suenan los dos temas a la vez.

Notación de las melodías: "E5/4" = Mi5 durante 4 semicorcheas; "r/4" = silencio.
Cada canción tiene una intro y un bucle (marcadores "[" y "]" que entiende mid2agb).

Uso: python3 tools/musica/componer.py
"""
import os
import struct

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DIV = 24            # ticks por negra
S = DIV // 4        # semicorchea
COMPAS = 16 * S

NOTAS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def nota(n):
    base = NOTAS[n[0]]
    i = 1
    while i < len(n) and n[i] in '#b':
        base += 1 if n[i] == '#' else -1
        i += 1
    return base + 12 * (int(n[i:]) + 1)


def melodia(texto):
    """Devuelve [(nota o None, duración en ticks)]."""
    out = []
    for tok in texto.split():
        if tok == '|':
            continue
        n, d = tok.split('/')
        out.append((None if n == 'r' else nota(n), int(d) * S))
    return out


ACORDES = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'm7': (0, 3, 7, 10), 'dim': (0, 3, 6), 'sus': (0, 5, 7)}


def acorde(nombre):
    """'Em' -> (raíz midi en octava 3, intervalos)."""
    raiz = nombre[0]
    i = 1
    if len(nombre) > 1 and nombre[1] in '#b':
        i = 2
    return nota(nombre[:i] + '3'), ACORDES[nombre[i:]]


class Pista:
    def __init__(self, canal, programa, volumen=100, pan=64, eco=0):
        self.canal, self.ev = canal, []
        self.ev.append((0, bytes([0xC0 | canal, programa])))
        self.ev.append((0, bytes([0xB0 | canal, 7, volumen])))
        self.ev.append((0, bytes([0xB0 | canal, 10, pan])))
        if eco:
            self.ev.append((0, bytes([0xB0 | canal, 21, eco])))   # LFO/vibrato de mid2agb (cc21 = lfos)
        self.t = 0

    def tocar(self, n, dur, vel=96, legato=0.9):
        if n is not None:
            fin = max(1, int(dur * legato))
            self.ev.append((self.t, bytes([0x90 | self.canal, n, vel])))
            self.ev.append((self.t + fin, bytes([0x80 | self.canal, n, 0])))
        self.t += dur

    def acorde(self, ns, dur, vel=80, legato=0.95):
        for n in ns:
            self.ev.append((self.t, bytes([0x90 | self.canal, n, vel])))
            self.ev.append((self.t + int(dur * legato), bytes([0x80 | self.canal, n, 0])))
        self.t += dur

    def melodia(self, texto, vel=100, transp=0, legato=0.9):
        for n, d in melodia(texto):
            self.tocar(None if n is None else n + transp, d, vel, legato)

    def silencio(self, dur):
        self.t += dur


def escribir(nombre, ppm, pistas, bucle_ini, bucle_fin):
    def vlq(v):
        b = [v & 0x7F]
        v >>= 7
        while v:
            b.insert(0, (v & 0x7F) | 0x80)
            v >>= 7
        return bytes(b)

    def chunk(eventos):
        eventos = sorted(eventos, key=lambda e: (e[0], 0 if e[1][0] & 0xF0 == 0x80 else 1))
        out, t = b'', 0
        for tick, data in eventos:
            out += vlq(tick - t) + data
            t = tick
        out += vlq(0) + b'\xff\x2f\x00'
        return b'MTrk' + struct.pack('>I', len(out)) + out

    tempo = int(60000000 / ppm)
    meta = [(0, b'\xff\x58\x04\x04\x02\x18\x08'), (0, b'\xff\x51\x03' + tempo.to_bytes(3, 'big')),
            (bucle_ini, b'\xff\x06\x01['), (bucle_fin, b'\xff\x06\x01]')]
    datos = b'MThd' + struct.pack('>IHHH', 6, 1, len(pistas) + 1, DIV) + chunk(meta)
    for p in pistas:
        # recorta en el final del bucle: nada empieza ahí y lo que sigue sonando se corta en él
        ev = []
        for t, d in p.ev:
            if d[0] & 0xF0 == 0x80:
                ev.append((min(t, bucle_fin), d))
            elif t < bucle_fin:
                ev.append((t, d))
        datos += chunk(ev)
    with open(f'{R}/sound/songs/midi/{nombre}.mid', 'wb') as f:
        f.write(datos)
    print('generado', nombre)


# ---------------------------------------------------------------- utilidades de acompañamiento

def bajo_octavas(p, acordes, vel=104, patron='RORORO55'):
    """Bajo de corcheas: R = raíz, O = raíz +12, 5 = quinta."""
    for a in acordes:
        r, iv = acorde(a)
        r -= 12
        for c in patron:
            n = r + {'R': 0, 'O': 12, '5': 7, '3': iv[1]}[c]
            p.tocar(n, 2 * S, vel, 0.7)


def arpegio(p, acordes, octava=5, vel=70, paso=S, orden=(0, 1, 2, 1)):
    for a in acordes:
        r, iv = acorde(a)
        r += 12 * (octava - 3)
        notas = [r + i for i in iv] + [r + 12]
        for k in range(COMPAS // paso):
            p.tocar(notas[orden[k % len(orden)] % len(notas)], paso, vel, 0.8)


def pad(p, acordes, octava=4, vel=64):
    for a in acordes:
        r, iv = acorde(a)
        r += 12 * (octava - 3)
        p.acorde([r + i for i in iv[:3]], COMPAS, vel)


def bateria(p, compases, kick=36, snare=38, relleno_cada=8, vel=110):
    for b in range(compases):
        relleno = relleno_cada and (b % relleno_cada == relleno_cada - 1)
        for k in range(16):
            ev = []
            if k in (0, 6, 8):
                ev.append(kick)
            if k in (4, 12) or (relleno and k >= 12):
                ev.append(snare)
            for n in ev:
                p.ev.append((p.t, bytes([0x90 | p.canal, n, vel])))
                p.ev.append((p.t + S, bytes([0x80 | p.canal, n, 0])))
            p.t += S


def charles(p, compases, n=76, vel=70):
    for _ in range(compases * 8):
        p.tocar(n, 2 * S, vel, 0.3)


# ---------------------------------------------------------------- 1. ENCUENTRO CON POLER

def poler():
    intro_acordes = ['Em', 'Em']
    a_acordes = ['Em', 'D', 'Em', 'Bm', 'C', 'D', 'B7', 'Em']
    b_acordes = ['C', 'Am', 'D', 'G', 'Em', 'Am', 'Em', 'B7']
    acordes = a_acordes + b_acordes

    tromp = Pista(0, 56, 110, 64, eco=0)
    tromp.melodia('E5/2 r/2 E5/2 r/2 G5/2 r/2 A5/2 B5/2 | B5/12 r/4')
    MEL_A = ('E5/3 G5/3 B5/2 A5/4 G5/4 | F#5/3 G5/3 A5/2 B5/8 | E5/3 G5/3 B5/2 D6/4 C6/4 | B5/6 A5/2 G5/4 F#5/4 | '
             'C6/3 B5/3 A5/2 G5/4 E5/4 | D5/3 E5/3 F#5/2 G5/4 A5/4 | B5/3 A5/3 G5/2 F#5/4 D#5/4 | E5/12 r/4')
    tromp.melodia(MEL_A)
    tromp.silencio(8 * COMPAS)              # en la parte B canta el PSG

    psg = Pista(1, 80, 90, 40)
    psg.silencio(2 * COMPAS)
    arpegio(psg, a_acordes, octava=4, vel=50)
    psg.melodia('G5/2 G5/2 r/2 G5/2 A5/4 B5/4 | C6/6 B5/2 A5/8 | F#5/2 F#5/2 r/2 F#5/2 G5/4 A5/4 | B5/6 A5/2 G5/8 | '
                'E5/2 G5/2 B5/2 E6/2 D6/4 B5/4 | C6/4 A5/4 F#5/4 D#5/4 | E5/4 B4/4 E5/4 G5/4 | F#5/8 B4/8', vel=100)

    arp = Pista(2, 81, 70, 90)
    arp.silencio(2 * COMPAS)
    arp.silencio(8 * COMPAS)
    arpegio(arp, b_acordes, octava=4, vel=55, orden=(0, 2, 1, 3))

    bajo = Pista(3, 36, 120, 64)
    bajo_octavas(bajo, intro_acordes + acordes)

    org = Pista(4, 17, 70, 70)
    pad(org, intro_acordes + acordes, octava=4, vel=60)

    bat = Pista(5, 0, 110, 64)
    bateria(bat, 2 + len(acordes))
    hh = Pista(6, 127, 80, 50)
    charles(hh, 2 + len(acordes))

    escribir('mus_encounter_poler', 140, [tromp, psg, arp, bajo, org, bat, hh], 2 * COMPAS, (2 + len(acordes)) * COMPAS)


# ---------------------------------------------------------------- utilidades de percusión

def golpe(p, t, n, vel, dur=S):
    p.ev.append((t, bytes([0x90 | p.canal, n, vel])))
    p.ev.append((t + dur, bytes([0x80 | p.canal, n, 0])))


def ritmo(p, compases, patron, relleno=None, cada=4, platos=None, plato=49):
    """patron / relleno: {nota: cadena de 16 pasos}; 'X' fuerte, 'x' normal, 'o' suave, '.' nada.
    El relleno sustituye al patrón en el último compás de cada grupo de `cada`.
    `platos`: cada cuántos compases suena el plato en el primer tiempo."""
    fuerza = {'X': 120, 'x': 100, 'o': 70}
    for b in range(compases):
        pat = relleno if (relleno and b % cada == cada - 1) else patron
        if platos and b % platos == 0:
            golpe(p, p.t, plato, 120, 8 * S)
        for n, cad in pat.items():
            for k, c in enumerate(cad):
                if c in fuerza:
                    golpe(p, p.t + k * S, n, fuerza[c])
        p.t += COMPAS


def redoble_timbal(p, n, compases, vel0=50, vel1=120):
    pasos = compases * 16
    for k in range(pasos):
        p.tocar(n, S, int(vel0 + (vel1 - vel0) * k / pasos), 0.95)


def ostinato(p, acordes, octava=4, vel=84, figura=(0, 7, 12, 7)):
    """Cuerdas en semicorcheas: raíz, quinta, octava... (motor épico)."""
    for a in acordes:
        r, iv = acorde(a)
        r += 12 * (octava - 3)
        for k in range(16):
            f = figura[k % len(figura)]
            p.tocar(r + (iv[1] if f == 'T' else f), S, vel if k % 4 else vel + 16, 0.85)


def acordes_largos(p, acordes, octava=4, vel=80, voces=3, dur=COMPAS):
    for a in acordes:
        r, iv = acorde(a)
        r += 12 * (octava - 3)
        p.acorde([r + i for i in iv[:voces]], dur, vel)


def power_chords(p, acordes, vel=104, patron='XxxXxxXx', voces=2):
    """Guitarra rítmica: quinta de potencia (raíz, quinta, octava) en corcheas con acentos."""
    for a in acordes:
        r, _ = acorde(a)
        r -= 12
        if r < 40:
            r += 12
        for c in patron:
            v = vel if c == 'X' else vel - 30
            p.acorde([r, r + 7, r + 12][:voces], 2 * S, v, 0.6 if c != 'X' else 0.9)


# ---------------------------------------------------------------- 2. ENCUENTRO CON ADRIAN (épico)

def adrian():
    """Re mayor, 120 ppm, orquesta completa: coro, taikos, timbales, metales y cuerdas en ostinato.
    Usa bVI y bVII (Si bemol y Do) para la subida heroica hacia Re."""
    intro = ['D', 'D', 'Bb', 'C']
    A = ['D', 'Bb', 'C', 'D', 'G', 'Bm', 'Bb', 'A']
    B = ['G', 'A', 'F#m', 'Bm', 'G', 'A', 'Bb', 'C']
    bucle = A + B
    total = len(intro) + len(bucle)

    # trompetas: fanfarria y, en B, el tema una octava arriba
    tromp = Pista(0, 56, 118, 58)
    tromp.silencio(2 * COMPAS)
    tromp.melodia('D5/2 D5/1 D5/1 D5/4 A4/4 D5/4 | F5/4 G5/4 A5/2 G5/2 F5/2 E5/2', legato=0.85)
    tromp.silencio(8 * COMPAS)
    tromp.melodia('D6/6 B5/2 G5/8 | E6/6 C#6/2 A5/8 | F#6/4 E6/4 C#6/4 A5/4 | D6/8 F#6/8 | '
                  'G6/6 F#6/2 E6/4 D6/4 | E6/6 D6/2 C#6/4 A5/4 | D6/6 F6/2 Bb6/8 | C6/4 E6/4 G6/8')

    # trompas: el tema de ADRIAN en A, contracanto en B
    trompa = Pista(1, 60, 120, 76)
    trompa.silencio(2 * COMPAS)
    trompa.melodia('D4/2 D4/1 D4/1 D4/4 A3/4 D4/4 | D4/4 E4/4 F4/2 E4/2 D4/2 C4/2', legato=0.85)
    trompa.melodia('D5/4 F#5/2 A5/10 | Bb5/4 A5/2 F5/6 D5/4 | E5/4 G5/2 C6/6 G5/4 | A5/8 F#5/4 A5/4 | '
                   'B5/4 D6/2 G6/6 D6/4 | F#6/6 E6/2 D6/4 B5/4 | D6/4 C6/2 Bb5/6 F5/4 | E5/2 F#5/2 G5/2 A5/2 C#6/8',
                   transp=-12)
    trompa.melodia('B4/8 D5/8 | C#5/8 E5/8 | C#5/8 A4/8 | B4/8 D5/8 | B4/8 D5/8 | C#5/8 E5/8 | D5/8 F5/8 | E5/8 G5/8')

    # coro: acordes largos en todo el bucle, entra creciendo en la intro
    coro = Pista(2, 52, 96, 40)
    coro.silencio(2 * COMPAS)
    acordes_largos(coro, intro[2:] + bucle, octava=4, vel=90, voces=2)

    # cuerdas: ostinato en semicorcheas
    cuerdas = Pista(3, 48, 100, 92)
    for _k in range(2):
        cuerdas.acorde([nota('D4'), nota('A4')], COMPAS, 70)
    ostinato(cuerdas, intro[2:], octava=4, vel=80)
    ostinato(cuerdas, A, octava=4, vel=80, figura=(0, 7, 12, 7, 'T', 7, 12, 7))
    ostinato(cuerdas, B, octava=5, vel=78, figura=(0, 'T', 7, 12))

    bajo = Pista(4, 33, 122, 64)
    for _k in range(2):
        bajo.tocar(nota('D2'), COMPAS, 110)
    for a in intro[2:] + bucle:
        r, _ = acorde(a)
        r -= 12
        for k, d in enumerate((6, 2, 4, 4)):
            bajo.tocar(r + (12 if k == 2 else 0), d * S, 112, 0.8)

    timbal = Pista(5, 47, 116, 64)
    redoble_timbal(timbal, nota('D3'), 2)
    for a in intro[2:] + bucle:
        r, _ = acorde(a)
        n = 48 + (r - 48) % 12
        if n > 55:
            n -= 12
        timbal.tocar(n, 4 * S, 118)
        timbal.silencio(4 * S)
        timbal.tocar(n, 2 * S, 96)
        timbal.tocar(n, 2 * S, 110)
        timbal.silencio(4 * S)

    # percusión: taikos (36), caja orquestal (40), platos (49, 57) y plato al revés (60) en la intro
    perc = Pista(6, 0, 118, 64)
    golpe(perc, 0, 60, 120, 2 * COMPAS)
    perc.silencio(2 * COMPAS)
    patron = {36: 'X.....x.X.......', 40: '....x.......x..o', 50: '..........o.....'}
    relleno = {36: 'X.....x.X.......', 40: '....x...xoxoXxXx', 50: '..o.o...........'}
    ritmo(perc, 2 + len(bucle), patron, relleno, cada=4, platos=4)

    # PSG: arpegio brillante por encima (solo en B)
    psg = Pista(7, 80, 50, 30)
    psg.silencio(4 * COMPAS + 8 * COMPAS)
    arpegio(psg, B, octava=5, vel=60, orden=(0, 1, 2, 3))

    escribir('mus_encounter_adrian', 120, [tromp, trompa, coro, cuerdas, bajo, timbal, perc, psg],
             4 * COMPAS, total * COMPAS)


# ---------------------------------------------------------------- 4. COMBATE CONTRA POLER (rock)

def vs_poler():
    """Mi menor, 176 ppm. Guitarras distorsionadas, bajo sintetizado y batería de rock.
    El tema del encuentro de POLER pasa a la guitarra solista; en B lo responde la trompeta."""
    intro = ['Em', 'Em', 'C', 'B']
    A = ['Em', 'C', 'D', 'B', 'Em', 'C', 'Am', 'B7']
    B = ['C', 'D', 'Bm', 'Em', 'C', 'D', 'B', 'B7']
    C = ['Am', 'Em', 'C', 'D', 'Am', 'Em', 'C', 'B']
    bucle = A + B + C
    total = len(intro) + len(bucle)

    solista = Pista(0, 30, 112, 70)
    solista.silencio(2 * COMPAS)
    solista.melodia('E5/2 E5/2 G5/2 E5/2 A5/2 G5/2 E5/2 D5/2 | E5/2 G5/2 B5/2 G5/2 C6/2 B5/2 G5/2 E5/2 | '
                    'G5/4 E5/4 C5/4 E5/4 | F#5/4 D#5/4 B4/8', legato=0.85)
    solista.melodia('E5/3 G5/3 B5/2 A5/4 G5/4 | F#5/3 G5/3 A5/2 B5/8 | E5/3 G5/3 B5/2 D6/4 C6/4 | B5/6 A5/2 G5/4 F#5/4 | '
                    'E5/3 G5/3 B5/2 E6/4 D6/4 | C6/3 B5/3 A5/2 G5/4 E5/4 | C6/3 B5/3 A5/2 E5/4 A5/4 | B5/12 r/4')
    solista.silencio(8 * COMPAS)
    solista.melodia('A5/2 C6/2 E6/2 C6/2 B5/2 A5/2 G5/2 E5/2 | G5/2 B5/2 E6/2 B5/2 G5/2 E5/2 B4/2 E5/2 | '
                    'C6/2 E6/2 G6/2 E6/2 C6/2 G5/2 E5/2 G5/2 | D6/2 F#6/2 A6/2 F#6/2 D6/2 A5/2 F#5/2 A5/2 | '
                    'E6/6 C6/2 A5/8 | G5/6 B5/2 E6/8 | G6/4 F#6/4 E6/4 C6/4 | B5/8 D#6/8', legato=0.85)

    ritmica = Pista(1, 31, 100, 40)
    power_chords(ritmica, intro[:2], patron='XxxxXxxx')
    power_chords(ritmica, intro[2:] + bucle)

    tromp = Pista(2, 56, 112, 84)
    tromp.silencio(4 * COMPAS + 8 * COMPAS)
    tromp.melodia('C6/6 B5/2 G5/8 | D6/6 C6/2 A5/8 | F#6/6 D6/2 B5/8 | G6/12 r/4 | '
                  'E6/6 D6/2 C6/8 | F#6/6 E6/2 D6/8 | D#6/4 F#6/4 B6/8 | A6/4 F#6/4 D#6/8')
    tromp.melodia('A5/16 | B5/16 | C6/16 | D6/16 | E6/8 C6/8 | B5/8 G5/8 | E6/16 | D#6/16', vel=90)

    cuerdas = Pista(3, 48, 80, 100)
    cuerdas.silencio(4 * COMPAS)
    acordes_largos(cuerdas, A, octava=4, vel=72)
    ostinato(cuerdas, B, octava=4, vel=70, figura=(0, 7, 12, 7))
    acordes_largos(cuerdas, C, octava=4, vel=78)

    bajo = Pista(4, 38, 124, 64)
    for a in intro + bucle:
        r, _ = acorde(a)
        r -= 12
        for k in range(8):
            bajo.tocar(r + (12 if k in (3, 7) else 0), 2 * S, 116, 0.7)

    psg = Pista(5, 82, 52, 24)
    psg.silencio(4 * COMPAS)
    arpegio(psg, A, octava=5, vel=55, orden=(0, 1, 2, 3, 2, 1, 0, 1))
    psg.silencio(8 * COMPAS)
    arpegio(psg, C, octava=5, vel=55, orden=(0, 2, 1, 3))

    bat = Pista(6, 0, 116, 64)
    golpe(bat, 0, 57, 120, 8 * S)
    rock = {36: 'X.....x.X.x.....', 38: '....X.......X...', 42: 'o.o.o.o.o.o.o.o.'}
    relleno = {36: 'X.....x.X.......', 38: '....X...xxXxXXXX', 42: 'o.o.o.o.........'}
    intro_pat = {36: 'X...X...X...X...', 42: 'o.o.o.o.o.o.o.o.'}
    ritmo(bat, 2, intro_pat, {36: 'X...X...X...X...', 38: '........xxXxXXXX'}, cada=2)
    ritmo(bat, 2 + len(bucle), rock, relleno, cada=4, platos=4, plato=57)

    escribir('mus_vs_poler', 176, [solista, ritmica, tromp, cuerdas, bajo, psg, bat], 4 * COMPAS, total * COMPAS)


# ---------------------------------------------------------------- 3. COMBATE FINAL POLER CONTRA ADRIAN

def final():
    """Do menor, 184 ppm. Voicegroup poler_vs_adrian: las guitarras de POLER y la orquesta de ADRIAN.
    Intro, y un bucle de cuatro partes:
      A  POLER: rock, la guitarra solista toca su tema.
      B  ADRIAN: orquesta y coro, las trompas tocan su tema (en Mi bemol).
      C  Duelo: guitarra y trompeta se contestan cada dos compases.
      D  Clímax: el tema de POLER en la guitarra y el de ADRIAN en los metales, a la vez."""
    intro = ['Cm', 'Cm', 'Ab', 'G']
    A = ['Cm', 'Bb', 'Cm', 'Gm', 'Ab', 'Bb', 'G7', 'Cm']
    B = ['Eb', 'Cb', 'Db', 'Eb', 'Ab', 'Cm', 'Cb', 'Bb']
    C = ['Cm', 'Bb', 'Ab', 'Bb', 'Cm', 'Bb', 'Ab', 'G']
    D = A
    bucle = A + B + C + D
    total = len(intro) + len(bucle)
    TEMA_POLER = ('E5/3 G5/3 B5/2 A5/4 G5/4 | F#5/3 G5/3 A5/2 B5/8 | E5/3 G5/3 B5/2 D6/4 C6/4 | B5/6 A5/2 G5/4 F#5/4 | '
                  'C6/3 B5/3 A5/2 G5/4 E5/4 | D5/3 E5/3 F#5/2 G5/4 A5/4 | B5/3 A5/3 G5/2 F#5/4 D#5/4 | E5/12 r/4')
    TEMA_ADRIAN = ('D5/4 F#5/2 A5/10 | Bb5/4 A5/2 F5/6 D5/4 | E5/4 G5/2 C6/6 G5/4 | A5/8 F#5/4 A5/4 | '
                   'B5/4 D6/2 G6/6 D6/4 | F#6/6 E6/2 D6/4 B5/4 | D6/4 C6/2 Bb5/6 F5/4 | E5/2 F#5/2 G5/2 A5/2 C#6/8')

    solista = Pista(0, 30, 112, 72)
    solista.silencio(2 * COMPAS)
    solista.melodia('C5/1 r/3 C5/1 r/3 C5/1 r/1 C5/1 r/1 Eb5/2 G5/2 | G4/2 Ab4/2 A4/2 Bb4/2 B4/4 D5/4', legato=0.8)
    solista.melodia(TEMA_POLER, transp=-4)                                   # A
    solista.silencio(8 * COMPAS)                                             # B
    for frase in ('C5/3 Eb5/3 G5/2 F5/4 Eb5/4 | D5/3 Eb5/3 F5/2 G5/8', 'C5/3 Eb5/3 G5/2 Bb5/4 Ab5/4 | G5/6 F5/2 Eb5/4 D5/4'):
        solista.melodia(frase)                                               # C: pregunta de POLER
        solista.silencio(2 * COMPAS)
    solista.melodia(TEMA_POLER, transp=-4 + 12, vel=104)                    # D, una octava arriba

    ritmica = Pista(1, 31, 100, 40)
    for a in intro[:2]:
        r, _ = acorde(a)
        ritmica.acorde([r, r + 7], 2 * S, 110, 0.9)
        ritmica.silencio(14 * S)
    power_chords(ritmica, intro[2:], patron='X.X.XxXx'.replace('.', 'x'))
    power_chords(ritmica, A)
    for a in B:                                                              # B: acordes largos de guitarra
        r, _ = acorde(a)
        r = r - 12 if r - 12 >= 40 else r
        ritmica.acorde([r, r + 7], COMPAS, 84)
    power_chords(ritmica, C, patron='XxXxXxXx')
    power_chords(ritmica, D)

    tromp = Pista(2, 56, 116, 56)
    tromp.silencio(2 * COMPAS)
    tromp.melodia('C5/1 r/3 C5/1 r/3 C5/1 r/1 C5/1 r/1 Eb5/2 G5/2 | G4/2 Ab4/2 A4/2 Bb4/2 B4/4 D5/4', legato=0.8)
    tromp.silencio(8 * COMPAS)                                               # A
    tromp.silencio(4 * COMPAS)
    tromp.melodia(' | '.join(TEMA_ADRIAN.split(' | ')[4:]), transp=1)       # B, segunda mitad: la trompeta se suma
    for frase in ('Ab4/4 C5/2 Eb5/10 | F5/4 D5/2 Bb4/6 F5/4', 'Eb5/4 Ab5/2 C6/10 | B5/4 D6/2 G6/6 F6/4'):
        tromp.silencio(2 * COMPAS)                                           # C: respuesta de ADRIAN
        tromp.melodia(frase)
    tromp.melodia('G5/4 C6/2 Eb6/10 | F5/4 Bb5/2 D6/10 | G5/4 C6/2 Eb6/10 | D6/4 Bb5/2 G5/10 | '
                  'Eb5/4 Ab5/2 C6/10 | F5/4 Bb5/2 D6/10 | D6/4 B5/2 G5/6 F5/4 | Eb5/4 G5/2 C6/10', vel=92)  # D

    trompa = Pista(3, 60, 112, 84)
    trompa.silencio(4 * COMPAS + 8 * COMPAS)
    trompa.melodia(TEMA_ADRIAN, transp=1 - 12)                               # B: el tema de ADRIAN
    trompa.silencio(8 * COMPAS)
    trompa.melodia('G4/8 C5/8 | D5/8 F5/8 | Eb5/8 G5/8 | D5/8 Bb4/8 | C5/8 Eb5/8 | D5/8 F5/8 | B4/8 D5/4 F5/4 | C5/16')  # D

    coro = Pista(4, 52, 92, 36)
    acordes_largos(coro, intro, octava=4, vel=70, voces=2)
    coro.silencio(8 * COMPAS)
    acordes_largos(coro, B, octava=4, vel=88, voces=2)
    coro.silencio(8 * COMPAS)
    acordes_largos(coro, D, octava=4, vel=92, voces=2)

    cuerdas = Pista(5, 48, 90, 96)
    cuerdas.silencio(4 * COMPAS)
    acordes_largos(cuerdas, A, octava=4, vel=56, voces=1)
    ostinato(cuerdas, B, octava=4, vel=80, figura=(0, 7, 12, 7, 'T', 7, 12, 7))
    ostinato(cuerdas, C, octava=4, vel=74, figura=(0, 7, 12, 7))
    cuerdas.silencio(8 * COMPAS)

    bajo = Pista(6, 38, 124, 64)
    for a in intro:
        r, _ = acorde(a)
        for _k in range(8):
            bajo.tocar(r - 12, 2 * S, 110, 0.6)
    for a in bucle:
        r, _ = acorde(a)
        r -= 12
        for k in range(8):
            bajo.tocar(r + (12 if k in (3, 7) else 0), 2 * S, 116, 0.7)

    timbal = Pista(7, 47, 112, 64)
    redoble_timbal(timbal, nota('C3'), 2)
    def golpes_timbal(acordes):
        for a in acordes:
            r, _ = acorde(a)
            n = 48 + (r - 48) % 12
            if n > 55:
                n -= 12
            timbal.tocar(n, 4 * S, 116)
            timbal.silencio(4 * S)
            timbal.tocar(n, 2 * S, 96)
            timbal.tocar(n, 2 * S, 106)
            timbal.silencio(4 * S)
    golpes_timbal(intro[2:])
    timbal.silencio(8 * COMPAS)
    golpes_timbal(B)
    timbal.silencio(8 * COMPAS)
    golpes_timbal(D)

    # percusión (emerald_drumset_1): 36 taiko, 38 caja, 40 caja orquestal, 49/57 platos, 50 taiko agudo, 54 pandereta, 60 plato al revés
    perc = Pista(8, 0, 116, 64)
    golpe(perc, 0, 60, 120, 2 * COMPAS)
    perc.silencio(2 * COMPAS)
    ritmo(perc, 2, {36: 'X.....x.X.......', 40: '....x.......x...'}, {36: 'X.....x.X.......', 40: '....x...xoxoXxXx'}, cada=2, platos=2)
    rock = {36: 'X.....x.X.x.....', 38: '....X.......X...', 54: 'o.o.o.o.o.o.o.o.'}
    rock_rel = {36: 'X.....x.X.......', 38: '....X...xxXxXXXX', 54: 'o.o.o.o.........'}
    orq = {36: 'X.....x.X.......', 40: '....x.......x..o', 50: '..........o.....'}
    orq_rel = {36: 'X.....x.X.......', 40: '....x...xoxoXxXx', 50: '..o.o...........'}
    ritmo(perc, 8, rock, rock_rel, cada=4, platos=8)
    ritmo(perc, 8, orq, orq_rel, cada=4, platos=4)
    ritmo(perc, 8, rock, rock_rel, cada=2, platos=4, plato=57)
    ritmo(perc, 8, rock, rock_rel, cada=4, platos=2)

    # PSG: arpegios de chiptune en el duelo, para que suene a videojuego
    psg = Pista(9, 80, 54, 24)
    psg.silencio(4 * COMPAS + 16 * COMPAS)
    arpegio(psg, C, octava=5, vel=60, orden=(0, 1, 2, 3, 2, 1, 0, 2))

    escribir('mus_vs_poler_adrian', 184, [solista, ritmica, tromp, trompa, coro, cuerdas, bajo, timbal, perc, psg],
             4 * COMPAS, total * COMPAS)


if __name__ == '__main__':
    poler()
    adrian()
    final()
    vs_poler()
