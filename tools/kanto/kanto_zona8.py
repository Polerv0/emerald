# Kanto (postgame), tanda 8: Ruta 23, Calle Victoria, Meseta Añil, Alto Mando, ADRIAN y Salón de la Fama.
from kanto_maps import party, mon, simple, PC_MAP_SCRIPTS
from kanto_zona3 import wild

E4_FLAGS = ['FLAG_KANTO_DEFEATED_LORELEI', 'FLAG_KANTO_DEFEATED_BRUNO', 'FLAG_KANTO_DEFEATED_AGATHA', 'FLAG_KANTO_DEFEATED_LANCE']
LEAGUE = 'KantoPokemonLeague_'

def e4_room(room, trainer, flag, intro, defeat, post, lance=False):
    """Sala del Alto Mando: combate, puerta que se abre al ganar (y sigue abierta al recargar)."""
    m = LEAGUE + room
    p = f'{m}_EventScript_Member'
    # Los scripts comunes de la Liga de RojoFuego solo se ensamblan en esa versión: copia propia.
    y = 4 if lance else 1
    open_now, open_load = f'{m}_OpenDoor', f'{m}_SetDoorOpen'
    scripts = f'''{open_load}:
	setmetatile 6, {y}, METATILE_PokemonLeague_Door_Top_Open, 1
	setmetatile 6, {y + 1}, METATILE_PokemonLeague_Door_Mid_Open, 0
	return

{open_now}:
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	call {open_load}
	special DrawWholeMapView
	return

{m}_OnLoad:
	call_if_set {flag}, {open_load}
''' + ('' if lance else f'''	call_if_eq VAR_TEMP_1, 1, {m}_CloseEntry
''') + f'''	end
''' + ('' if lance else f'''
{m}_OnWarp:
	map_script_2 VAR_TEMP_1, 0, {m}_TurnNorth
	.2byte 0

{m}_TurnNorth:
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

{m}_OnFrame:
	map_script_2 VAR_TEMP_1, 0, {m}_EnterRoom
	.2byte 0

{m}_EnterRoom:
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp5
	waitmovement 0
	setvar VAR_TEMP_1, 1
	playse SE_UNLOCK
	call {m}_CloseEntry
	special DrawWholeMapView
	releaseall
	end

{m}_CloseEntry:
	setmetatile 5, 11, METATILE_PokemonLeague_Entry_TopLeft_Closed, 1
	setmetatile 6, 11, METATILE_PokemonLeague_Entry_TopMid_Closed, 1
	setmetatile 7, 11, METATILE_PokemonLeague_Entry_TopRight_Closed, 1
	setmetatile 5, 12, METATILE_PokemonLeague_Entry_BottomLeft_Closed, 1
	setmetatile 6, 12, METATILE_PokemonLeague_Entry_BottomMid_Closed, 1
	setmetatile 7, 12, METATILE_PokemonLeague_Entry_BottomRight_Closed, 1
	return
''') + f'''
{p}::
	lock
	faceplayer
	goto_if_set {flag}, {p}Post
	msgbox {m}_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro {trainer}, {m}_Text_Defeat
	setflag {flag}
	call {open_now}
	msgbox {m}_Text_Post, MSGBOX_DEFAULT
	release
	end

{p}Post::
	msgbox {m}_Text_Post, MSGBOX_DEFAULT
	release
	end
'''
    return m, dict(
        src=f'PokemonLeague_{room}_Frlg',
        map_scripts=f'\tmap_script MAP_SCRIPT_ON_LOAD, {m}_OnLoad\n' + ('' if lance else
            f'\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, {m}_OnWarp\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, {m}_OnFrame\n'),
        objects={0: ('script', p)},
        extra_scripts=scripts,
        texts={f'{m}_Text_Intro': intro, f'{m}_Text_Defeat': defeat, f'{m}_Text_Post': post},
    )

ROOMS = [
    e4_room('LoreleisRoom', 'TRAINER_KANTO_LORELEI', E4_FLAGS[0],
            'Bienvenido a la LIGA POKéMON de KANTO.|Soy LORELEI, del ALTO MANDO.|Nadie me supera con los POKéMON de tipo hielo.|Tus POKéMON quedarán congelados a mi merced. ¿Preparado?',
            '… ¡Esto no debería pasar!',
            'Eres mejor de lo que pensaba. Sigue adelante.|Solo has probado una pequeña parte del poder de la LIGA.'),
    e4_room('BrunosRoom', 'TRAINER_KANTO_BRUNO', E4_FLAGS[1],
            'Soy BRUNO, del ALTO MANDO.|Mis POKéMON y yo entrenamos los músculos hasta el límite.|¡Prepárate para sentir nuestra fuerza! ¡Hu-ah!',
            '¿Cómo? ¿He perdido?',
            'Mi trabajo ha terminado. Ve a enfrentarte al siguiente desafío.'),
    e4_room('AgathasRoom', 'TRAINER_KANTO_AGATHA', E4_FLAGS[2],
            'Soy AGATHA, del ALTO MANDO.|Ese viejo de OAK dice que los POKéMON son para quererlos…|¡Bah! Los POKéMON son para combatir. ¡Te enseñaré cómo combate una entrenadora de verdad!',
            '¡Oh, cielos! Eres especial, muchacho.',
            'Has ganado. Ahora entiendo por qué eres CAMPEÓN en HOENN.|Sigue adelante. LANCE te está esperando.'),
    e4_room('LancesRoom', 'TRAINER_KANTO_LANCE', E4_FLAGS[3],
            '¡Te estaba esperando!|Soy LANCE, el líder del ALTO MANDO.|Los dragones son POKéMON místicos, difíciles de capturar y de entrenar.|¡Pero su poder es incomparable! ¡Prepárate para perder!',
            '¡Increíble! Has derrotado a mis dragones.',
            'Aún queda un combate. El CAMPEÓN de KANTO, ADRIAN, te espera.|Es el entrenador más fuerte que he conocido. ¡Suerte!', lance=True),
]

CHAMP = LEAGUE + 'ChampionsRoom'
HOF = LEAGUE + 'HallOfFame'
CHAMP_SCRIPTS = f'''{CHAMP}_EventScript_Adrian::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_ADRIAN, TRUE
	msgbox {CHAMP}_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ADRIAN, {CHAMP}_Text_Defeat
	msgbox {CHAMP}_Text_Post, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_CHAMPION
	setflag FLAG_KANTO_HOF_PENDING
''' + ''.join(f'\tclearflag {f}\n' for f in E4_FLAGS) + f'''	warp MAP_KANTO_POKEMON_LEAGUE_HALL_OF_FAME, 5, 9
	waitstate
	release
	end
'''
HOF_SCRIPTS = f'''{HOF}_OnFrame:
	map_script_2 VAR_TEMP_1, 0, {HOF}_EventScript_Enter
	.2byte 0

{HOF}_EventScript_Enter::
	lockall
	turnobject LOCALID_PLAYER, DIR_NORTH
	msgbox {HOF}_Text_Oak, MSGBOX_DEFAULT
	closemessage
	setvar VAR_TEMP_1, 1
	fadescreenspeed FADE_TO_BLACK, 24
	special GameClear
	releaseall
	end
'''

INDIGO_PC = 'KantoIndigoPlateau_PokemonCenter_1F'

MAPS = {
# ------------------------------------------------------------------ RUTA 23
'KantoRoute23': dict(src='Route23_Frlg', objects={}, signs={8: 'CALLE VICTORIA|Entrada a la LIGA POKéMON.'}),
# ------------------------------------------------------------------ CALLE VICTORIA (barreras abiertas: sin puzzle de rocas)
'KantoVictoryRoad_1F': dict(
    src='VictoryRoad_1F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_ROLANDO', '¡Aquí solo llegan los mejores entrenadores de KANTO!', '¡Eres de otro nivel!', 'La salida está más arriba.'),
        1: ('trainer', 'TRAINER_KANTO_NAOMI', '¡Llevo meses entrenando en esta cueva!', '¡Meses perdidos!', 'Tú sí que estás preparado para la LIGA.'),
        2: ('item', 'ITEM_RARE_CANDY'),
        3: ('item', 'ITEM_MAX_ELIXIR'),
    },
),
'KantoVictoryRoad_2F': dict(
    src='VictoryRoad_2F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_DAWSON', '¡Mis POKéMON son los más raros de la CALLE VICTORIA!', '¡Mis rarezas!', 'Debería capturar POKéMON más fuertes.'),
        1: ('trainer', 'TRAINER_KANTO_DAISUKE', '¡Entreno en la oscuridad para endurecer el espíritu!', '¡Mi espíritu!', 'El ALTO MANDO es todavía más duro.'),
        3: ('trainer', 'TRAINER_KANTO_VINCENT', '¡Mis POKéMON están domados para ganar!', '¡Se han rebelado!', 'Ya casi estás en la MESETA AÑIL.'),
        6: ('item', 'ITEM_PP_MAX'),
        7: ('item', 'ITEM_FULL_RESTORE'),
    },
),
'KantoVictoryRoad_3F': dict(
    src='VictoryRoad_3F_Frlg',
    # Fase F: legendario del postgame (tools/legendarios/generar.py)
    extra_objects=[{'graphics_id': 'OBJ_EVENT_GFX_SPECIES(MOLTRES)', 'x': 31, 'y': 10, 'elevation': 3, 'script': 'Leg_EventScript_Moltres', 'flag': 'FLAG_HIDE_LEG_MOLTRES'}],
    objects={
        0: ('trainer', 'TRAINER_KANTO_GEORGE', '¡Soy el último obstáculo antes de la LIGA!', '¡Obstáculo superado!', 'La salida está al norte.'),
        1: ('trainer', 'TRAINER_KANTO_ALEXA', '¿Vas a la LIGA? ¡Primero tendrás que ganarme!', '¡Me has ganado!', 'Saluda a LANCE de mi parte.'),
        2: ('trainer', 'TRAINER_KANTO_COLBY', '¡He fallado tres veces en la LIGA! ¡Pero contigo no fallaré!', '¡Cuarta derrota!', 'Tú tienes madera de CAMPEÓN.'),
        4: ('item', 'ITEM_MAX_REVIVE'),
        5: ('item', 'ITEM_TM50'),
    },
),
# ------------------------------------------------------------------ MESETA AÑIL
'KantoIndigoPlateau_Exterior': dict(src='IndigoPlateau_Exterior_Frlg', objects={}),
INDIGO_PC: dict(
    src='IndigoPlateau_PokemonCenter_1F_Frlg',
    map_scripts=PC_MAP_SCRIPTS(INDIGO_PC),
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_FULL_RESTORE', 'ITEM_MAX_POTION', 'ITEM_REVIVE', 'ITEM_MAX_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_MAX_ETHER', 'ITEM_MAX_REPEL']),
        1: ('nurse',),
        2: ('npc', '¡Hola, futuro CAMPEÓN de KANTO!|El ALTO MANDO son cuatro entrenadores de élite: LORELEI, BRUNO, AGATHA y LANCE.|Si sales de la LIGA a mitad, tendrás que empezar de nuevo.|¡Y al final te espera ADRIAN, el CAMPEÓN, con su MEGA-SCEPTILE!'),
        3: ('npc', 'Más allá de esta puerta está el ALTO MANDO.|Una vez dentro, no hay vuelta atrás… ¡a menos que quieras empezar otra vez!'),
    },
    extra_scripts=f'{INDIGO_PC}_OnTransition:\n\tsetrespawn HEAL_LOCATION_KANTO_INDIGO_PLATEAU\n'
                  + ''.join(f'\tclearflag {f}\n' for f in E4_FLAGS) + '\tend\n',
),
# ------------------------------------------------------------------ CAMPEÓN Y SALÓN DE LA FAMA
CHAMP: dict(
    src='PokemonLeague_ChampionsRoom_Frlg',
    objects={0: ('script', f'{CHAMP}_EventScript_Adrian')},
    objects_gfx={0: {'gfx': 'OBJ_EVENT_GFX_ADRIAN'}},
    extra_scripts=CHAMP_SCRIPTS,
    texts={
        f'{CHAMP}_Text_Intro': 'ADRIAN: Así que tú eres el CAMPEÓN de HOENN.|Has vencido a los ocho líderes y al ALTO MANDO de KANTO. Impresionante.|Yo también soy de HOENN, de CIUDAD ALGARIA. Empecé con un TREECKO, viajé hasta aquí y me quedé.|…Espera. ¿Conoces a POLER? Es mi mejor amigo.|Le regalé un BELDUM variocolor el día que decidió hacerse entrenador. ¿Así que tú eres su gran rival?|Entonces ya sé lo fuerte que eres… ¡y no pienso cederte el título tan fácilmente!',
        f'{CHAMP}_Text_Defeat': 'Increíble… Eres el entrenador más fuerte que he visto.',
        f'{CHAMP}_Text_Post': 'ADRIAN: Felicidades. Desde hoy eres el CAMPEÓN de HOENN y de KANTO.|Creo que va siendo hora de volver a ALGARIA a ver a POLER. Si pasas por allí, búscanos.|Ahora ven conmigo. Tu nombre merece estar en el SALÓN DE LA FAMA.',
    },
),
HOF: dict(
    src='PokemonLeague_HallOfFame_Frlg',
    map_scripts=f'\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, {HOF}_OnFrame\n',
    objects={0: ('npc', '¡Enhorabuena, CAMPEÓN!')},
    extra_scripts=HOF_SCRIPTS,
    texts={f'{HOF}_Text_Oak': 'PROF. OAK: ¡Enhorabuena! ¡Has conquistado la LIGA POKéMON de KANTO!|Aquí quedan registrados para siempre los entrenadores que la superan, junto a sus POKéMON.|¡Registremos tu nombre y el de tus compañeros!'},
),
}
for name, spec in ROOMS:
    MAPS[name] = spec

TRAINERS = [
    # Calle Victoria
    simple('TRAINER_KANTO_ROLANDO', 'ROLANDO', 'Cooltrainer', 'Cooltrainer M', 76, ['Venusaur', 'Blastoise', 'Charizard']),
    simple('TRAINER_KANTO_NAOMI', 'NAOMI', 'Cooltrainer', 'Cooltrainer F', 76, ['Rapidash', 'Ninetales', 'Clefable'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_DAWSON', 'DAWSON', 'Pokemaniac', 'Pokemaniac', 76, ['Lapras', 'Lickilicky', 'Charizard'], music='Suspicious'),
    simple('TRAINER_KANTO_DAISUKE', 'DAISUKE', 'Black Belt', 'Black Belt', 77, ['Machamp', 'Hitmontop', 'Conkeldurr']),
    simple('TRAINER_KANTO_VINCENT', 'VINCENT', 'Tamer Frlg', 'Tamer Frlg', 77, ['Persian', 'Golduck', 'Arcanine']),
    simple('TRAINER_KANTO_GEORGE', 'GEORGE', 'Cooltrainer', 'Cooltrainer M', 77, ['Exeggutor', 'Cloyster', 'Electivire']),
    simple('TRAINER_KANTO_ALEXA', 'ALEXA', 'Cooltrainer', 'Cooltrainer F', 78, ['Clefable', 'Wigglytuff', 'Dewgong'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_COLBY', 'COLBY', 'Cooltrainer', 'Cooltrainer M', 78, ['Kingler', 'Poliwrath', 'Kingdra']),
    # Alto Mando
    party('TRAINER_KANTO_LORELEI', 'LORELEI', 'Elite Four', 'Elite Four Lorelei Frlg', [
        mon('Cloyster', 78, 'Skill Link', 'Jolly', 'White Herb', ['Icicle Spear', 'Rock Blast', 'Shell Smash', 'Ice Shard']),
        mon('Froslass', 78, 'Cursed Body', 'Timid', 'Focus Sash', ['Ice Beam', 'Shadow Ball', 'Spikes', 'Will-O-Wisp']),
        mon('Mamoswine', 79, 'Thick Fat', 'Adamant', 'Life Orb', ['Icicle Crash', 'Earthquake', 'Ice Shard', 'Knock Off']),
        mon('Weavile', 79, 'Pressure', 'Jolly', 'Choice Band', ['Triple Axel', 'Knock Off', 'Ice Shard', 'Low Kick']),
        mon('Lapras', 80, 'Water Absorb', 'Modest', 'Leftovers', ['Freeze-Dry', 'Hydro Pump', 'Thunderbolt', 'Sparkling Aria']),
        mon('Glalie', 80, 'Inner Focus', 'Jolly', 'Glalitite', ['Return', 'Ice Shard', 'Earthquake', 'Explosion']),
    ], gender='Female', music='Elite Four', items=['Full Restore', 'Full Restore']),
    party('TRAINER_KANTO_BRUNO', 'BRUNO', 'Elite Four', 'Elite Four Bruno Frlg', [
        mon('Hitmonlee', 79, 'Reckless', 'Jolly', 'Life Orb', ['High Jump Kick', 'Knock Off', 'Mach Punch', 'Blaze Kick']),
        mon('Hitmonchan', 79, 'Iron Fist', 'Adamant', 'Assault Vest', ['Drain Punch', 'Ice Punch', 'Thunder Punch', 'Mach Punch']),
        mon('Conkeldurr', 80, 'Guts', 'Adamant', 'Flame Orb', ['Mach Punch', 'Drain Punch', 'Knock Off', 'Ice Punch']),
        mon('Lucario', 80, 'Justified', 'Timid', 'Life Orb', ['Aura Sphere', 'Flash Cannon', 'Vacuum Wave', 'Nasty Plot']),
        mon('Machamp', 81, 'No Guard', 'Adamant', 'Choice Band', ['Dynamic Punch', 'Stone Edge', 'Knock Off', 'Bullet Punch']),
        mon('Medicham', 81, 'Pure Power', 'Jolly', 'Medichamite', ['High Jump Kick', 'Zen Headbutt', 'Ice Punch', 'Bullet Punch']),
    ], music='Elite Four', items=['Full Restore', 'Full Restore']),
    party('TRAINER_KANTO_AGATHA', 'AGATHA', 'Elite Four', 'Elite Four Agatha Frlg', [
        mon('Mismagius', 80, 'Levitate', 'Timid', 'Focus Sash', ['Shadow Ball', 'Dazzling Gleam', 'Nasty Plot', 'Thunderbolt']),
        mon('Dusknoir', 80, 'Frisk', 'Impish', 'Leftovers', ['Poltergeist', 'Earthquake', 'Will-O-Wisp', 'Pain Split']),
        mon('Chandelure', 81, 'Flash Fire', 'Modest', 'Choice Specs', ['Shadow Ball', 'Fire Blast', 'Energy Ball', 'Trick']),
        mon('Aegislash', 81, 'Stance Change', 'Quiet', 'Leftovers', ['Shadow Ball', 'Flash Cannon', "King's Shield", 'Shadow Sneak']),
        mon('Dragapult', 82, 'Infiltrator', 'Jolly', 'Life Orb', ['Dragon Darts', 'Phantom Force', 'U-turn', 'Sucker Punch']),
        mon('Gengar', 82, 'Cursed Body', 'Timid', 'Gengarite', ['Shadow Ball', 'Sludge Wave', 'Focus Blast', 'Hypnosis']),
    ], gender='Female', music='Elite Four', items=['Full Restore', 'Full Restore']),
    party('TRAINER_KANTO_LANCE', 'LANCE', 'Elite Four', 'Elite Four Lance Frlg', [
        mon('Gyarados', 81, 'Moxie', 'Jolly', 'Lum Berry', ['Waterfall', 'Bounce', 'Earthquake', 'Dragon Dance']),
        mon('Kingdra', 81, 'Sniper', 'Modest', 'Scope Lens', ['Draco Meteor', 'Hydro Pump', 'Ice Beam', 'Focus Energy']),
        mon('Aerodactyl', 82, 'Unnerve', 'Jolly', 'Focus Sash', ['Stone Edge', 'Earthquake', 'Dual Wingbeat', 'Stealth Rock']),
        mon('Salamence', 82, 'Intimidate', 'Naive', 'Life Orb', ['Draco Meteor', 'Dragon Claw', 'Fire Blast', 'Earthquake']),
        mon('Haxorus', 83, 'Mold Breaker', 'Jolly', 'Choice Band', ['Outrage', 'Earthquake', 'Poison Jab', 'Close Combat']),
        mon('Dragonite', 84, 'Multiscale', 'Adamant', 'Dragoninite', ['Dragon Dance', 'Extreme Speed', 'Dragon Claw', 'Earthquake']),
    ], music='Elite Four', items=['Full Restore', 'Full Restore']),
]

CAVE = ['GOLBAT', 'GRAVELER', 'ONIX', 'MACHOKE', 'MAROWAK', 'GOLEM', 'MACHAMP', 'CROBAT', 'STEELIX', 'RHYDON', 'ARCHALUDON', 'TYRANITAR']
WILD = [
    wild('MAP_KANTO_ROUTE23', 'gKantoRoute23',
         ['FEAROW', 'ARBOK', 'SANDSLASH', 'NIDOQUEEN', 'NIDOKING', 'PRIMEAPE', 'DITTO', 'ANNIHILAPE', 'FEAROW', 'ARBOK', 'GLISCOR', 'GARCHOMP'], 66),
    wild('MAP_KANTO_VICTORY_ROAD_1F', 'gKantoVictoryRoad_1F', CAVE, 66, rate=7),
    wild('MAP_KANTO_VICTORY_ROAD_2F', 'gKantoVictoryRoad_2F', CAVE, 67, rate=7),
    wild('MAP_KANTO_VICTORY_ROAD_3F', 'gKantoVictoryRoad_3F', CAVE, 68, rate=7),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_INDIGO_PLATEAU', 'map': 'MAP_KANTO_INDIGO_PLATEAU_EXTERIOR', 'x': 11, 'y': 7,
     'respawn_map': 'MAP_KANTO_INDIGO_PLATEAU_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_INDIGO_PLATEAU_POKEMON_CENTER_1F_NURSE'},
]
