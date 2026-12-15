# Datos de los mapas de Kanto (postgame). Los procesa tools/kanto/convert.py.
#
# Acciones para los objetos de RojoFuego (por índice en su map.json; los que no aparecen se eliminan):
#   ('npc', texto)                 personaje que dice un texto
#   ('nurse',)                     enfermera de Centro Pokémon
#   ('mart', [objetos])            dependiente de tienda
#   ('trainer', ID, intro, derrota, después)
#   ('item', ITEM_X)               Poké Ball con objeto (flag propio asignado automáticamente)
#   ('cut', FLAG_TEMP_X)           árbol de Corte
#   ('script', etiqueta[, LOCALID]) script escrito a mano en extra_scripts
# En los textos, '|' separa páginas; el ajuste de líneas es automático.

# Mapas de Kanto hechos a mano (no los genera el conversor)
EXISTING = {
    'MAP_PALLET_TOWN': 'MAP_KANTO_PALLET_TOWN',
    'MAP_ROUTE1': 'MAP_KANTO_ROUTE1',
    'MAP_PALLET_TOWN_PROFESSOR_OAKS_LAB': 'MAP_KANTO_OAKS_LAB',
}

def closed_coords(xys, direction):
    return [{'x': x, 'y': y, 'script': f'KantoCommon_EventScript_RoadClosedStep{direction}'} for x, y in xys]

# ON_RESUME con CableClub_OnResume es obligatorio en los Centros: inicializa el nombre del Union Room.
# Sin él, la enfermera copia un búfer sin terminar en gStringVar1, que desborda y borra gFonts
# (los textos siguientes salen en blanco).
PC_MAP_SCRIPTS = lambda heal: (f'\tmap_script MAP_SCRIPT_ON_TRANSITION, {heal}_OnTransition\n'
                               '\tmap_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume\n')

MAPS = {
# ------------------------------------------------------------------ CIUDAD VERDE
'KantoViridianCity': dict(
    src='ViridianCity_Frlg',
    objects_gfx={3: {'gfx': 'OBJ_EVENT_GFX_OLD_MAN_1'}},
    objects={
        0: ('npc', 'Antes enseñaba movimientos a los POKéMON.|Ahora solo me siento junto al estanque a ver pasar a los entrenadores.'),
        1: ('cut', 'FLAG_TEMP_11'),
        2: ('npc', '¡El líder del GIMNASIO de CIUDAD VERDE ha vuelto!|Dicen que antes era el jefe de una banda de malhechores…'),
        3: ('npc', '¡Ya me he tomado mi café y estoy como nuevo!|¿Quieres que te enseñe a capturar POKéMON? … Bah, seguro que tú sabes más que yo.'),
        4: ('npc', 'Mi abuelo dice que los POKéMON de la RUTA 2 se han vuelto muy fuertes.|Con un CAMPEÓN de HOENN cerca, me siento más segura.'),
        5: ('npc', 'Si vas al BOSQUE VERDE, ten cuidado con los CAZABICHOS.|¡No hay quien les gane en paciencia!'),
        6: ('npc', 'Las POKé BALLS de la tienda de aquí son de las mejores de KANTO.'),
        7: ('cut', 'FLAG_TEMP_12'),
        8: ('item', 'ITEM_ULTRA_BALL'),
    },
    signs={
        0: 'TRUCOS DEL ENTRENADOR|Captura POKéMON y amplía tu colección. Cuantos más tengas, más fácil será ganar.',
        1: 'GIMNASIO POKéMON de CIUDAD VERDE|LÍDER: GIOVANNI|El maestro de los POKéMON de tipo tierra.',
        2: 'TRUCOS DEL ENTRENADOR|Los estados alterados no desaparecen solos después del combate.',
        3: 'CIUDAD VERDE|El paraíso eterno de verdor.',
    },
),
'KantoViridianCity_PokemonCenter_1F': dict(
    src='ViridianCity_PokemonCenter_1F_Frlg',
    map_scripts=PC_MAP_SCRIPTS('KantoViridianCity_PokemonCenter_1F'),
    objects={
        0: ('nurse',),
        1: ('npc', 'Puedes usar el PC del CENTRO POKéMON para guardar tus POKéMON.|Hasta tu PC de HOENN funciona desde aquí, ¡qué tiempos!'),
        2: ('npc', 'Los CENTROS POKéMON de KANTO son iguales que los de HOENN.|Bueno, el suelo es un poco distinto.'),
        3: ('npc', 'He venido desde PUEBLO PALETA andando.|¡Los POKéMON de la RUTA 1 me han dado un buen susto!'),
    },
    extra_scripts='''KantoViridianCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_VIRIDIAN_CITY
	end
''',
),
'KantoViridianCity_Mart': dict(
    src='ViridianCity_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_POKE_BALL', 'ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_HEAL', 'ITEM_REVIVE', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', 'Aquí venden REPELENTES MÁXIMOS.|¡Vienen de maravilla para cruzar el BOSQUE VERDE sin interrupciones!'),
        2: ('npc', 'Estoy comprando muchas ULTRA BALLS.|Dicen que en KANTO hay POKéMON de todas las regiones.'),
    },
),
'KantoViridianCity_House': dict(
    src='ViridianCity_House_Frlg',
    objects={
        0: ('npc', 'Mi hija le puso a nuestro SPEAROW el mote de SPEARY.|Los motes hacen que los POKéMON se sientan parte de la familia.'),
        1: ('npc', '¡SPEARY es mi mejor amigo! ¿A que es muy mono?'),
        2: ('npc', 'SPEARY: ¡Spiaaa!'),
    },
    signs={0: 'SPEAROW|Mote: SPEARY'},
),
'KantoViridianCity_School': dict(
    src='ViridianCity_School_Frlg',
    objects={
        0: ('npc', 'Bienvenido a la ESCUELA de entrenadores.|Hoy repasamos los tipos. ¿Sabías que el tipo hada vence al dragón?'),
        1: ('npc', 'Estoy estudiando las MEGAEVOLUCIONES.|¡Me encantaría ver una de cerca algún día!'),
    },
    signs={
        0: 'Es un cuaderno.|El tipo acero resiste a muchos tipos. ¡Muy útil en defensa!',
        1: 'En la pizarra pone: TIPOS QUE NO AFECTAN.|Normal y lucha no dañan al tipo fantasma.',
        2: 'En la pizarra pone: TIPOS QUE NO AFECTAN.|Normal y lucha no dañan al tipo fantasma.',
        3: 'Es una revista POKéMON.|Habla de un entrenador de HOENN que ha llegado a KANTO…',
        4: 'Es una revista POKéMON.|Habla de un entrenador de HOENN que ha llegado a KANTO…',
    },
),
# ------------------------------------------------------------------ RUTA 2
'KantoRoute2': dict(
    src='Route2_Frlg',
    objects={
        0: ('cut', 'FLAG_TEMP_14'), 1: ('cut', 'FLAG_TEMP_13'), 2: ('cut', 'FLAG_TEMP_15'), 3: ('cut', 'FLAG_TEMP_16'),
        4: ('item', 'ITEM_PP_UP'),
        5: ('item', 'ITEM_MAX_REVIVE'),
    },
    signs={
        0: 'CUEVA DIGLETT|La entrada está bloqueada por un derrumbe.',
        1: 'RUTA 2|CIUDAD VERDE - CIUDAD PLATEADA',
    },
),
'KantoRoute2_House': dict(
    src='Route2_House_Frlg',
    objects={
        0: ('npc', 'Investigo los movimientos que los POKéMON aprenden al evolucionar.|¡Hay algunos que solo se aprenden antes!'),
        1: ('npc', 'Me encanta intercambiar POKéMON con gente de otras regiones.|¿Tú también eres de fuera?'),
    },
),
'KantoRoute2_EastBuilding': dict(
    src='Route2_EastBuilding_Frlg',
    objects={
        0: ('npc', 'Soy ayudante del PROF. OAK.|El profesor quiere saber cuántos POKéMON distintos hay ya en KANTO.'),
        1: ('npc', '¡Este edificio es el atajo perfecto para no cortar árboles!'),
    },
),
'KantoRoute2_ForestSouthEntrance': dict(
    src='Route2_ViridianForest_SouthEntrance_Frlg',
    objects={
        0: ('npc', 'El BOSQUE VERDE es un laberinto natural.|Muchos entrenadores se pierden la primera vez.'),
        1: ('npc', 'Dicen que en el bosque vive un PIKACHU muy especial…'),
    },
),
'KantoRoute2_ForestNorthEntrance': dict(
    src='Route2_ViridianForest_NorthEntrance_Frlg',
    objects={
        0: ('npc', '¡Por fin he salido del bosque!|CIUDAD PLATEADA está justo al norte.'),
        1: ('npc', 'Los CAZABICHOS del bosque se han vuelto muy fuertes.|Entrenan día y noche para enfrentarse a gente de fuera.'),
        2: ('npc', 'BROCK, el líder de CIUDAD PLATEADA, usa POKéMON de tipo roca.|El agua y la planta van muy bien contra él.'),
    },
),
'KantoViridianForest': dict(
    src='ViridianForest_Frlg',
    objects={
        0: ('npc', 'Estoy buscando un PIKACHU, pero son muy difíciles de encontrar.'),
        1: ('npc', 'Si te cansas de los combates, usa un REPELENTE.|Bueno, aquí los CAZABICHOS no te dejarán escapar…'),
        2: ('trainer', 'TRAINER_KANTO_RICK', '¡Eh! ¡Tú! ¡Has entrado en mi territorio de caza!', '¡No puede ser! ¡Mis bichos!', 'Tendré que buscar bichos más fuertes.'),
        3: ('trainer', 'TRAINER_KANTO_DOUG', '¡Los POKéMON bicho son los mejores! ¡Te lo voy a demostrar!', 'Vale, vale… Eres muy fuerte.', 'Mis bichos evolucionan muy rápido. ¡La próxima vez será distinto!'),
        4: ('trainer', 'TRAINER_KANTO_SAMMY', '¡Te estaba esperando, CAMPEÓN de HOENN!', '¡Uf! Ya veo por qué eres CAMPEÓN.', 'Voy a contarles a todos que me ganó un CAMPEÓN.'),
        5: ('item', 'ITEM_ULTRA_BALL'),
        6: ('item', 'ITEM_FULL_HEAL'),
        7: ('item', 'ITEM_MAX_POTION'),
        8: ('trainer', 'TRAINER_KANTO_ANTHONY', '¡Mi SCIZOR acaba de evolucionar! ¡Vamos a probarlo!', 'Mi SCIZOR necesita más entrenamiento…', 'Cambiar de forma no basta. Hay que entrenar.'),
        9: ('trainer', 'TRAINER_KANTO_CHARLIE', '¡Shhh! Estoy cazando… ¡Bah, mejor combatimos!', '¡Me has espantado todos los bichos!', 'Ahora tendré que empezar a cazar de nuevo.'),
        10: ('item', 'ITEM_RARE_CANDY'),
    },
    signs={
        0: 'TRUCOS DEL ENTRENADOR|Los POKéMON bicho evolucionan muy deprisa.',
        1: 'TRUCOS DEL ENTRENADOR|Para no huir de un combate, ¡no huyas! … Así de fácil.',
        2: 'TRUCOS DEL ENTRENADOR|Los movimientos de tipo fuego y volador son muy eficaces contra los bichos.',
        3: 'SALIDA DEL BOSQUE|CIUDAD PLATEADA al norte.',
        4: 'TRUCOS DEL ENTRENADOR|Debilita a un POKéMON salvaje antes de lanzarle una POKé BALL.',
        5: 'BOSQUE VERDE|Cuidado: entrenadores de bichos muy aficionados.',
    },
),
# ------------------------------------------------------------------ CIUDAD PLATEADA
'KantoPewterCity': dict(
    src='PewterCity_Frlg',
    objects={
        0: ('npc', 'BROCK es el líder del GIMNASIO.|Su defensa es dura como una roca, ¡como él!'),
        1: ('npc', 'El MUSEO está cerrado por reformas.|Están preparando una exposición sobre POKéMON fósiles de todas las regiones.'),
        2: ('npc', 'Hay un señor en la ciudad que dice que BROCK entrena con MEGAPIEDRAS.|¡Qué miedo!'),
        3: ('npc', '¡Ja, ja! ¡Los POKéMON de tipo roca no pueden con mis bichos!|… Eh, bueno, los de tipo bicho tampoco con ellos.'),
        5: ('cut', 'FLAG_TEMP_12'),
    },
    signs={
        0: 'MUSEO DE CIENCIAS DE PLATEADA|Cerrado temporalmente por reformas.',
        1: 'AVISO DE LA POLICÍA|Se han visto POKéMON muy fuertes en la RUTA 3. ¡Viaja con precaución!',
        2: 'GIMNASIO POKéMON de CIUDAD PLATEADA|LÍDER: BROCK|El entrenador de corazón de piedra.',
        3: 'TRUCOS DEL ENTRENADOR|Cualquier POKéMON que participe en un combate gana experiencia.',
        4: 'CIUDAD PLATEADA|Una ciudad gris como la piedra.',
    },
),
'KantoPewterCity_PokemonCenter_1F': dict(
    src='PewterCity_PokemonCenter_1F_Frlg',
    map_scripts=PC_MAP_SCRIPTS('KantoPewterCity_PokemonCenter_1F'),
    objects={
        0: ('npc', 'JIGGLYPUFF: ¡Jiggly… puuuf!'),
        1: ('npc', '¿Sabías que el PC conecta con el de LANETTE, en HOENN?|La tecnología no tiene fronteras.'),
        2: ('nurse',),
        3: ('npc', 'He perdido contra BROCK tres veces.|Su MEGA-AERODACTYL es rapidísimo.'),
        4: ('npc', 'Este CENTRO POKéMON siempre está lleno de entrenadores que vienen a por BROCK.'),
        5: ('npc', '¡Estoy intercambiando POKéMON con mi primo de HOENN!'),
        6: ('npc', '¡Mi primo me ha mandado un POKéMON de HOENN! ¡Qué guay!'),
    },
    extra_scripts='''KantoPewterCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_PEWTER_CITY
	end
''',
),
'KantoPewterCity_Mart': dict(
    src='PewterCity_Mart_Frlg',
    objects={
        0: ('npc', 'Con POKéMON de tipo roca, el ataque ROCA AFILADA es buenísimo.|Pero no lo venden aquí…'),
        1: ('npc', '¿Vas al GIMNASIO? ¡Lleva muchas HIPERPOCIONES!'),
        2: ('mart', ['ITEM_POKE_BALL', 'ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_HEAL', 'ITEM_REVIVE', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
    },
),
'KantoPewterCity_House1': dict(
    src='PewterCity_House1_Frlg',
    objects={
        0: ('npc', 'Los POKéMON aprenden más deprisa si los cuidas bien.|¡Mi hijo y su NIDORAN son inseparables!'),
        1: ('npc', '¡NIDORAN, a por él! … Era broma, es mi amigo.'),
        2: ('npc', 'NIDORAN: ¡Nido, nido!'),
    },
),
'KantoPewterCity_House2': dict(
    src='PewterCity_House2_Frlg',
    objects={
        0: ('npc', 'Cuando era joven, entrenaba en la RUTA 3.|Ahora dicen que allí hay POKéMON de otras regiones.'),
        1: ('npc', '¡De mayor quiero ser como BROCK!'),
    },
),
'KantoPewterCity_Gym': dict(
    src='PewterCity_Gym_Frlg',
    objects={
        0: ('script', 'KantoPewterCity_Gym_EventScript_Brock'),
        1: ('trainer', 'TRAINER_KANTO_LIAM', '¡Alto! Aún no estás a la altura de BROCK.|… ¿Cómo que eres CAMPEÓN de HOENN?', '¡Vaya! Eres de verdad muy fuerte.', 'BROCK te espera. Sus POKéMON son duros como diamantes.'),
        2: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo roca.|Los movimientos de agua, planta, lucha, tierra y acero son tus mejores aliados.|¡Y cuidado con el MEGA-AERODACTYL de BROCK!'),
    },
    signs={
        0: 'GIMNASIO POKéMON de CIUDAD PLATEADA|LÍDER: BROCK',
        1: 'GIMNASIO POKéMON de CIUDAD PLATEADA|LÍDER: BROCK',
    },
    extra_scripts='''KantoPewterCity_Gym_EventScript_Brock::
	trainerbattle_single TRAINER_KANTO_BROCK, KantoPewterCity_Gym_Text_BrockIntro, KantoPewterCity_Gym_Text_BrockDefeat, KantoPewterCity_Gym_EventScript_BrockDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_AERODACTYLITE, KantoPewterCity_Gym_EventScript_GiveAerodactylite
	msgbox KantoPewterCity_Gym_Text_BrockPostBattle, MSGBOX_DEFAULT
	release
	end

KantoPewterCity_Gym_EventScript_BrockDefeated::
	message KantoPewterCity_Gym_Text_ReceivedBoulderBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE01_GET
	msgbox KantoPewterCity_Gym_Text_BoulderBadgeInfo, MSGBOX_DEFAULT
	goto KantoPewterCity_Gym_EventScript_GiveAerodactylite
	end

KantoPewterCity_Gym_EventScript_GiveAerodactylite::
	giveitem ITEM_AERODACTYLITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_AERODACTYLITE
	msgbox KantoPewterCity_Gym_Text_ExplainAerodactylite, MSGBOX_DEFAULT
	release
	end
''',
    texts={
        'KantoPewterCity_Gym_Text_BrockIntro': 'BROCK: Así que tú eres el CAMPEÓN de HOENN del que habla todo KANTO.|Soy BROCK, líder del GIMNASIO de CIUDAD PLATEADA.|Mi voluntad es dura como la roca, y mis POKéMON también.|¡Veamos si tu título es tan sólido como dicen!',
        'KantoPewterCity_Gym_Text_BrockDefeat': 'He subestimado a un CAMPEÓN…|Está bien. Te has ganado la MEDALLA ROCA.',
        'KantoPewterCity_Gym_Text_ReceivedBoulderBadge': '¡{PLAYER} ha recibido la MEDALLA ROCA de manos de BROCK!',
        'KantoPewterCity_Gym_Text_BoulderBadgeInfo': 'BROCK: Esa MEDALLA demuestra que has superado el primer GIMNASIO de KANTO.|Y toma esto también. Me lo regaló un investigador del MUSEO.',
        'KantoPewterCity_Gym_Text_ExplainAerodactylite': 'BROCK: Es una AERODACTILITA, la MEGAPIEDRA de AERODACTYL.|Cuando el MUSEO vuelva a abrir, quizá puedas revivir un AERODACTYL a partir de un fósil.|Sigue hacia el este. Te esperan siete GIMNASIOS más.',
        'KantoPewterCity_Gym_Text_BrockPostBattle': 'BROCK: Hay entrenadores fuertes en todas las regiones.|Me alegra ver que HOENN cuida tan bien a los suyos.',
    },
),
}

# ------------------------------------------------------------------ entrenadores (IDs desde 866)
def party(const, name, cls, pic, mons, gender='Male', music='Male', items=None, ai='Smart Trainer', extra='', double=False):
    t = f'=== {const} ===\nName: {name}\nClass: {cls}\nPic: {pic}\nGender: {gender}\nMusic: {music}\n'
    if items: t += 'Items: ' + ' / '.join(items) + '\n'
    t += f'Double Battle: {"Yes" if double else "No"}\nAI: {ai}\n' + (extra + '\n' if extra else '') + '\n'
    for m in mons:
        t += m.strip('\n') + '\n\n'
    return (const, t)

def mon(sp, lv, ab, nat, item, moves, extra=''):
    s = sp + (f' @ {item}' if item else '') + f'\nLevel: {lv}\nAbility: {ab}\nNature: {nat}\n' + extra
    return s + ''.join(f'- {m}\n' for m in moves)

TRAINERS = [
    party('TRAINER_KANTO_RICK', 'RICK', 'Bug Catcher', 'Bug Catcher', [
        mon('Beedrill', 50, 'Swarm', 'Jolly', None, ['Poison Jab', 'U-turn', 'Drill Run', 'Agility']),
        mon('Butterfree', 50, 'Compound Eyes', 'Timid', None, ['Sleep Powder', 'Bug Buzz', 'Air Slash', 'Quiver Dance']),
    ]),
    party('TRAINER_KANTO_DOUG', 'DOUG', 'Bug Catcher', 'Bug Catcher', [
        mon('Parasect', 51, 'Dry Skin', 'Adamant', None, ['Spore', 'X-Scissor', 'Seed Bomb', 'Leech Life']),
        mon('Venomoth', 51, 'Tinted Lens', 'Timid', None, ['Bug Buzz', 'Sludge Bomb', 'Quiver Dance', 'Sleep Powder']),
        mon('Ledian', 50, 'Iron Fist', 'Jolly', None, ['Mach Punch', 'Ice Punch', 'Thunder Punch', 'U-turn']),
    ]),
    party('TRAINER_KANTO_SAMMY', 'SAMMY', 'Bug Catcher', 'Bug Catcher', [
        mon('Vivillon', 52, 'Compound Eyes', 'Timid', None, ['Hurricane', 'Bug Buzz', 'Sleep Powder', 'Quiver Dance']),
        mon('Galvantula', 52, 'Compound Eyes', 'Timid', None, ['Thunder', 'Bug Buzz', 'Sticky Web', 'Volt Switch']),
    ]),
    party('TRAINER_KANTO_ANTHONY', 'ANTHONY', 'Bug Catcher', 'Bug Catcher', [
        mon('Pinsir', 52, 'Moxie', 'Jolly', None, ['X-Scissor', 'Close Combat', 'Stone Edge', 'Swords Dance']),
        mon('Scizor', 53, 'Technician', 'Adamant', None, ['Bullet Punch', 'X-Scissor', 'Aerial Ace', 'Swords Dance']),
    ]),
    party('TRAINER_KANTO_CHARLIE', 'CHARLIE', 'Bug Catcher', 'Bug Catcher', [
        mon('Ribombee', 52, 'Shield Dust', 'Timid', None, ['Moonblast', 'Bug Buzz', 'Quiver Dance', 'Stun Spore']),
        mon('Orbeetle', 52, 'Swarm', 'Calm', None, ['Psychic', 'Bug Buzz', 'Light Screen', 'Reflect']),
        mon('Heracross', 53, 'Guts', 'Jolly', None, ['Megahorn', 'Close Combat', 'Stone Edge', 'Facade']),
    ]),
    party('TRAINER_KANTO_LIAM', 'LIAM', 'Camper', 'Camper', [
        mon('Sudowoodo', 54, 'Rock Head', 'Adamant', None, ['Head Smash', 'Wood Hammer', 'Sucker Punch', 'Earthquake']),
        mon('Lycanroc', 55, 'Sand Rush', 'Jolly', None, ['Stone Edge', 'Close Combat', 'Psychic Fangs', 'Accelerock']),
        mon('Carbink', 54, 'Sturdy', 'Bold', None, ['Moonblast', 'Stealth Rock', 'Power Gem', 'Reflect']),
    ]),
    party('TRAINER_KANTO_BROCK', 'BROCK', 'Leader', 'Leader Brock Frlg', [
        mon('Golem', 58, 'Sturdy', 'Adamant', 'Custap Berry', ['Stealth Rock', 'Stone Edge', 'Earthquake', 'Explosion']),
        mon('Omastar', 58, 'Swift Swim', 'Modest', 'White Herb', ['Shell Smash', 'Hydro Pump', 'Ice Beam', 'Earth Power']),
        mon('Kabutops', 59, 'Swift Swim', 'Adamant', 'Life Orb', ['Stone Edge', 'Waterfall', 'Aqua Jet', 'Swords Dance']),
        mon('Rhyperior', 60, 'Solid Rock', 'Adamant', 'Weakness Policy', ['Rock Wrecker', 'Earthquake', 'Megahorn', 'Ice Punch']),
        mon('Aerodactyl', 62, 'Unnerve', 'Jolly', 'Aerodactylite', ['Stone Edge', 'Earthquake', 'Fire Fang', 'Dual Wingbeat']),
    ], items=['Full Restore', 'Full Restore'], extra='Mugshot: Blue'),
]

# ------------------------------------------------------------------ Pokémon salvajes (nivel de postgame)
def land(map_, label, pairs, rate=21):
    lv = [(48, 50), (48, 50), (50, 52), (50, 52), (50, 52), (50, 52), (52, 54), (52, 54), (53, 55), (53, 55), (55, 57), (55, 57)]
    return {'map': map_, 'base_label': label, 'land_mons': {'encounter_rate': rate, 'mons': [
        {'min_level': a, 'max_level': b, 'species': 'SPECIES_' + s} for (a, b), s in zip(lv, pairs)]}}

WILD = [
    land('MAP_KANTO_ROUTE2', 'gKantoRoute2',
         ['PIDGEOTTO', 'RATICATE', 'NIDORINA', 'NIDORINO', 'BUTTERFREE', 'BEEDRILL', 'PIDGEOT', 'FURRET', 'NIDOQUEEN', 'NIDOKING', 'KANGASKHAN', 'TAUROS']),
    land('MAP_KANTO_VIRIDIAN_FOREST', 'gKantoViridianForest',
         ['BUTTERFREE', 'BEEDRILL', 'PARASECT', 'VENOMOTH', 'LEDIAN', 'ARIADOS', 'PIKACHU', 'VIVILLON', 'SCYTHER', 'PINSIR', 'RAICHU', 'HERACROSS'], rate=8),
]

# ------------------------------------------------------------------ puntos de cura
HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_VIRIDIAN_CITY', 'map': 'MAP_KANTO_VIRIDIAN_CITY', 'x': 26, 'y': 27,
     'respawn_map': 'MAP_KANTO_VIRIDIAN_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_VIRIDIAN_CITY_POKEMON_CENTER_1F_NURSE'},
    {'id': 'HEAL_LOCATION_KANTO_PEWTER_CITY', 'map': 'MAP_KANTO_PEWTER_CITY', 'x': 17, 'y': 26,
     'respawn_map': 'MAP_KANTO_PEWTER_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_PEWTER_CITY_POKEMON_CENTER_1F_NURSE'},
]

# ------------------------------------------------------------------ utilidades para el resto de Kanto
def simple(const, name, cls, pic, lv, mons, gender='Male', music='Male', extra=''):
    """Entrenador de ruta: especies (o 'Especie @ Objeto') con niveles lv, lv+1...; movimientos por nivel."""
    t = f'=== {const} ===\nName: {name}\nClass: {cls}\nPic: {pic}\nGender: {gender}\nMusic: {music}\n'
    t += 'Double Battle: No\nAI: Smart Trainer\n' + (extra + '\n' if extra else '') + '\n'
    for i, m in enumerate(mons):
        t += f'{m}\nLevel: {lv + (i % 2)}\n\n'
    return (const, t)

def gym_leader(mapname, trainer, leader, badge_num, badge, stone, stone_name, intro, defeat, badge_info, stone_info, post):
    """Scripts y textos de un líder de Kanto: medalla, fanfarria y megapiedra (estilo Brock)."""
    p = f'{mapname}_EventScript_Leader'
    t = f'{mapname}_Text_Leader'
    flag = f'FLAG_KANTO_RECEIVED_{stone.replace("ITEM_", "")}'
    scripts = f'''{p}::
	trainerbattle_single {trainer}, {t}Intro, {t}Defeat, {p}Defeated, NO_MUSIC
	goto_if_unset {flag}, {p}GiveStone
	msgbox {t}PostBattle, MSGBOX_DEFAULT
	release
	end

{p}Defeated::
	message {t}ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE0{badge_num}_GET
	msgbox {t}BadgeInfo, MSGBOX_DEFAULT
	goto {p}GiveStone
	end

{p}GiveStone::
	giveitem {stone}
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag {flag}
	msgbox {t}StoneInfo, MSGBOX_DEFAULT
	release
	end
'''
    texts = {
        f'{t}Intro': intro, f'{t}Defeat': defeat,
        f'{t}ReceivedBadge': f'¡{{PLAYER}} ha recibido la {badge} de manos de {leader}!',
        f'{t}BadgeInfo': badge_info, f'{t}StoneInfo': stone_info, f'{t}PostBattle': post,
    }
    return p, scripts, texts

import kanto_zona2 as _Z2
MAPS.update(_Z2.MAPS); TRAINERS += _Z2.TRAINERS; WILD += _Z2.WILD; HEAL += _Z2.HEAL
import kanto_zona3 as _Z3
MAPS.update(_Z3.MAPS); TRAINERS += _Z3.TRAINERS; WILD += _Z3.WILD; HEAL += _Z3.HEAL
import kanto_zona4 as _Z4
MAPS.update(_Z4.MAPS); TRAINERS += _Z4.TRAINERS; WILD += _Z4.WILD; HEAL += _Z4.HEAL
import kanto_zona5 as _Z5
MAPS.update(_Z5.MAPS); TRAINERS += _Z5.TRAINERS; WILD += _Z5.WILD; HEAL += _Z5.HEAL
import kanto_zona6 as _Z6
MAPS.update(_Z6.MAPS); TRAINERS += _Z6.TRAINERS; WILD += _Z6.WILD; HEAL += _Z6.HEAL
import kanto_zona7 as _Z7
MAPS.update(_Z7.MAPS); TRAINERS += _Z7.TRAINERS; WILD += _Z7.WILD; HEAL += _Z7.HEAL
import kanto_zona8 as _Z8
MAPS.update(_Z8.MAPS); TRAINERS += _Z8.TRAINERS; WILD += _Z8.WILD; HEAL += _Z8.HEAL
import kanto_zona9 as _Z9
MAPS.update(_Z9.MAPS); TRAINERS += _Z9.TRAINERS; WILD += _Z9.WILD; HEAL += _Z9.HEAL
import kanto_zona10 as _Z10
MAPS.update(_Z10.MAPS); TRAINERS += _Z10.TRAINERS; WILD += _Z10.WILD; HEAL += _Z10.HEAL
import kanto_zona11 as _Z11
MAPS.update(_Z11.MAPS); TRAINERS += _Z11.TRAINERS; WILD += _Z11.WILD; HEAL += _Z11.HEAL
import kanto_zona12 as _Z12
MAPS.update(_Z12.MAPS); TRAINERS += _Z12.TRAINERS; WILD += _Z12.WILD; HEAL += _Z12.HEAL
import kanto_zona13 as _Z13
MAPS.update(_Z13.MAPS); TRAINERS += _Z13.TRAINERS; WILD += _Z13.WILD; HEAL += _Z13.HEAL
import kanto_zona14 as _Z14
MAPS.update(_Z14.MAPS); TRAINERS += _Z14.TRAINERS; WILD += _Z14.WILD; HEAL += _Z14.HEAL
import kanto_zona15 as _Z15
MAPS.update(_Z15.MAPS); TRAINERS += _Z15.TRAINERS; WILD += _Z15.WILD; HEAL += _Z15.HEAL
import kanto_zona16 as _Z16
MAPS.update(_Z16.MAPS); TRAINERS += _Z16.TRAINERS; WILD += _Z16.WILD; HEAL += _Z16.HEAL
