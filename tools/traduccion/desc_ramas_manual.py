#!/usr/bin/env python3
"""Descripciones con ramas #if que GVX no tiene (o tiene solo una rama), traducidas a mano
con la terminología oficial. Cada lista da, en orden, los literales del bloque .description."""
import re, sys
sys.path.insert(0, 'tools/traduccion')
exec(open('tools/traduccion/desc_condicionales.py', encoding='utf-8').read().split("f, pref = sys.argv")[0])
from anchos import ancho

INMOVIL_G1 = ["Inmoviliza al usuario si no\\n", "debilita al objetivo."]
POTENTE = ["Es potente, pero inmoviliza\\n", "al usuario el turno siguiente."]
MOV = {
 'MOVE_RAZOR_WIND': ["Ataque de 2 turnos que\\n", "golpea en el segundo turno.", "Ataque de 2 turnos con\\n", "alto índice de crítico."],
 'MOVE_BLIZZARD': ["Tormenta de hielo que\\n", "puede causar helada.", "puede llegar a congelar."],
 'MOVE_HYPER_BEAM': POTENTE + INMOVIL_G1,
 'MOVE_GIGA_IMPACT': POTENTE + INMOVIL_G1,
 'MOVE_ROCK_WRECKER': POTENTE + INMOVIL_G1,
 'MOVE_BLAST_BURN': ["Es muy eficaz, pero\\n", "te inmoviliza 1 turno."] + INMOVIL_G1,
 'MOVE_HYDRO_CANNON': ["Es muy eficaz, pero\\n", "te inmoviliza 1 turno."] + INMOVIL_G1,
 'MOVE_FRENZY_PLANT': ["Es eficaz, pero deja\\n", "inmóvil al agresor 1 turno."] + INMOVIL_G1,
 'MOVE_ROAR_OF_TIME': ["Poderoso, pero deja inmóvil\\n", "al atacante 1 turno."] + INMOVIL_G1,
 'MOVE_LOW_KICK': ["Cuanto más pesa el\\n", "enemigo, más daño causa.", "Patada baja que puede\\n", "hacer retroceder."],
 'MOVE_STRING_SHOT': ["Ata al rival con seda y\\n", "baja mucho su Velocidad.", "baja su Velocidad."],
 'MOVE_TELEPORT': ["El usuario se cambia por\\n", "otro Pokémon del equipo.", "Ataque psíquico para huir\\n", "del combate al instante."],
 'MOVE_ENCORE': ["El rival repite su último\\n", "ataque durante 3 turnos.", "El rival repite su último\\n", "ataque de 3 a 7 turnos.", "El rival repite su último\\n", "ataque de 2 a 6 turnos."],
 'MOVE_UPROAR': ["Alborota durante 3 turnos\\n", "Alborota de 2 a 5 turnos\\n", "e impide dormir."],
 'MOVE_STOCKPILE': ["Acumula energía hasta\\n", "3 veces. Sube las defensas.", "3 veces."],
 'MOVE_HAIL': ["Sube la Defensa del tipo\\n", "Hielo durante 5 turnos.", "Tormenta de granizo que\\n", "dura 5 turnos."],
 'MOVE_SNOWSCAPE': ["Invoca granizo durante\\n", "cinco turnos.", "Sube la Defensa del tipo\\n", "Hielo durante 5 turnos."],
 'MOVE_TAUNT': ["El rival solo puede usar\\n", "ataques durante 3 turnos.", "ataques de 2 a 4 turnos.", "ataques durante 2 turnos."],
 'MOVE_KNOCK_OFF': ["Más daño si el rival lleva\\n", "un objeto, y se lo quita.", "Hace caer el objeto del\\n", "rival para que no lo use."],
 'MOVE_MUD_SPORT': ["Debilita los ataques de\\n", "tipo Eléctrico 5 turnos.", "Se cubre de barro y debilita\\n", "los ataques eléctricos."],
 'MOVE_WATER_SPORT': ["Debilita los ataques de\\n", "tipo Fuego 5 turnos.", "Se empapa y debilita los\\n", "ataques de tipo Fuego."],
 'MOVE_SHEER_COLD': ["Debilita al objetivo. Falla\\n", "más si no es de tipo Hielo.", "Ataque gélido que debilita\\n", "al objetivo si acierta."],
 'MOVE_HOWL': ["Aúlla para animarse y sube\\n", "el Ataque de los aliados.", "Aúlla para animarse y\\n", "sube su Ataque."],
 'MOVE_HEALING_WISH': ["Se debilita y cura PS y\\n", "estado del siguiente Pokémon."],
 'MOVE_LUNAR_DANCE': ["Se debilita y cura PS, PP y\\n", "estado del siguiente Pokémon."],
 'MOVE_U_TURN': ["Ataca y vuelve para cambiarse\\n", "por otro Pokémon del equipo."],
 'MOVE_VOLT_SWITCH': ["Ataca y vuelve para cambiarse\\n", "por otro Pokémon del equipo."],
 'MOVE_FELL_STINGER': ["Si debilita al rival, su\\n", "Ataque sube muchísimo.", "Ataque sube mucho."],
 'MOVE_KINGS_SHIELD': ["Se protege y baja el\\n", "Se protege y baja mucho el\\n", "Ataque de quien le toque."],
 'MOVE_ZIPPY_ZAP': ["Descarga que siempre va\\n", "primero y sube la evasión.", "Descarga que siempre va\\n", "primero y da un golpe crítico."],
}
HAB = {
 'ABILITY_OBLIVIOUS': ["Bloquea Atracción y Mofa.", "Evita la atracción."],
 'ABILITY_LIGHTNING_ROD': ["Atrae Eléctrico; sube At. Esp.", "Atrae ataques eléctricos."],
 'ABILITY_STORM_DRAIN': ["Atrae Agua; sube At. Esp.", "Atrae ataques de tipo Agua."],
 'ABILITY_MAGMA_ARMOR': ["Evita la helada.", "Evita el congelamiento."],
 'ABILITY_SNOW_CLOAK': ["Sube evasión con granizo.", "Sube evasión con nieve.", "Evasión con granizo o nieve."],
 'ABILITY_SLUSH_RUSH': ["Sube Velocidad con granizo.", "Sube Velocidad con nieve.", "Velocidad con granizo/nieve."],
 'ABILITY_OVERCOAT': ["Bloquea clima y polvo.", "Evita el daño del clima."],
 'ABILITY_INTREPID_SWORD': ["Sube Ataque al salir 1 vez.", "Sube Ataque al entrar."],
 'ABILITY_DAUNTLESS_SHIELD': ["Sube Defensa al salir 1 vez.", "Sube Defensa al entrar."],
}
def pts(stat): return ["Aumenta los puntos\\n", "de esfuerzo de\\n", stat + "."]
OBJ = {
 'ITEM_DIVE_BALL': ["Funciona mejor\\n", "con Pokémon\\n", "acuáticos.", "del fondo del mar."],
 'ITEM_DREAM_BALL': ["Funciona mejor\\n", "con Pokémon\\n", "dormidos.", "Ball especial que\\n", "aparece en el\\n", "Bosque Ensueño."],
 'ITEM_MAX_REVIVE': ["Revive a un Pokémon\\n", "debilitado con todos\\n", "sus PS."],
 'ITEM_MAX_HONEY': ["Revive a un Pokémon\\n", "debilitado con todos\\n", "sus PS."],
 'ITEM_ICE_HEAL': ["Cura la helada\\n", "de un Pokémon.", "Descongela a un\\n", "Pokémon."],
 'ITEM_FULL_HEAL': ["Cura todos los\\n", "problemas de estado\\n", "de un Pokémon."],
 'ITEM_HEALTH_FEATHER': ["Aumenta los puntos de\\n", "esfuerzo de PS."],
 'ITEM_HEALTH_MOCHI': ["Aumenta los puntos de\\n", "esfuerzo de PS."],
 'ITEM_MUSCLE_FEATHER': pts("Ataque"), 'ITEM_MUSCLE_MOCHI': pts("Ataque"),
 'ITEM_RESIST_FEATHER': pts("Defensa"), 'ITEM_RESIST_MOCHI': pts("Defensa"),
 'ITEM_GENIUS_FEATHER': pts("Ataque Especial"), 'ITEM_GENIUS_MOCHI': pts("Ataque Especial"),
 'ITEM_CLEVER_FEATHER': pts("Defensa Especial"), 'ITEM_CLEVER_MOCHI': pts("Defensa Especial"),
 'ITEM_SWIFT_FEATHER': pts("Velocidad"), 'ITEM_SWIFT_MOCHI': pts("Velocidad"),
 'ITEM_LIGHT_BALL': ["Si lo lleva Pikachu,\\n", "sube su Ataque y\\n", "su Ataque Especial.", "sube su Ataque\\n", "Especial."],
 'ITEM_LEEK': ["Aumenta el índice de\\n", "crítico de Farfetch'd\\n", "o Sirfetch'd.", "Objeto que aumenta\\n", "el índice de crítico\\n", "de Farfetch'd."],
 'ITEM_FOCUS_BAND': ["A veces resiste golpes\\n", "que debilitarían\\n", "al Pokémon."],
 'ITEM_ASPEAR_BERRY': ["Si se lleva, cura\\n", "la helada del Pokémon\\n", "descongela al Pokémon\\n", "en combate."],
 'ITEM_TM_HAIL': ["Sube la Defensa del\\n", "tipo Hielo durante\\n", "5 turnos.", "Daña a todos menos\\n", "al tipo Hielo\\n", "durante 5 turnos."],
 'ITEM_TM_TAUNT': ["El rival solo podrá\\n", "usar ataques\\n", "durante 3 turnos.", "de 2 a 4 turnos.", "durante 2 turnos."],
 'ITEM_TM_BLIZZARD': ["Ataque de nieve y\\n", "viento que puede\\n", "causar helada.", "Un ataque brutal de nieve y\\n", "viento que puede\\n", "congelar al oponente."],
 'ITEM_TM_HYPER_BEAM': ["Poderoso, pero necesita\\n", "recargar el siguiente\\n", "turno.", "Debe recargar si no\\n", "debilita al\\n", "objetivo."],
 'ITEM_HM_WATERFALL': ["Ataca con fuerza para\\n", "subir cascadas. Puede\\n", "hacer retroceder.", "Ataca al rival con\\n", "fuerza suficiente\\n", "para subir cascadas."],
 'ITEM_LETTER': ["Una carta para Máximo\\n", "del presidente de\\n", "Devon S.A."],
}
for k in ('POKE_DOLL', 'FLUFFY_TAIL', 'POKE_TOY'):
    OBJ['ITEM_' + k] = ["Sirve para huir de\\n", "cualquier combate con\\n", "un Pokémon salvaje."]
for k in ('ROOT_FOSSIL', 'CLAW_FOSSIL'):
    OBJ['ITEM_' + k] = ["Fósil de un antiguo\\n", "Pokémon que vivía en\\n", "el fondo del mar."]
for k in ('FOSSILIZED_FISH', 'FOSSILIZED_DINO'):
    OBJ['ITEM_' + k] = ["Fósil de un antiguo\\n", "Pokémon que vivía\\n", "en el mar."]
for k in ('BEAD_MAIL', 'DREAM_MAIL'):
    OBJ['ITEM_' + k] = ["Carta con un\\n", "dibujo del Pokémon\\n", "que la lleva."]
for k in ('RED', 'YELLOW', 'PINK', 'PURPLE'):
    OBJ['ITEM_%s_NECTAR' % k] = ["Néctar de flor que\\n", "cambia la forma de\\n", "ciertos Pokémon."]
for k in ('PURE_INCENSE', 'CLEANSE_TAG'):
    OBJ['ITEM_' + k] = ["Objeto que ayuda a\\n", "repeler a los Pokémon\\n", "salvajes."]
for t in ('BUG DARK DRAGON ELECTRIC FAIRY FIGHTING FIRE FLYING GHOST GRASS GROUND ICE NORMAL '
          'POISON PSYCHIC ROCK STEEL WATER STELLAR').split():
    OBJ['ITEM_%s_TERA_SHARD' % t] = ["Fragmentos que pueden\\n", "aparecer al vencer a\\n", "un Pokémon Tera."]

MOV.update({
 'MOVE_COTTON_SPORE': ["Pega esporas a rivales\\n", "Pega esporas al rival\\n", "y baja mucho su Velocidad."],
 'MOVE_SHADOW_FORCE': ["Desaparece y ataca al turno\\n", "siguiente. Ignora protección."],
 'MOVE_PHANTOM_FORCE': ["Desaparece y ataca al turno\\n", "siguiente. Ignora protección."],
 'MOVE_STORM_THROW': ["Golpe feroz que siempre\\n", "asesta un golpe crítico."],
 'MOVE_FROST_BREATH': ["Aliento gélido que siempre\\n", "asesta un golpe crítico."],
 'MOVE_INCINERATE': ["Quema ciertos objetos\\n", "Quema las bayas\\n", "y los inutiliza."],
 'MOVE_DIRE_CLAW': ["Alto índice de crítico. Puede\\n", "paralizar, envenenar o dormir."],
 'MOVE_MAX_HAILSTORM': ["Ataque Dinamax de Hielo.\\n", "Desata una nevada.", "Desata granizo."],
})
OBJ.update({
 'ITEM_TM_ICE_BEAM': ["Lanza un rayo helado que\\n", "puede\\n", "causar helada.", "congelar al oponente."],
 'ITEM_HM_SURF': ["Crea una enorme ola\\n", "y la lanza contra\\n", "todos los demás.", "el rival."],
 'ITEM_SILPH_SCOPE': ["Visor de Silph S.A.\\n", "que hace visibles a\\n", "Pokémon invisibles."],
})
for k in 'FIRE WATER THUNDER LEAF ICE SUN MOON SHINY DUSK DAWN'.split():
    OBJ['ITEM_%s_STONE' % k] = ["Hace evolucionar a\\n", "ciertas especies\\n", "de Pokémon."]
HAB.update({
 'ABILITY_GLUTTONY': ["Come bayas con mitad de PS."],
 'ABILITY_SCRAPPY': ["Normal y Lucha dan a Fantasma."],
 'ABILITY_ICE_BODY': ["Recupera PS con granizo.", "Recupera PS con nieve.", "Recupera PS con granizo/nieve."],
 'ABILITY_PRANKSTER': ["Prioridad a mov. de estado."],
 'ABILITY_TURBOBLAZE': ["Ataques ignoran habilidades."],
 'ABILITY_TERAVOLT': ["Ataques ignoran habilidades."],
 'ABILITY_GALE_WINGS': ["Prioridad a ataques Volador."],
 'ABILITY_LONG_REACH': ["Sus ataques no hacen contacto."],
 'ABILITY_ICE_FACE': ["El granizo renueva su cara.", "La nieve renueva su cara.", "Granizo o nieve renuevan cara."],
 'ABILITY_QUICK_DRAW': ["A veces ataca primero."],
 'ABILITY_PIERCING_DRILL': ["Contacto atraviesa protección."],
 'ABILITY_DRAGONIZE': ["Normales pasan a Dragón."],
 'ABILITY_314': ["Sin habilidad especial."],
 'ABILITY_317': ["Sin habilidad especial."],
 'ABILITY_MEGA_SOL': ["Actúa como bajo sol intenso."],
 'ABILITY_FIRE_MANE': ["Potencia ataques de Fuego."],
})

for f, pref, tabla, lim in (('src/data/moves_info.h', 'MOVE_', MOV, 154), ('src/data/items.h', 'ITEM_', OBJ, 108),
                            ('src/data/abilities.h', 'ABILITY_', HAB, None)):
    s = open(f, encoding='utf-8').read()
    o = bloques(s, pref)
    for k, (a, b, t) in sorted(((k, o[k]) for k in tabla), key=lambda x: -x[1][0]):
        lits = list(re.finditer(r'"((?:[^"\\]|\\.)*)"', t))
        nuevos = tabla[k]
        assert len(lits) == len(nuevos), (k, len(lits), len(nuevos))
        for x in nuevos:
            w = ancho(x.replace('\\n', ''), 'Narrower')
            if lim and w > lim: print('ANCHO', k, x, w)
        for m, n in sorted(zip(lits, nuevos), key=lambda z: -z[0].start()):
            t = t[:m.start()] + '"' + n + '"' + t[m.end():]
        s = s[:a] + t + s[b:]
    open(f, 'w', encoding='utf-8').write(s)
    print(f, len(tabla))
