# Kanto (postgame), tanda 11: Zona Safari, Islas Espuma, Mansión Pokémon, Central de Energía,
# Cueva Celeste y la Casa del Mar de BILL.
# Textos de carteles, diarios y entrenadores: los oficiales de RojoFuego en español (pokefirered, rama pret_europe).
# Los legendarios (ARTICUNO, ZAPDOS, MEWTWO) los pone tools/legendarios/generar.py; aquí solo van como extra_objects.
import os
from kanto_maps import simple
from kanto_zona3 import wild
from kanto_zona6 import surf

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def leg(esp, x, y, elev):
    return {'graphics_id': f'OBJ_EVENT_GFX_SPECIES({esp})', 'x': x, 'y': y, 'elevation': elev,
            'script': f'Leg_EventScript_{esp.capitalize()}', 'flag': f'FLAG_HIDE_LEG_{esp}'}


# ------------------------------------------------------------------ interruptores de la Mansión
# Copia de data/scripts/pokemon_mansion.inc (solo se compila en FRLG) con etiquetas y flag propios.
def _mansion_switch():
    s = open(os.path.join(R, 'data/scripts/pokemon_mansion.inc')).read()
    s = s.replace('PokemonMansion_EventScript_', 'KantoMansion_EventScript_')
    s = s.replace('PokemonMansion_Text_', 'KantoMansion_Text_')
    s = s.replace('FLAG_POKEMON_MANSION_SWITCH_STATE', 'FLAG_KANTO_MANSION_SWITCH')
    return s + '\n'


MANSION_SWITCH = _mansion_switch()
MANSION_TEXTS = {
    'KantoMansion_Text_PressSecretSwitch': 'Un botón secreto.|¿Lo pulso?',
    'KantoMansion_Text_WhoWouldnt': '¿Y quién no lo haría?',
    'KantoMansion_Text_NotQuiteYet': '¡Todavía no!',
}


def mansion(planta, n):
    """Estatua con interruptor y script de carga que respeta el estado del interruptor."""
    nombre = f'KantoPokemonMansion_{planta}'
    estatua = f'{nombre}_EventScript_Statue'
    ms = f'\tmap_script MAP_SCRIPT_ON_LOAD, {nombre}_OnLoad\n'
    sc = f'''{nombre}_OnLoad::
	call_if_set FLAG_KANTO_MANSION_SWITCH, KantoMansion_EventScript_PressSwitch_{planta}
	end

{estatua}::
	lockall
	setvar VAR_0x8004, {n}
	call KantoMansion_EventScript_SecretSwitch
	playse SE_UNLOCK
	special DrawWholeMapView
	waitse
	releaseall
	end
'''
    return estatua, ms, sc


M1_STATUE, M1_MS, M1_SC = mansion('1F', 0)
M2_STATUE, M2_MS, M2_SC = mansion('2F', 1)
M3_STATUE, M3_MS, M3_SC = mansion('3F', 2)
MB_STATUE, MB_MS, MB_SC = mansion('B1F', 3)

# ------------------------------------------------------------------ regalos
BILL = 'KantoRoute25_SeaCottage_EventScript_Bill'
BILL_SCRIPTS = f'''{BILL}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_EEVEE, {BILL}After
	msgbox KantoRoute25_SeaCottage_Text_BillHello, MSGBOX_DEFAULT
	givemon SPECIES_EEVEE, 50
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, {BILL}NoRoom
	playfanfare MUS_OBTAIN_ITEM
	message KantoRoute25_SeaCottage_Text_ReceivedEevee
	waitmessage
	waitfanfare
	setflag FLAG_KANTO_RECEIVED_EEVEE
	msgbox KantoRoute25_SeaCottage_Text_BillEevee, MSGBOX_DEFAULT
	release
	end

{BILL}NoRoom::
	msgbox KantoRoute25_SeaCottage_Text_BillNoRoom, MSGBOX_DEFAULT
	release
	end

{BILL}After::
	msgbox KantoRoute25_SeaCottage_Text_BillAfter, MSGBOX_DEFAULT
	release
	end
'''

SECRET = 'KantoSafariZone_SecretHouse_EventScript_Attendant'
SECRET_SCRIPTS = f'''{SECRET}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LOPUNNITE, {SECRET}After
	msgbox KantoSafariZone_SecretHouse_Text_Congrats, MSGBOX_DEFAULT
	giveitem ITEM_LOPUNNITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_LOPUNNITE
	msgbox KantoSafariZone_SecretHouse_Text_After, MSGBOX_DEFAULT
	release
	end

{SECRET}After::
	msgbox KantoSafariZone_SecretHouse_Text_After, MSGBOX_DEFAULT
	release
	end
'''

MAPS = {
# ------------------------------------------------------------------ ISLAS ESPUMA
# Las corrientes de B3F y B4F se dan por detenidas (layout *_CURRENT_STOPPED de FRLG): sin el puzle de rocas.
'KantoSeafoamIslands_1F': dict(src='SeafoamIslands_1F_Frlg', objects={2: ('item', 'ITEM_ICE_HEAL')}),
'KantoSeafoamIslands_B1F': dict(src='SeafoamIslands_B1F_Frlg', objects={2: ('item', 'ITEM_WATER_STONE'), 3: ('item', 'ITEM_REVIVE')}),
'KantoSeafoamIslands_B2F': dict(src='SeafoamIslands_B2F_Frlg', objects={2: ('item', 'ITEM_BIG_PEARL')}),
'KantoSeafoamIslands_B3F': dict(src='SeafoamIslands_B3F_Frlg', layout='LAYOUT_SEAFOAM_ISLANDS_B3F_CURRENT_STOPPED', objects={}),
'KantoSeafoamIslands_B4F': dict(
    src='SeafoamIslands_B4F_Frlg', layout='LAYOUT_SEAFOAM_ISLANDS_B4F_CURRENT_STOPPED',
    objects={3: ('item', 'ITEM_BLASTOISINITE')},
    extra_objects=[leg('ARTICUNO', 9, 2, 4)],
),
# ------------------------------------------------------------------ CENTRAL DE ENERGÍA
'KantoPowerPlant': dict(
    src='PowerPlant_Frlg',
    objects={0: ('item', 'ITEM_MAX_POTION'), 1: ('item', 'ITEM_TM_PROTECT'), 2: ('item', 'ITEM_TM_THUNDER'),
             3: ('item', 'ITEM_THUNDER_STONE'), 4: ('item', 'ITEM_ELIXIR')},
    extra_objects=[leg('ZAPDOS', 5, 11, 3)],
),
# ------------------------------------------------------------------ CUEVA CELESTE
'KantoCeruleanCave_1F': dict(src='CeruleanCave_1F_Frlg', objects={0: ('item', 'ITEM_NUGGET'), 1: ('item', 'ITEM_FULL_RESTORE'), 2: ('item', 'ITEM_MAX_ELIXIR')}),
'KantoCeruleanCave_2F': dict(src='CeruleanCave_2F_Frlg', objects={0: ('item', 'ITEM_PP_UP'), 1: ('item', 'ITEM_ULTRA_BALL'), 2: ('item', 'ITEM_FULL_RESTORE')}),
'KantoCeruleanCave_B1F': dict(
    src='CeruleanCave_B1F_Frlg',
    objects={0: ('item', 'ITEM_MEWTWONITE_X'), 1: ('item', 'ITEM_MEWTWONITE_Y')},
    extra_objects=[leg('MEWTWO', 7, 12, 3)],
),
# ------------------------------------------------------------------ CASA DEL MAR (BILL)
'KantoRoute25_SeaCottage': dict(
    src='Route25_SeaCottage_Frlg',
    objects={0: ('script', BILL)},
    signs={0: '¡En el monitor del PC aparece el TELETRANSPORTE!'},
    extra_scripts=BILL_SCRIPTS,
    _flags=['FLAG_KANTO_RECEIVED_EEVEE'],
    texts={
        'KantoRoute25_SeaCottage_Text_BillHello': '¡Hola! Soy BILL, el que inventó el sistema de almacenamiento de POKéMON.|Así que tú eres el CAMPEÓN de HOENN…|¡Uso tu caja del PC todos los días sin saber de quién era!|Toma, uno de mis EEVEE. Seguro que contigo será muy feliz.',
        'KantoRoute25_SeaCottage_Text_ReceivedEevee': '¡{PLAYER} ha recibido un EEVEE!',
        'KantoRoute25_SeaCottage_Text_BillEevee': 'EEVEE puede evolucionar de muchas formas distintas.|¡Ve probando piedras y amistad, a ver qué sale!',
        'KantoRoute25_SeaCottage_Text_BillNoRoom': 'Vaya, no te cabe ni un POKéMON más. Deja alguno en el PC y vuelve.',
        'KantoRoute25_SeaCottage_Text_BillAfter': 'BILL: Si se te llena el equipo, ¡ya sabes dónde está el PC!',
    },
),
# ------------------------------------------------------------------ MANSIÓN POKéMON
'KantoPokemonMansion_1F': dict(
    src='PokemonMansion_1F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_TED', '¿Y tú quién eres? Aquí no debería haber nadie.', '¡Auh!', '¿Una llave? ¡Ni idea de lo que me estás hablando!'),
        1: ('item', 'ITEM_CARBOS'), 2: ('item', 'ITEM_ESCAPE_ROPE'), 3: ('item', 'ITEM_PROTEIN'),
        4: ('trainer', 'TRAINER_KANTO_JOHNSON', '¡Aaaaaaaaaah! ¡Qué susto! ¡Pensaba que eras un fantasma!', '¡Uf, no hay forma de que gane!', 'Yo estaba aquí tranquilamente curioseando un poco, pero creo que voy a irme.|Tengo un poco de miedo.'),
    },
    signs={0: ('script', M1_STATUE)},
    map_scripts=M1_MS, extra_scripts=M1_SC + MANSION_SWITCH, texts=MANSION_TEXTS,
    _flags=['FLAG_KANTO_MANSION_SWITCH'],
),
'KantoPokemonMansion_2F': dict(
    src='PokemonMansion_2F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_ARNIE', '¡No sé salir! ¡Este viejo lugar es un enorme laberinto!', '¡Oh, no! ¡Mi botín!', '¡Los botones abren y cierran alternativamente los grupos de puertas!'),
        1: ('item', 'ITEM_CALCIUM'), 2: ('item', 'ITEM_ZINC'), 3: ('item', 'ITEM_HP_UP'),
    },
    signs={0: ('script', M2_STATUE), 1: 'Diario: 10 de julio. Hemos llamado a este nuevo POKéMON, MEW.',
           2: 'Diario: 5 de julio. Guyana, Suramérica.|Un nuevo tipo de POKéMON fue descubierto en el interior de la selva.'},
    map_scripts=M2_MS, extra_scripts=M2_SC,
),
'KantoPokemonMansion_3F': dict(
    src='PokemonMansion_3F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_SIMON', 'Este lugar es… ¡Gigantesco!', '¡Ayah!', 'Me pregunto adónde habrá ido mi compañero.'),
        1: ('trainer', 'TRAINER_KANTO_BRAYDON', 'Mi maestro vivió aquí hace tiempo.', '¡Uau! ¡Impresionante!', '¿No sabes por dónde ir? ¡Tírate por ahí!'),
        2: ('item', 'ITEM_MAX_POTION'), 3: ('item', 'ITEM_IRON'),
    },
    signs={0: 'Diario: 6 de febrero. MEW dio a luz.|Llamamos al pequeño: MEWTWO.', 1: ('script', M3_STATUE)},
    map_scripts=M3_MS, extra_scripts=M3_SC,
),
'KantoPokemonMansion_B1F': dict(
    src='PokemonMansion_B1F_Frlg',
    objects={
        0: ('item', 'ITEM_TM_SOLAR_BEAM'),
        1: ('trainer', 'TRAINER_KANTO_LEWIS', '¡Oh, oh! ¿Dónde estoy ahora?', '¡Vaya!', 'Puedes recoger cosas del suelo.'),
        2: ('trainer', 'TRAINER_KANTO_IVAN', 'Este lugar es ideal para un laboratorio.', '¿Era esto lo que querías?', '¡Me encanta este sitio! ¡Es muy apropiado para mis estudios!'),
        3: ('item', 'ITEM_TM_BLIZZARD'), 4: ('item', 'ITEM_FULL_RESTORE'), 5: ('item', 'ITEM_RARE_CANDY'),
    },
    signs={0: 'Diario: 1 de septiembre. MEWTWO es demasiado poderoso.|No hemos sabido contener sus malos instintos.',
           1: ('script', MB_STATUE), 2: ('script', MB_STATUE)},
    map_scripts=MB_MS, extra_scripts=MB_SC,
),
# ------------------------------------------------------------------ ZONA SAFARI
# Sin modo Safari (sus derrotas devolverían al jugador a HOENN): entrada libre y combates normales.
'KantoFuchsiaCity_SafariZone_Entrance': dict(
    src='FuchsiaCity_SafariZone_Entrance_Frlg',
    objects={
        0: ('npc', '¡Bienvenido a la ZONA SAFARI!|Para el CAMPEÓN de HOENN la entrada es gratis. ¡Pasa, pasa!'),
        1: ('npc', 'Ahora la ZONA SAFARI funciona como un parque natural.|Puedes combatir y capturar con tus propias POKé BALLS.|¡Y si llegas a la CASA SECRETA, te espera un premio!'),
    },
),
'KantoFuchsiaCity_SafariZone_Office': dict(
    src='FuchsiaCity_SafariZone_Office_Frlg',
    objects={
        0: ('npc', '¡SLOWPOKE sabe mucho sobre los POKéMON!|¡Tiene hasta varios fósiles de POKéMON raros y extintos!'),
        1: ('npc', 'SLOWPOKE vino, pero no conseguí entenderle nada.|Creo que no sabe articular bien.'),
        2: ('npc', 'Al GUARDA le pusimos de mote: SLOWPOKE.|¡Se parecen un montón; todo el día sin hacer nada!'),
        3: ('npc', 'SLOWPOKE ha organizado un concurso.|Intenta llegar al último rincón de la ZONA del SAFARI.|Si lo consigues, ganarás un premio realmente útil.'),
    },
),
'KantoSafariZone_Center': dict(src='SafariZone_Center_Frlg', objects={0: ('item', 'ITEM_NUGGET')},
                               signs={0: 'CASA DE REPOSO', 3: 'ZONA CENTRAL'}),
'KantoSafariZone_East': dict(
    src='SafariZone_East_Frlg',
    objects={0: ('item', 'ITEM_MAX_POTION'), 1: ('item', 'ITEM_FULL_RESTORE'), 2: ('item', 'ITEM_TM_SUNNY_DAY'), 3: ('item', 'ITEM_LEAF_STONE')},
    signs={0: 'ZONA 1 OESTE: ZONA CENTRAL', 1: 'CASA DE REPOSO'},
),
'KantoSafariZone_North': dict(
    src='SafariZone_North_Frlg',
    objects={0: ('item', 'ITEM_PROTEIN'), 1: ('item', 'ITEM_TM_STEEL_WING'), 2: ('item', 'ITEM_QUICK_CLAW')},
    signs={0: 'PISTAS ENTRENADOR|¡La CASA SECRETA sigue estando justo delante!', 1: 'ZONA 2',
           2: 'PISTAS ENTRENADOR|¡Los POKéMON se ocultan entre la alta hierba!|Zigzaguea por zonas de hierba para que salgan.',
           3: 'PISTAS ENTRENADOR|¡Encuentra la CASA SECRETA y ganarás un premio!', 4: 'CASA DE REPOSO'},
),
'KantoSafariZone_West': dict(
    src='SafariZone_West_Frlg',
    objects={0: ('item', 'ITEM_RARE_CANDY'), 1: ('item', 'ITEM_TM_DOUBLE_TEAM'), 2: ('item', 'ITEM_MAX_POTION'), 3: ('item', 'ITEM_MAX_REVIVE')},
    signs={1: 'PISTAS ENTRENADOR|¡Operación Exploración de la zona! ¡La búsqueda de la CASA SECRETA!',
           2: 'ZONA 3 ESTE: ZONA CENTRAL', 3: 'CASA DE REPOSO'},
),
'KantoSafariZone_SecretHouse': dict(
    src='SafariZone_SecretHouse_Frlg',
    objects={0: ('script', SECRET)},
    extra_scripts=SECRET_SCRIPTS,
    _flags=['FLAG_KANTO_RECEIVED_LOPUNNITE'],
    texts={
        'KantoSafariZone_SecretHouse_Text_Congrats': '¡Ah! ¡Por fin!|¡Eres la primera persona que llega a la CASA SECRETA desde que reabrimos!|¡Enhorabuena! ¡Has ganado!',
        'KantoSafariZone_SecretHouse_Text_After': 'Es una LOPUNNITA. Con ella, LOPUNNY puede megaevolucionar.|Los BUNEARY viven en la ZONA SAFARI. ¡Captura uno y críalo bien!',
    },
),
'KantoSafariZone_Center_RestHouse': dict(
    src='SafariZone_Center_RestHouse_Frlg',
    objects={0: ('npc', '¡Estoy atrapando POKéMON para llevarlos a casa como regalos!'),
             1: ('npc', 'SARA: ¿Adónde fue mi amigo ENRIQUE?')},
),
'KantoSafariZone_East_RestHouse': dict(
    src='SafariZone_East_RestHouse_Frlg',
    objects={0: ('npc', '¿Cuántos has capturado? ¡Yo estoy agotado de tanto trabajar!'),
             1: ('npc', '¡Capturé un CHANSEY!|¡Y por eso todos mis esfuerzos han merecido la pena!'),
             2: ('npc', '¡Ufff! ¡Estoy agotado de tanta diversión!')},
),
'KantoSafariZone_North_RestHouse': dict(
    src='SafariZone_North_RestHouse_Frlg',
    objects={0: ('npc', '¡Mi EEVEE evolucionó y se transformó en un FLAREON!|¡Pero el EEVEE de un amigo se transformó en un VAPOREON! ¿Por qué?'),
             1: ('npc', 'Puedes quedarte con cualquier objeto encontrado en esta zona.'),
             2: ('npc', 'Dirígete al ZONA más profunda del SAFARI. ¡Ganarás un premio!')},
),
'KantoSafariZone_West_RestHouse': dict(
    src='SafariZone_West_RestHouse_Frlg',
    objects={0: ('npc', 'Antes aquí se capturaba con BALL SAFARI, tirando PIEDRAS y CEBO.|Ahora puedes combatir con tus POKéMON. ¡Mucho mejor!'),
             1: ('npc', 'Dicen que en la ZONA SAFARI viven BUNEARY.|No son de KANTO… ¿Quién los habrá traído?'),
             2: ('npc', 'Caminé mucho, pero no he visto a los POKéMON que quería.')},
),
}

TRAINERS = [
    simple('TRAINER_KANTO_TED', 'TICO', 'Scientist Frlg', 'Scientist Frlg', 64, ['Magnezone', 'Electrode', 'Porygon-Z'], music='Suspicious'),
    simple('TRAINER_KANTO_JOHNSON', 'FLAVIO', 'Youngster', 'Youngster Frlg', 64, ['Haunter', 'Mismagius', 'Dusknoir']),
    simple('TRAINER_KANTO_ARNIE', 'AMADEO', 'Burglar Frlg', 'Burglar Frlg', 65, ['Arcanine', 'Ninetales', 'Magmortar'], music='Suspicious'),
    simple('TRAINER_KANTO_SIMON', 'SIMÓN', 'Burglar Frlg', 'Burglar Frlg', 65, ['Rapidash', 'Houndoom', 'Flareon'], music='Suspicious'),
    simple('TRAINER_KANTO_BRAYDON', 'ARTURO', 'Scientist Frlg', 'Scientist Frlg', 66, ['Weezing', 'Muk', 'Ditto', 'Rotom-Wash'], music='Suspicious'),
    simple('TRAINER_KANTO_LEWIS', 'LAUREN', 'Burglar Frlg', 'Burglar Frlg', 66, ['Camerupt', 'Torkoal', 'Typhlosion'], music='Suspicious'),
    simple('TRAINER_KANTO_IVAN', 'IVÁN', 'Scientist Frlg', 'Scientist Frlg', 67, ['Magnezone', 'Weezing-Galar', 'Porygon2', 'Klinklang'], music='Suspicious'),
]

SEAFOAM = ['SEEL', 'DEWGONG', 'SLOWPOKE', 'SLOWBRO', 'SHELLDER', 'CLOYSTER', 'GOLBAT', 'CROBAT', 'GOLDUCK', 'JYNX', 'SNEASEL', 'WEAVILE']
SEAFOAM_SEA = ['TENTACRUEL', 'SEEL', 'DEWGONG', 'SLOWBRO', 'LAPRAS']
POWER = ['VOLTORB', 'ELECTRODE', 'MAGNEMITE', 'MAGNETON', 'PIKACHU', 'RAICHU', 'ELECTABUZZ', 'ELECTRODE', 'MAGNEZONE', 'ROTOM', 'ELECTIVIRE', 'RAICHU_ALOLA']
CERULEAN = ['GOLBAT', 'PARASECT', 'KADABRA', 'MAGNETON', 'ELECTRODE', 'DITTO', 'WOBBUFFET', 'RHYDON', 'CHANSEY', 'ALAKAZAM', 'CROBAT', 'RHYPERIOR']
MANSION = ['KOFFING', 'WEEZING', 'GRIMER', 'MUK', 'PONYTA', 'RAPIDASH', 'VULPIX', 'NINETALES', 'GROWLITHE', 'MAGMAR', 'DITTO', 'MAGMORTAR']
SAFARI = {
    'Center': ['NIDORAN_F', 'NIDORINA', 'NIDORAN_M', 'NIDORINO', 'EXEGGCUTE', 'RHYHORN', 'VENONAT', 'PARASECT', 'BUNEARY', 'KANGASKHAN', 'SCYTHER', 'CHANSEY'],
    'East': ['NIDORINA', 'NIDORINO', 'EXEGGCUTE', 'PARASECT', 'VENOMOTH', 'DODRIO', 'BUNEARY', 'LOPUNNY', 'KANGASKHAN', 'PINSIR', 'CHANSEY', 'TAUROS'],
    'North': ['RHYHORN', 'RHYDON', 'NIDOQUEEN', 'NIDOKING', 'EXEGGUTOR', 'VENOMOTH', 'TAUROS', 'SCYTHER', 'PINSIR', 'KANGASKHAN', 'CHANSEY', 'LOPUNNY'],
    'West': ['TAUROS', 'DODRIO', 'NIDOQUEEN', 'NIDOKING', 'EXEGGUTOR', 'BUNEARY', 'KANGASKHAN', 'SCYTHER', 'PINSIR', 'CHANSEY', 'TANGELA', 'TANGROWTH'],
}


def con_agua(land, water):
    land = dict(land); land['water_mons'] = water['water_mons']; return land


WILD = [
    wild('MAP_KANTO_SEAFOAM_ISLANDS_1F', 'gKantoSeafoamIslands_1F', SEAFOAM, 62, rate=7),
    wild('MAP_KANTO_SEAFOAM_ISLANDS_B1F', 'gKantoSeafoamIslands_B1F', SEAFOAM, 63, rate=7),
    wild('MAP_KANTO_SEAFOAM_ISLANDS_B2F', 'gKantoSeafoamIslands_B2F', SEAFOAM, 64, rate=7),
    con_agua(wild('MAP_KANTO_SEAFOAM_ISLANDS_B3F', 'gKantoSeafoamIslands_B3F', SEAFOAM, 65, rate=7),
             surf('', '', SEAFOAM_SEA, 64)),
    con_agua(wild('MAP_KANTO_SEAFOAM_ISLANDS_B4F', 'gKantoSeafoamIslands_B4F', SEAFOAM, 66, rate=7),
             surf('', '', SEAFOAM_SEA, 65)),
    wild('MAP_KANTO_POWER_PLANT', 'gKantoPowerPlant', POWER, 62, rate=10),
    wild('MAP_KANTO_CERULEAN_CAVE_1F', 'gKantoCeruleanCave_1F', CERULEAN, 68, rate=10),
    wild('MAP_KANTO_CERULEAN_CAVE_2F', 'gKantoCeruleanCave_2F', CERULEAN, 70, rate=10),
    wild('MAP_KANTO_CERULEAN_CAVE_B1F', 'gKantoCeruleanCave_B1F', CERULEAN, 72, rate=10),
    wild('MAP_KANTO_POKEMON_MANSION_1F', 'gKantoPokemonMansion_1F', MANSION, 62, rate=10),
    wild('MAP_KANTO_POKEMON_MANSION_2F', 'gKantoPokemonMansion_2F', MANSION, 63, rate=10),
    wild('MAP_KANTO_POKEMON_MANSION_3F', 'gKantoPokemonMansion_3F', MANSION, 64, rate=10),
    wild('MAP_KANTO_POKEMON_MANSION_B1F', 'gKantoPokemonMansion_B1F', MANSION, 65, rate=10),
] + [wild(f'MAP_KANTO_SAFARI_ZONE_{k.upper()}', f'gKantoSafariZone_{k}', v, 60 + i, rate=25) for i, (k, v) in enumerate(SAFARI.items())]

HEAL = []
