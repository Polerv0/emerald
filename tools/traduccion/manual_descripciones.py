#!/usr/bin/env python3
"""Descripciones condensadas a mano (a partir del texto oficial en español, que no
cabe en el cuadro) para movimientos, objetos y habilidades nuevos.
Uso: manual_descripciones.py"""
import re

MOV = {
 'PLUCK': ('Picotea al rival. Si lleva', 'una Baya, obtiene su efecto.'),
 'CLOSE_COMBAT': ('Lucha sin defenderse. Baja', 'su Defensa y su Def. Esp.'),
 'WRING_OUT': ('Cuantos más PS tenga el', 'rival, más fuerte el ataque.'),
 'SUCKER_PUNCH': ('Ataca primero. Falla si el', 'rival no prepara un ataque.'),
 'DRAIN_PUNCH': ('Un golpe que recupera la', 'mitad de los PS quitados.'),
 'AVALANCHE': ('Doble de daño si el rival', 'le golpeó en ese turno.'),
 'LAVA_PLUME': ('Un infierno de llamas daña', 'a los demás. Puede quemar.'),
 'BUG_BITE': ('Pica al rival. Si lleva una', 'Baya, se la come y la usa.'),
 'CRUSH_GRIP': ('Cuantos más PS le queden al', 'rival, más fuerte el ataque.'),
 'PSYSHOCK': ('Crea una onda psíquica que', 'causa daño físico.'),
 'HEAVY_SLAM': ('Más daño cuanto más pese', 'el usuario que el rival.'),
 'CHIP_AWAY': ('Ataca ignorando los cambios', 'de características del rival.'),
 'CIRCLE_THROW': ('Lanza al rival y hace salir', 'a otro. Acaba combates salv.'),
 'HORN_LEECH': ('Un cornazo que recupera la', 'mitad de los PS quitados.'),
 'SACRED_SWORD': ('Ataca con una espada sin', 'importar las caract. rivales.'),
 'HEAT_CRASH': ('Más daño cuanto más pese', 'el usuario que el rival.'),
 'PSYSTRIKE': ('Crea una onda psíquica que', 'causa daño físico.'),
 'SEARING_SHOT': ('Un infierno de llamas daña', 'a los demás. Puede quemar.'),
 'DRAINING_KISS': ('Un beso que recupera más de', 'la mitad de los PS quitados.'),
 'HYPERSPACE_HOLE': ('Ataca desde un agujero.', 'Ignora Protección.'),
 'HOLD_BACK': ('Se contiene y deja al rival', 'con al menos 1 PS.'),
 'OBLIVION_WING': ('Absorbe energía y recupera', 'más de la mitad del daño.'),
 'DRAGON_ASCENT': ('Se precipita desde el cielo.', 'Baja su Defensa y Def. Esp.'),
 'HYPERSPACE_FURY': ('Ignora Protección, pero baja', 'la Defensa del usuario.'),
 'THUNDERCLAP': ('Ataca primero. Falla si el', 'rival no prepara un ataque.'),
 'MIGHTY_CLEAVE': ('Rebana con luz. Acierta', 'aunque el rival se proteja.'),
 'HARD_PRESS': ('Cuantos más PS le queden al', 'rival, más fuerte el ataque.'),
 'MAX_GUARD': ('Frena todo ataque. Puede', 'fallar si se usa seguido.'),
}
HAB = {
 'EELEVATE': 'Levitación y Ultraimpulso.',
 'SPICY_SPRAY': 'Quema al rival que le dañe.',
 'AURA_GUARD': 'Mitad de daño por contacto.',
}

def aplicar(fich, pref, tabla):
    s = open(fich, encoding='utf-8').read(); n = 0
    for k, v in tabla.items():
        m = re.search(r'\[' + pref + k + r'\]\s*=\s*\{.*?\n    \},', s, re.S)
        if not m: print('falta', pref + k); continue
        blk = m.group(0)
        if isinstance(v, tuple):
            nuevo = '.description = COMPOUND_STRING(\n            "' + v[0] + '\\n"\n            "' + v[1] + '")'
        else:
            nuevo = '.description = COMPOUND_STRING("' + v + '")'
        blk2 = re.sub(r'\.description = COMPOUND_STRING\(\s*(?:"(?:[^"\\]|\\.)*"\s*)+\)', lambda _: nuevo, blk, count=1)
        if blk2 != blk: n += 1
        s = s.replace(blk, blk2)
    open(fich, 'w', encoding='utf-8').write(s); print(fich, n)

aplicar('src/data/moves_info.h', 'MOVE_', MOV)
aplicar('src/data/abilities.h', 'ABILITY_', HAB)
