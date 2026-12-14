# Kanto (postgame), tanda 7: Gimnasio de Ciudad Verde (Giovanni), Ruta 22 y control de medallas.
from kanto_maps import party, mon, simple, gym_leader

GIOVANNI_P, GIOVANNI_S, GIOVANNI_T = gym_leader(
    'KantoViridianCity_Gym', 'TRAINER_KANTO_GIOVANNI', 'GIOVANNI', 8, 'MEDALLA TIERRA',
    'ITEM_KANGASKHANITE', 'KANGASKHANITA',
    intro='GIOVANNI: Vaya, vaya… El CAMPEÓN de HOENN.|Dejé el TEAM ROCKET hace años para volver a empezar.|Este GIMNASIO es lo único que me queda.|Muéstrame si eres digno de la última MEDALLA de KANTO.',
    defeat='¡Ja! Ha sido un combate excelente.|Toma la MEDALLA TIERRA. Te la has ganado.',
    badge_info='GIOVANNI: Con las ocho MEDALLAS de KANTO, los guardias de la RUTA 22 te dejarán pasar a la MESETA AÑIL.|Y llévate esto. Ya no lo necesito.',
    stone_info='GIOVANNI: Es una KANGASKHANITA. KANGASKHAN megaevoluciona y la cría combate junto a su madre.|Ve a la LIGA POKéMON. El CAMPEÓN ADRIAN te espera.',
    post='GIOVANNI: Volveré a entrenar en soledad.|Algún día volveremos a vernos, CAMPEÓN.',
)

BADGE_CHECK = 'KantoRoute22_NorthEntrance_EventScript_BadgeCheck'
GATE_SCRIPTS = f'''{BADGE_CHECK}::
	lockall
''' + ''.join(f'\tgoto_if_unset FLAG_KANTO_BADGE0{n}_GET, {BADGE_CHECK}Fail\n' for n in range(1, 9)) + f'''	msgbox KantoRoute22_NorthEntrance_Text_Pass, MSGBOX_DEFAULT
	setvar VAR_TEMP_1, 1
	releaseall
	end

{BADGE_CHECK}Fail::
	msgbox KantoRoute22_NorthEntrance_Text_Fail, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoCommon_Movement_StepDown
	waitmovement 0
	releaseall
	end
'''

MAPS = {
'KantoViridianCity_Gym': dict(
    src='ViridianCity_Gym_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_TAKASHI', '¡El karate es fuerza y disciplina!', '¡Mi disciplina ha fallado!', 'GIOVANNI está al fondo, al otro lado de las flechas.'),
        1: ('trainer', 'TRAINER_KANTO_YUJI', '¡Los POKéMON de tierra no temen a nada!', '¡Me has enterrado!', 'Las flechas del suelo te mueven solas. ¡Cuidado!'),
        3: ('trainer', 'TRAINER_KANTO_JASON', '¡Mi único POKéMON es un coloso!', '¡Ha caído el coloso!', 'GIOVANNI tiene POKéMON todavía más grandes.'),
        5: ('trainer', 'TRAINER_KANTO_KIYO', '¡Entreno con GIOVANNI todas las mañanas!', '¡Puñetazo fallido!', 'GIOVANNI es mucho más duro que yo.'),
        8: ('trainer', 'TRAINER_KANTO_WARREN', 'Soy el último antes del jefe. ¡No pasarás!', '¡Has pasado!', 'Ve con cuidado. GIOVANNI no tiene piedad.'),
        7: ('script', GIOVANNI_P),
        9: ('npc', '¡Hola, aspirante! Este es el último GIMNASIO de KANTO, de tipo tierra.|Las flechas del suelo te arrastran: busca el camino hacia el fondo.|Usa POKéMON de agua, planta o hielo. ¡Y cuidado con su MEGA-KANGASKHAN, que golpea dos veces!'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD VERDE|LÍDER: GIOVANNI', 1: 'GIMNASIO POKéMON de CIUDAD VERDE|LÍDER: GIOVANNI'},
    extra_scripts=GIOVANNI_S,
    texts=GIOVANNI_T,
),
'KantoRoute22': dict(
    src='Route22_Frlg',
    objects={},
    signs={0: 'LIGA POKéMON|Entrada a la CALLE VICTORIA.'},
),
'KantoRoute22_NorthEntrance': dict(
    src='Route22_NorthEntrance_Frlg',
    objects={0: ('npc', 'Solo los entrenadores con las ocho MEDALLAS de KANTO pueden pasar a la LIGA POKéMON.')},
    coords=[{'x': 7, 'y': 2, 'script': BADGE_CHECK}],
    extra_scripts=GATE_SCRIPTS,
    texts={
        'KantoRoute22_NorthEntrance_Text_Fail': 'Alto. Para llegar a la LIGA POKéMON necesitas las ocho MEDALLAS de KANTO.|Vuelve cuando las tengas.',
        'KantoRoute22_NorthEntrance_Text_Pass': '¡Las ocho MEDALLAS de KANTO! Adelante, puedes pasar.',
    },
),
}

TRAINERS = [
    simple('TRAINER_KANTO_TAKASHI', 'TAKASHI', 'Black Belt', 'Black Belt', 74, ['Machamp', 'Hitmonlee', 'Conkeldurr']),
    simple('TRAINER_KANTO_YUJI', 'YUJI', 'Cooltrainer', 'Cooltrainer M', 74, ['Sandslash', 'Golem', 'Excadrill']),
    simple('TRAINER_KANTO_JASON', 'JASON', 'Tamer Frlg', 'Tamer Frlg', 77, ['Rhyperior']),
    simple('TRAINER_KANTO_KIYO', 'KIYO', 'Black Belt', 'Black Belt', 75, ['Hitmonchan', 'Machamp', 'Lucario']),
    simple('TRAINER_KANTO_WARREN', 'WARREN', 'Cooltrainer', 'Cooltrainer M', 75, ['Marowak', 'Nidoking', 'Mamoswine']),
    party('TRAINER_KANTO_GIOVANNI', 'GIOVANNI', 'Leader', 'Leader Giovanni Frlg', [
        mon('Rhyperior', 76, 'Solid Rock', 'Adamant', 'Weakness Policy', ['Earthquake', 'Stone Edge', 'Megahorn', 'Ice Punch']),
        mon('Nidoqueen', 77, 'Sheer Force', 'Modest', 'Life Orb', ['Earth Power', 'Sludge Wave', 'Ice Beam', 'Thunderbolt']),
        mon('Persian-Alola', 77, 'Fur Coat', 'Timid', 'Leftovers', ['Dark Pulse', 'Nasty Plot', 'Power Gem', 'Thunderbolt']),
        mon('Nidoking', 78, 'Sheer Force', 'Timid', 'Life Orb', ['Earth Power', 'Sludge Wave', 'Ice Beam', 'Flamethrower']),
        mon('Garchomp', 78, 'Rough Skin', 'Jolly', 'Rocky Helmet', ['Earthquake', 'Dragon Claw', 'Stone Edge', 'Swords Dance']),
        mon('Kangaskhan', 80, 'Scrappy', 'Adamant', 'Kangaskhanite', ['Fake Out', 'Double-Edge', 'Sucker Punch', 'Earthquake']),
    ], items=['Full Restore', 'Full Restore'], extra='Mugshot: Green'),
]

WILD = [
    {'map': 'MAP_KANTO_ROUTE22', 'base_label': 'gKantoRoute22', 'land_mons': {'encounter_rate': 21, 'mons': [
        {'min_level': 60 + a, 'max_level': 62 + a, 'species': 'SPECIES_' + s} for a, s in zip(
            [0, 0, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4],
            ['RATICATE', 'SPEAROW', 'FEAROW', 'MANKEY', 'PRIMEAPE', 'NIDORINA', 'NIDORINO', 'RATICATE', 'NIDOQUEEN', 'NIDOKING', 'ANNIHILAPE', 'FEAROW'])]}},
]

HEAL = []
