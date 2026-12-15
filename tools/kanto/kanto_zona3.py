# Kanto (postgame), tanda 3: Ruta 5, Ciudad Azafrán (Sabrina), Ruta 6 y Ciudad Carmín (Surge).
from kanto_maps import party, mon, simple, gym_leader, PC_MAP_SCRIPTS

def wild(map_, label, species, base, rate=21):
    """12 especies; niveles de base a base+6."""
    off = [(0, 2), (0, 2), (1, 3), (1, 3), (2, 4), (2, 4), (2, 4), (2, 4), (3, 5), (3, 5), (4, 6), (4, 6)]
    return {'map': map_, 'base_label': label, 'land_mons': {'encounter_rate': rate, 'mons': [
        {'min_level': base + a, 'max_level': base + b, 'species': 'SPECIES_' + s} for (a, b), s in zip(off, species)]}}

def pc(name, heal):
    return dict(map_scripts=PC_MAP_SCRIPTS(name), extra_scripts=f'{name}_OnTransition:\n\tsetrespawn {heal}\n\tend\n')

SURGE_P, SURGE_S, SURGE_T = gym_leader(
    'KantoVermilionCity_Gym', 'TRAINER_KANTO_LT_SURGE', 'el TENIENTE SURGE', 3, 'MEDALLA TRUENO',
    'ITEM_EELEKTROSSITE', 'EELEKTROSSITA',
    intro='SURGE: ¡Eh, tú! ¡Recluta! ¿Así que eres el CAMPEÓN de HOENN?|¡En la guerra, los POKéMON eléctricos me salvaron la vida!|¡Y te van a electrocutar igual que a mis enemigos!',
    defeat='¡Uaaah! ¡Eres un soldado de verdad!|Está bien, recluta. Te has ganado la MEDALLA TRUENO.',
    badge_info='SURGE: ¡Esa MEDALLA demuestra que tienes nervios de acero!|¡Y toma esto! Lo traje de un viaje a otra región.',
    stone_info='SURGE: Es una EELEKTROSSITA. ¡EELEKTROSS megaevoluciona y no deja ni las anguilas!|El siguiente GIMNASIO está en CIUDAD AZULONA. ¡Marcha!',
    post='SURGE: ¡Ja, ja! ¡Hacía años que nadie me daba una paliza así!',
)

SABRINA_P, SABRINA_S, SABRINA_T = gym_leader(
    'KantoSaffronCity_Gym', 'TRAINER_KANTO_SABRINA', 'SABRINA', 6, 'MEDALLA PANTANO',
    'ITEM_MEOWSTICITE', 'MEOWSTICITA',
    intro='SABRINA: Sabía que vendrías.|Hace tres días tuve una visión: un CAMPEÓN llegado del sur entraba por esa puerta.|No me gusta combatir, pero si es tu deseo… te enseñaré mis poderes.',
    defeat='Esto… no lo había previsto.|Tu poder supera lo que vi. Te has ganado la MEDALLA PANTANO.',
    badge_info='SABRINA: Con esa MEDALLA, ningún POKéMON dudará de tus órdenes.|Acepta también esto. Lo vi en tus manos en mi visión.',
    stone_info='SABRINA: Es una MEOWSTICITA. MEOWSTIC megaevoluciona y su mente se vuelve imparable.|Tu destino te espera en la MESETA AÑIL.',
    post='SABRINA: El futuro no está escrito…|Hoy lo he aprendido gracias a ti.',
)

VERMILION_GYM_SCRIPTS = '''KantoVermilionCity_Gym_OnLoad:
	setmetatile 3, 6, METATILE_VermilionGym_Beam_Node_TopLeft_Off, 1
	setmetatile 4, 6, METATILE_VermilionGym_Beam_Node_TopLeft_Edge_Off, 0
	setmetatile 5, 6, METATILE_VermilionGym_Floor, 0
	setmetatile 6, 6, METATILE_VermilionGym_Beam_Node_TopRight_Edge_Off, 0
	setmetatile 7, 6, METATILE_VermilionGym_Beam_Node_TopRight_Off, 1
	setmetatile 3, 7, METATILE_VermilionGym_Beam_Node_BottomLeft_Off, 1
	setmetatile 4, 7, METATILE_VermilionGym_Beam_Node_BottomLeft_Edge_Off, 0
	setmetatile 5, 7, METATILE_VermilionGym_Floor, 0
	setmetatile 6, 7, METATILE_VermilionGym_Beam_Node_BottomRight_Edge_Off, 0
	setmetatile 7, 7, METATILE_VermilionGym_Beam_Node_BottomRight_Off, 1
	end
'''

MAPS = {
# ------------------------------------------------------------------ RUTA 5
'KantoRoute5': dict(src='Route5_Frlg', objects={}),
'KantoRoute5_SouthEntrance': dict(
    src='Route5_SouthEntrance_Frlg',
    objects={0: ('npc', 'Bienvenido a CIUDAD AZAFRÁN.|Antes cerrábamos la entrada, pero ahora la ciudad está tranquila. ¡Adelante!')},
),
# ------------------------------------------------------------------ CIUDAD AZAFRÁN
'KantoSaffronCity_Connection': dict(src='SaffronCity_Connection_Frlg', objects={}),
'KantoSaffronCity': dict(
    src='SaffronCity_Frlg',
    objects={
        8: ('npc', 'El edificio grande es SILPH S.A. Fabrican POKé BALLS y muchas cosas más.|Dicen que el TEAM ROCKET ha vuelto a ocuparlo. ¡Qué miedo!'),
        9: ('npc', 'Estamos reparando el DOJO KARATE. ¡Algún día volverá a abrir!'),
        10: ('npc', 'SABRINA, la líder del GIMNASIO, puede ver el futuro.|Seguro que ya sabe que estás aquí.'),
        11: ('npc', '¡Mi PIDGEOT me lleva volando a cualquier ciudad de KANTO!'),
        12: ('npc', 'PIDGEOT: ¡Piiidgeooo!'),
        13: ('npc', 'AZAFRÁN es la ciudad más grande de KANTO.|¡Siempre me pierdo!'),
    },
    signs={
        0: 'CIUDAD AZAFRÁN|Brillante, dorada y llena de vida.',
        3: 'TRUCOS DEL ENTRENADOR|Los POKéMON psíquicos temen a los de tipo bicho, fantasma y siniestro.',
        4: 'SILPH S.A. - Oficina central',
        6: 'GIMNASIO POKéMON de CIUDAD AZAFRÁN|LÍDER: SABRINA|La maestra de los POKéMON psíquicos.',
    },
),
'KantoSaffronCity_PokemonCenter_1F': dict(
    src='SaffronCity_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'En SILPH S.A. inventaron la MASTER BALL. ¡Atrapa cualquier POKéMON sin fallar!'),
        2: ('npc', 'SABRINA tiene poderes psíquicos desde niña.|Dicen que puede doblar cucharas con la mente.'),
        3: ('npc', '¡He venido desde CIUDAD CARMÍN por la RUTA 6!'),
    },
    **pc('KantoSaffronCity_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_SAFFRON_CITY'),
),
'KantoSaffronCity_Mart': dict(
    src='SaffronCity_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_TIMER_BALL', 'ITEM_QUICK_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_RESTORE', 'ITEM_FULL_HEAL', 'ITEM_REVIVE', 'ITEM_MAX_REPEL']),
        1: ('npc', 'Las QUICK BALL funcionan de maravilla al principio del combate.'),
        2: ('npc', 'Vengo a por RESTAURAR TODO. ¡SABRINA no da tregua!'),
    },
),
'KantoSaffronCity_Gym': dict(
    src='SaffronCity_Gym_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_CAMERON', 'Siento tu presencia… Eres poderoso.', 'Mi mente se ha nublado…', 'Las baldosas te llevan de sala en sala. Concéntrate.'),
        1: ('trainer', 'TRAINER_KANTO_JOHAN', 'SABRINA nos enseñó a leer la mente. Ya sé qué vas a hacer.', '¡No lo había leído!', 'Tu mente es demasiado fuerte para mí.'),
        3: ('trainer', 'TRAINER_KANTO_AMANDA', 'Los espíritus me avisaron de tu llegada…', '¡Los espíritus se han ido!', 'Hasta los fantasmas te respetan.'),
        6: ('script', SABRINA_P),
        7: ('trainer', 'TRAINER_KANTO_TYRON', 'Con la mente puedo mover objetos. ¡Y vencerte!', '¡Mi concentración!', 'SABRINA está en la sala central.'),
        8: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo psíquico.|Las baldosas teletransportan de una sala a otra.|Usa POKéMON de tipo bicho, fantasma o siniestro. ¡Y cuidado con el MEGA-MEOWSTIC de SABRINA!'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD AZAFRÁN|LÍDER: SABRINA', 1: 'GIMNASIO POKéMON de CIUDAD AZAFRÁN|LÍDER: SABRINA'},
    extra_scripts=SABRINA_S,
    texts=SABRINA_T,
),
# ------------------------------------------------------------------ RUTA 6
'KantoRoute6_NorthEntrance': dict(
    src='Route6_NorthEntrance_Frlg',
    objects={0: ('npc', 'Al norte, CIUDAD AZAFRÁN. Al sur, CIUDAD CARMÍN.|¡Buen viaje!')},
),
'KantoRoute6': dict(
    src='Route6_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_KEIGO', '¡He cazado un bicho buenísimo en esta ruta!', '¡Mi bicho buenísimo!', 'Tendré que seguir buscando.'),
        1: ('trainer', 'TRAINER_KANTO_RICKY', '¡Mi novia y yo entrenamos juntos! ¡Te toca conmigo!', '¡Qué vergüenza delante de ella!', 'La próxima vez combatiremos en pareja.'),
        2: ('trainer', 'TRAINER_KANTO_NANCY', '¿Has vencido a RICKY? ¡Ahora yo!', '¡Los dos derrotados!', 'Somos mejor equipo que combatientes…'),
        4: ('trainer', 'TRAINER_KANTO_ISABELLE', '¡Hace un día precioso para combatir!', '¡Se me ha nublado el día!', 'CIUDAD CARMÍN está justo al sur.'),
    },
),
# ------------------------------------------------------------------ CIUDAD CARMÍN
'KantoVermilionCity': dict(
    src='VermilionCity_Frlg',
    objects={
        0: ('npc', 'CIUDAD CARMÍN es el puerto más importante de KANTO.|¡Llegan barcos de todas las regiones!'),
        1: ('npc', 'Hace años, un SNORLAX dormía en la RUTA 11 y no dejaba pasar a nadie.|Ahora se ha ido a dormir a otro sitio.'),
        2: ('npc', 'Mi MACHOP me ayuda a allanar el terreno para construir.|¡Es el mejor obrero de la ciudad!'),
        3: ('npc', 'MACHOP: ¡Machop! ¡Cho, cho!'),
        4: ('npc', '¡El TENIENTE SURGE fue soldado!|Dicen que sus POKéMON eléctricos son los más rápidos del mundo.'),
        5: ('script', 'KantoSeagallop_EventScript_FromVermilion'),  # SURCAMAR a las ISLAS SETE (tools/kanto/kanto_zona13.py)
        6: ('cut', 'FLAG_TEMP_12'),
    },
    signs={
        0: 'CIUDAD CARMÍN|El puerto de los atardeceres.',
        2: 'GIMNASIO POKéMON de CIUDAD CARMÍN|LÍDER: TENIENTE SURGE|¡El rayo americano!',
        3: 'PUERTO DE CARMÍN',
    },
),
'KantoVermilionCity_PokemonCenter_1F': dict(
    src='VermilionCity_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'He venido en barco desde HOENN. ¡Qué viaje más largo!'),
        2: ('npc', 'Los POKéMON de tipo tierra son inmunes a la electricidad.|¡Contra SURGE son lo mejor!'),
        3: ('npc', '¡Quiero ver el S.S. ANNE! … ¿Que ya se ha ido?'),
        4: ('npc', 'Me encanta volver a combatir contra entrenadores a los que ya he vencido.|¡Así veo cuánto han mejorado!'),
    },
    **pc('KantoVermilionCity_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_VERMILION_CITY'),
),
'KantoVermilionCity_Mart': dict(
    src='VermilionCity_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_POKE_BALL', 'ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_NET_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_HEAL', 'ITEM_PARALYZE_HEAL', 'ITEM_REVIVE', 'ITEM_MAX_REPEL']),
        1: ('npc', 'Contra SURGE, lleva ANTIPARALIZADORES. ¡Te lo digo por experiencia!'),
        2: ('npc', 'Los marineros que llegan al puerto compran aquí sus provisiones.'),
    },
),
'KantoVermilionCity_Gym': dict(
    src='VermilionCity_Gym_Frlg',
    map_scripts='\tmap_script MAP_SCRIPT_ON_LOAD, KantoVermilionCity_Gym_OnLoad\n',
    objects={
        0: ('script', SURGE_P),
        1: ('trainer', 'TRAINER_KANTO_BAILY', '¡Soy el ingeniero del GIMNASIO! ¡Yo diseñé las barreras eléctricas!', '¡Cortocircuito!', 'Las barreras están apagadas. SURGE quiere combatir cuanto antes.'),
        2: ('trainer', 'TRAINER_KANTO_DWAYNE', '¡Serví con el TENIENTE en el barco! ¡En guardia!', '¡Hundido!', 'El TENIENTE es mucho más duro que yo.'),
        3: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo eléctrico.|Hoy las barreras están apagadas: ¡SURGE te espera al fondo!|Lleva POKéMON de tipo tierra. ¡Y cuidado con su MEGA-EELEKTROSS, que no tiene debilidades!'),
        4: ('trainer', 'TRAINER_KANTO_TUCKER', 'Los caballeros combatimos con elegancia… ¡y con voltios!', '¡Qué falta de elegancia la mía!', 'SURGE tiene un genio terrible, pero es un gran líder.'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD CARMÍN|LÍDER: TENIENTE SURGE', 1: 'GIMNASIO POKéMON de CIUDAD CARMÍN|LÍDER: TENIENTE SURGE'},
    extra_scripts=VERMILION_GYM_SCRIPTS + SURGE_S,
    texts=SURGE_T,
),
}

TRAINERS = [
    # Gimnasio de Azafrán
    simple('TRAINER_KANTO_CAMERON', 'CAMERON', 'Psychic', 'Psychic M', 70, ['Slowking', 'Bronzong', 'Reuniclus']),
    simple('TRAINER_KANTO_JOHAN', 'JOHAN', 'Psychic', 'Psychic M', 70, ['Alakazam', 'Mr. Mime', 'Gallade']),
    simple('TRAINER_KANTO_AMANDA', 'AMANDA', 'Hex Maniac', 'Hex Maniac', 71, ['Gengar', 'Mismagius', 'Banette'], gender='Female', music='Suspicious'),
    simple('TRAINER_KANTO_TYRON', 'TYRON', 'Psychic', 'Psychic M', 71, ['Exeggutor', 'Hypno', 'Metagross']),
    party('TRAINER_KANTO_SABRINA', 'SABRINA', 'Leader', 'Leader Sabrina Frlg', [
        mon('Alakazam', 72, 'Magic Guard', 'Timid', 'Life Orb', ['Psychic', 'Focus Blast', 'Shadow Ball', 'Dazzling Gleam']),
        mon('Espeon', 72, 'Magic Bounce', 'Timid', 'Leftovers', ['Psychic', 'Shadow Ball', 'Calm Mind', 'Morning Sun']),
        mon('Hatterene', 73, 'Magic Bounce', 'Quiet', 'Sitrus Berry', ['Psychic', 'Dazzling Gleam', 'Mystical Fire', 'Trick Room']),
        mon('Gardevoir', 73, 'Trace', 'Modest', 'Choice Scarf', ['Moonblast', 'Psychic', 'Focus Blast', 'Thunderbolt']),
        mon('Mr. Mime', 74, 'Filter', 'Timid', 'Light Clay', ['Reflect', 'Light Screen', 'Psychic', 'Dazzling Gleam']),
        mon('Meowstic', 76, 'Prankster', 'Timid', 'Meowsticite', ['Psychic', 'Shadow Ball', 'Thunder Wave', 'Calm Mind']),
    ], gender='Female', music='Female', items=['Full Restore', 'Full Restore'], extra='Mugshot: Purple'),
    # Ruta 6
    simple('TRAINER_KANTO_KEIGO', 'KEIGO', 'Bug Catcher', 'Bug Catcher', 62, ['Scizor', 'Yanmega', 'Butterfree']),
    simple('TRAINER_KANTO_RICKY', 'RICKY', 'Camper', 'Camper', 62, ['Arcanine', 'Marowak', 'Sandslash']),
    simple('TRAINER_KANTO_NANCY', 'NANCY', 'Picnicker', 'Picnicker', 62, ['Ninetales', 'Bellossom', 'Wigglytuff'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_ISABELLE', 'ISABELLE', 'Picnicker', 'Picnicker', 63, ['Vileplume', 'Venusaur', 'Togekiss'], gender='Female', music='Girl'),
    # Gimnasio de Carmín
    simple('TRAINER_KANTO_BAILY', 'BAILY', 'Expert', 'Expert M', 63, ['Magnezone', 'Electrode', 'Rotom-Wash'], music='Intense'),
    simple('TRAINER_KANTO_DWAYNE', 'DWAYNE', 'Sailor', 'Sailor', 63, ['Raichu', 'Lanturn', 'Electivire']),
    simple('TRAINER_KANTO_TUCKER', 'TUCKER', 'Gentleman', 'Gentleman', 64, ['Ampharos', 'Jolteon', 'Zebstrika'], music='Rich'),
    party('TRAINER_KANTO_LT_SURGE', 'SURGE', 'Leader', 'Leader Lt Surge Frlg', [
        mon('Raichu', 64, 'Lightning Rod', 'Timid', 'Focus Sash', ['Thunderbolt', 'Nasty Plot', 'Focus Blast', 'Surf']),
        mon('Electivire', 65, 'Motor Drive', 'Adamant', 'Life Orb', ['Wild Charge', 'Ice Punch', 'Cross Chop', 'Earthquake']),
        mon('Jolteon', 65, 'Volt Absorb', 'Timid', 'Choice Specs', ['Thunderbolt', 'Shadow Ball', 'Volt Switch', 'Hyper Voice']),
        mon('Magnezone', 66, 'Sturdy', 'Modest', 'Air Balloon', ['Thunderbolt', 'Flash Cannon', 'Volt Switch', 'Body Press']),
        mon('Rotom-Heat', 66, 'Levitate', 'Bold', 'Leftovers', ['Overheat', 'Thunderbolt', 'Will-O-Wisp', 'Volt Switch']),
        mon('Eelektross', 68, 'Levitate', 'Adamant', 'Eelektrossite', ['Wild Charge', 'Drain Punch', 'Crunch', 'Coil']),
    ], items=['Full Restore', 'Full Restore'], extra='Mugshot: Yellow'),
]

WILD = [
    wild('MAP_KANTO_ROUTE5', 'gKantoRoute5',
         ['PIDGEOTTO', 'MEOWTH', 'PERSIAN', 'ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'MANKEY', 'PRIMEAPE', 'PIDGEOT', 'ABRA', 'KADABRA'], 58),
    wild('MAP_KANTO_ROUTE6', 'gKantoRoute6',
         ['PIDGEOTTO', 'MEOWTH', 'PERSIAN', 'ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'PSYDUCK', 'GOLDUCK', 'PIDGEOT', 'ABRA', 'KADABRA'], 60),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_SAFFRON_CITY', 'map': 'MAP_KANTO_SAFFRON_CITY', 'x': 24, 'y': 39,
     'respawn_map': 'MAP_KANTO_SAFFRON_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_SAFFRON_CITY_POKEMON_CENTER_1F_NURSE'},
    {'id': 'HEAL_LOCATION_KANTO_VERMILION_CITY', 'map': 'MAP_KANTO_VERMILION_CITY', 'x': 15, 'y': 7,
     'respawn_map': 'MAP_KANTO_VERMILION_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_VERMILION_CITY_POKEMON_CENTER_1F_NURSE'},
]
