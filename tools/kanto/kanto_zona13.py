# Kanto (postgame), tanda 13: ISLAS SETE 1-3 (ISLA PRIMA, ISLA SECUNDA, ISLA TERA), MONTE ASCUAS y el SURCAMAR.
# Textos: los oficiales de RojoFuego en español (pokefirered, rama pret_europe), adaptados al postgame:
# sin la historia de BILL/CELIO, el RUBÍ ni los MOTORISTAS (que aquí se quedan a pelear).
from kanto_maps import simple, PC_MAP_SCRIPTS
from kanto_zona3 import wild, pc
from kanto_zona6 import surf

# ------------------------------------------------------------------ SURCAMAR (ferri entre CARMÍN y las islas)
# VAR_0x8004 = puerto de salida, VAR_0x8006 = destino (constantes de constants/seagallop.h).
# El menú paginado es el de RojoFuego (DrawSeagallopDestinationMenu). src/seagallop.c lleva a los
# mapas de Kanto cuando el juego no es RojoFuego/VerdeHoja.
PUERTOS = [('Vermilion', 'SEAGALLOP_VERMILION_CITY'), ('One', 'SEAGALLOP_ONE_ISLAND'), ('Two', 'SEAGALLOP_TWO_ISLAND'),
           ('Three', 'SEAGALLOP_THREE_ISLAND'), ('Four', 'SEAGALLOP_FOUR_ISLAND'), ('Five', 'SEAGALLOP_FIVE_ISLAND'),
           ('Six', 'SEAGALLOP_SIX_ISLAND'), ('Seven', 'SEAGALLOP_SEVEN_ISLAND')]
ULTIMO_PUERTO = 'SEAGALLOP_SEVEN_ISLAND'  # todas las islas convertidas: el marinero zarpa a cualquier puerto

FERRY_S = ''.join(f'''KantoSeagallop_EventScript_From{n}::
	lock
	faceplayer
	setvar VAR_0x8004, {c}
	goto KantoSeagallop_EventScript_Ask
	end
''' for n, c in PUERTOS) + f'''KantoSeagallop_EventScript_Ask::
	message KantoSeagallop_Text_Where
	waitmessage
KantoSeagallop_EventScript_Page1::
	setvar VAR_0x8005, 0
	special DrawSeagallopDestinationMenu
	waitstate
	goto KantoSeagallop_EventScript_Chosen
	end

KantoSeagallop_EventScript_Page2::
	setvar VAR_0x8005, 1
	special DrawSeagallopDestinationMenu
	waitstate
	goto KantoSeagallop_EventScript_Chosen
	end

KantoSeagallop_EventScript_Chosen::
	specialvar VAR_0x8006, GetSelectedSeagallopDestination
	goto_if_eq VAR_0x8006, MULTI_B_PRESSED, KantoSeagallop_EventScript_Cancel
	goto_if_ne VAR_0x8006, SEAGALLOP_MORE, KantoSeagallop_EventScript_CheckDest
	goto_if_eq VAR_0x8005, 0, KantoSeagallop_EventScript_Page2
	goto KantoSeagallop_EventScript_Page1
	end

KantoSeagallop_EventScript_CheckDest::
	goto_if_gt VAR_0x8006, {ULTIMO_PUERTO}, KantoSeagallop_EventScript_NotYet
KantoSeagallop_EventScript_Sail::
	specialvar VAR_RESULT, GetSeagallopNumber
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox KantoSeagallop_Text_AllAboard, MSGBOX_DEFAULT
	closemessage
	delay 20
	fadescreen FADE_TO_BLACK
	special DoSeagallopFerryScene
	waitstate
	end

KantoSeagallop_EventScript_NotYet::
	msgbox KantoSeagallop_Text_NotYet, MSGBOX_DEFAULT
	release
	end

KantoSeagallop_EventScript_Cancel::
	msgbox KantoSeagallop_Text_Cancel, MSGBOX_DEFAULT
	release
	end
'''
FERRY_T = {
    'KantoSeagallop_Text_Where': '¡Hola, caracola! ¿Adónde vamos?',
    'KantoSeagallop_Text_AllAboard': '¡Muy bien!|¡Todos a bordo del SURCAMAR VELOCE {STR_VAR_1}!',
    'KantoSeagallop_Text_NotYet': 'Lo siento, a esa isla no zarpamos por ahora.|Hay corrientes muy fuertes. ¡Prueba más adelante!',
    'KantoSeagallop_Text_Cancel': '¡Cuando quieras zarpar, aquí estaré!',
}

# ------------------------------------------------------------------ TUTOR de MOVIMIENTOS (ISLA SECUNDA): gratis en el postgame
TUTOR = 'KantoTwoIsland_House_EventScript_MoveManiac'
TUTOR_S = f'''{TUTOR}::
	lockall
	faceplayer
	msgbox KantoTwoIsland_House_Text_Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {TUTOR}Bye
{TUTOR}ChooseMon::
	msgbox KantoTwoIsland_House_Text_WhichMon, MSGBOX_DEFAULT
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, {TUTOR}Bye
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, {TUTOR}Egg
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, {TUTOR}NoMove
	msgbox KantoTwoIsland_House_Text_WhichMove, MSGBOX_DEFAULT
	special TeachMoveRelearnerMove
	goto_if_eq VAR_RESULT, FALSE, {TUTOR}ChooseMon
	goto {TUTOR}Bye
	end

{TUTOR}Egg::
	msgbox KantoTwoIsland_House_Text_Egg, MSGBOX_DEFAULT
	goto {TUTOR}ChooseMon
	end

{TUTOR}NoMove::
	msgbox KantoTwoIsland_House_Text_NoMove, MSGBOX_DEFAULT
	goto {TUTOR}ChooseMon
	end

{TUTOR}Bye::
	msgbox KantoTwoIsland_House_Text_Bye, MSGBOX_DEFAULT
	releaseall
	end
'''
TUTOR_T = {
    'KantoTwoIsland_House_Text_Intro': 'Soy el TUTOR de MOVIMIENTOS.|Me sé todos los movimientos que aprenden los POKéMON. Todos, toditos, todos. Y puedo enseñar.|A un CAMPEÓN no le cobro ni una SETA. ¿Quieres que le enseñe un movimiento a uno de tus POKéMON?',
    'KantoTwoIsland_House_Text_WhichMon': '¿A qué POKéMON le enseño un movimiento?',
    'KantoTwoIsland_House_Text_WhichMove': '¿Qué movimiento quieres que aprenda?',
    'KantoTwoIsland_House_Text_Egg': '¡Pero si es un HUEVO! No le puedo enseñar nada.',
    'KantoTwoIsland_House_Text_NoMove': 'No hay ningún movimiento que pueda enseñarle a ese POKéMON.',
    'KantoTwoIsland_House_Text_Bye': 'Vuelve cuando quieras. Me sé todos los movimientos.',
}

# ------------------------------------------------------------------ BALNEARIO ASCUAS: el anciano te deja descansar
SPA = 'KantoOneIsland_KindleRoad_EmberSpa_EventScript_Rest'
SPA_S = f'''{SPA}::
	lock
	faceplayer
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Rested, MSGBOX_DEFAULT
	release
	end
'''

ROCK = ('script', 'EventScript_RockSmash')
BOULDER = ('script', 'EventScript_StrengthBoulder')
CUT = ('cut', 'FLAG_TEMP_12')
SEAGALLOP_OBJ = ('script', '0x0')  # el barco amarrado: solo decorado

def harbor(src, script, extra=''):
    return dict(src=src, objects={0: SEAGALLOP_OBJ, 1: ('script', script)}, extra_scripts=extra)

def pc1f(name, src, heal, npcs):
    objs = {0: ('nurse',)}
    objs.update(npcs)
    return dict(src=src, objects=objs, **pc(name, heal))

MAPS = {
# ================================================================ ISLA PRIMA
'KantoOneIsland': dict(
    src='OneIsland_Frlg',
    objects={1: ('npc', 'La verdad es que esta isla está plantada en medio de la nada, pero bueno...|Menos mal que tenemos a un chicarrón hecho y derecho como CELIO.|Dicen que ahora su red llega hasta HOENN. ¡Quién lo iba a decir!'),
             2: ('npc', '¿Qué? ¿Disfrutando del paisaje? El tiempo es fabuloso, ¿eh?')},
    signs={0: 'ISLA PRIMA|Punto de encuentro para todos.', 1: 'CENTRO DE RED POKéMON|¡Un mundo POKéMON en conexión!'},
),
'KantoOneIsland_Harbor': dict(harbor('OneIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromOne', FERRY_S), texts=FERRY_T),
'KantoOneIsland_House1': dict(
    src='OneIsland_House1_Frlg',
    objects={0: ('npc', 'Cuando hace buen día, salgo a contemplar el volcán.|Es lo que hago siempre.'),
             1: ('npc', 'Mmm, no consigo acordarme... ¿Cuándo fue la última vez que entró en erupción el MT. ASCUAS?')},
),
'KantoOneIsland_House2': dict(
    src='OneIsland_House2_Frlg',
    objects={0: ('npc', 'La gente joven siempre quiere irse a las grandes ciudades.|¡Yo, desde luego, de aquí no me muevo!')},
),
'KantoOneIsland_PokemonCenter_1F': pc1f('KantoOneIsland_PokemonCenter_1F', 'OneIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_ONE_ISLAND', {
    2: ('npc', 'CELIO: ¡Hola! Soy CELIO, amigo de BILL.|Gracias a la MÁQUINA de REDES, los PC de las ISLAS SETE están en red con los de KANTO… ¡y ahora también con los de HOENN!'),
    3: ('npc', '¡Eh, tú no eres de aquí! ¿De dónde vienes?|¿HOENN?... ¡No me suena de nada!'),
    4: ('npc', 'En esta isla hay un volcán enorme.|Hace poco entró en erupción. Ahora sería buen momento para hacer escalada.'),
    5: ('npc', 'Ojalá pudiera intercambiar POKéMON con mi chico, que vive muy lejos de aquí...'),
}),
'KantoOneIsland_TreasureBeach': dict(
    src='OneIsland_TreasureBeach_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_AMARA', '¡Me encanta quedarme flotando y notar el movimiento de las olas!', '¡He perdido! ¡Eso ya no me gusta nada!', 'El mar tiene una temperatura increíble en esta zona.'),
             1: ('npc', 'Muchas veces la marea trae objetos de gran valor a la playa.|Por eso vengo con frecuencia a peinar la arena.')},
),
'KantoOneIsland_KindleRoad': dict(
    src='OneIsland_KindleRoad_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_MARIA', '¡Hace un día espléndido! ¡El tiempo ideal para luchar!', '¡Ayyyyyy!', '¡Bueno, por lo menos no me has quitado el maquillaje!'),
        1: ('trainer', 'TRAINER_KANTO_ABIGAIL', 'Me estoy empezando a quemar...', '¡Eres lo peor!', 'Me gusta la ropa que llevas. Igual me convendría ponerme algo...'),
        2: ('trainer', 'TRAINER_KANTO_FINN', 'Si lo miras desde aquí, parece que el MT. ASCUAS toca el cielo.', '¡Ufff, eres fuerte!', 'El cielo se puede observar muy bien en esta zona.'),
        3: ('trainer', 'TRAINER_KANTO_GARRETT', '¿Y he dejado de nadar para enfrentarme contigo?', '¡Oye, oye, realmente eres impresionante!', 'Te recomiendo que nades de vez en cuando y que no uses tanto SURF.'),
        4: ('trainer', 'TRAINER_KANTO_TOMMY', '¡Eh, un momento! ¡Acaba de picar uno enorme!', '¡Lo he vuelto a perder!', '¡No sólo he perdido, también me he quedado sin el ejemplar de antes!'),
        5: ('trainer', 'TRAINER_KANTO_SHARON', '¿Me echas una mano con mi entrenamiento?', 'Me has ganado por muy poco.', 'Está claro que sabes lo que haces. ¡Te admiro!'),
        6: ('trainer', 'TRAINER_KANTO_TANYA', 'No hay un solo día en el que no me entrene.', '¡Qué forma tan tonta de perder!', '¡A partir de ahora me entrenaré más!'),
        7: ('trainer', 'TRAINER_KANTO_SHEA', 'Cada mañana, antes de desayunar, rodeo a nado la isla.', 'Agggg... Agggg...', 'He perdido porque esta mañana corrí mucho y estoy cansado.'),
        8: ('trainer', 'TRAINER_KANTO_HUGH', 'Para luchar hay que ir vestido en condiciones, ¡y no como tú!', '¡¿Por qué?!', 'Hasta los profesionales de las artes marciales nos preocupamos de la moda últimamente.'),
        9: ('trainer', 'TRAINER_KANTO_BRYCE', 'Cuando se está al aire libre, todo sabe mucho mejor.', '¡Hala!', '¿Sabías que el agua de las zonas volcánicas es muy buena?'),
        10: ('trainer', 'TRAINER_KANTO_CLAIRE', 'La comida ha sido demasiado abundante. ¿Luchamos?', '¡Sí que he quemado calorías!', '¿Qué hago? ¡Otra vez tengo hambre!'),
        11: ('trainer', 'TRAINER_KANTO_MIK', 'FER: ¡Junto a PÍA no tengo miedo de nada!', 'FER: ¡Buaaaah, eres demasiado!', 'FER: ¿Cómo ha podido fallar nuestro equipo?'),
        12: ('trainer', 'TRAINER_KANTO_KIA', 'PÍA: ¡Mi hermano mayor y yo hacemos un equipo increíble!', 'PÍA: ¡No me lo puedo creer!', 'PÍA: ¿Cómo puede haber alguien mejor que mi hermano?'),
        **{i: ROCK for i in range(13, 26)},
        26: ('item', 'ITEM_ETHER'), 27: ('item', 'ITEM_MAX_REPEL'), 28: ('item', 'ITEM_CARBOS'),
    },
    signs={0: 'BALNEARIO ASCUAS|Enciende la llama que hay en ti.', 1: 'Éste es el CAMINO CANDENTE.|Conduce al MT. ASCUAS.'},
),
'KantoOneIsland_KindleRoad_EmberSpa': dict(
    src='OneIsland_KindleRoad_EmberSpa_Frlg',
    objects={
        0: ('script', SPA),
        1: ('npc', 'La mejor parte del baño viene cuando me salgo del agua.|No hay nada como tomar un buen plato de sopa de pescado caliente para conservar el calorcito. Mmm...'),
        2: ('npc', 'Tras un duro día de entrenamiento, no hay nada como un buen baño termal.|BRUNO, ejemplo al que sigo, viene al BALNEARIO cada vez que puede.|No sólo para recuperarse él, también lo hace por sus POKéMON.'),
        3: ('npc', '¿Has visto cómo tengo la piel? Suave y tersa como la de un bebé.|¡Las aguas termales me están dejando hecha una rosa!'),
        4: ('npc', 'Las aguas termales tienen una relación estrecha con los volcanes.|Yo fui quien montó el BALNEARIO ASCUAS hace unos años.|En enormes cantos que había, hice las piscinas termales picando la piedra con mis propias manos.'),
        5: ('npc', 'Dicen que los baños termales son terapéuticos.'),
    },
    extra_scripts=SPA_S,
    texts={'KantoOneIsland_KindleRoad_EmberSpa_Text_Rest': '¡Mmmmm! ¡Qué maravilla!|¡Ooooooooh! ¡Esto es vida! ¡Es de lo más reconfortante!|Quédate aquí un ratito y relájate. Qué agradable sentir el calor...',
           'KantoOneIsland_KindleRoad_EmberSpa_Text_Rested': '¡No me digas que no! Tus POKéMON han quedado como nuevos.'},
),
# ---------------------------------------------------------------- MONTE ASCUAS
'KantoMtEmber_Exterior': dict(
    src='MtEmber_Exterior_Frlg',
    objects={
        0: ('npc', '¡Hola, ENTRENADOR! Subo al MT. ASCUAS a enseñar EXPLOSIÓN a los POKéMON.|Pero en este volcán todo explota solo… ¡Mejor me lo pienso!'),
        3: ('trainer', 'TRAINER_KANTO_JOCELYN', 'He estado entrenándome para recuperar mi fuerza interior...|¡Y lo que sin duda he conseguido ha sido ponerme en forma!', 'Creo que he exagerado...', 'Luchando me recuerdas a mi antiguo noviete...'),
        4: ('trainer', 'TRAINER_KANTO_LOGAN', 'Se dice que un volcán está activo, cuando entra en erupción o está a punto.', 'Guau... ¡qué pasada! ¡Me ha entrado un calor!', 'Dicen que hay unos 1.500 volcanes activos en todo el mundo.|Cada vez que lo pienso, ¡me entra una cosa!'),
        5: ('trainer', 'TRAINER_KANTO_BETH', '¿Sabes cómo se forman las cuevas en el interior de los volcanes?', '¡Aaaah! ¡Eres increíble!', 'Cuando la lava de la superficie se solidifica, aún puede quedar magma por salir.|Y son los conductos que abre en su camino al exterior, los que pasan a ser las cuevas.'),
        6: ROCK, 7: ROCK, 8: BOULDER, 9: BOULDER, 10: BOULDER, 11: ROCK, 12: ROCK, 13: BOULDER, 14: BOULDER, 15: ROCK, 16: ROCK,
        17: ('item', 'ITEM_ULTRA_BALL'), 18: ('item', 'ITEM_FIRE_STONE'), 19: ('item', 'ITEM_DIRE_HIT'),
    },
),
'KantoMtEmber_RubyPath_1F': dict(src='MtEmber_RubyPath_1F_Frlg', objects={i: ROCK for i in range(5)}),
'KantoMtEmber_RubyPath_B1F': dict(src='MtEmber_RubyPath_B1F_Frlg', objects={i: ROCK for i in range(4)}),
'KantoMtEmber_RubyPath_B1F_Stairs': dict(src='MtEmber_RubyPath_B1F_Stairs_Frlg', objects={0: ROCK}),
'KantoMtEmber_RubyPath_B2F': dict(src='MtEmber_RubyPath_B2F_Frlg', objects={0: BOULDER, 1: BOULDER, 2: BOULDER, 3: ROCK, 4: ROCK, 5: ROCK, 6: ROCK}),
'KantoMtEmber_RubyPath_B2F_Stairs': dict(src='MtEmber_RubyPath_B2F_Stairs_Frlg', objects={0: ROCK, 1: ROCK}),
'KantoMtEmber_RubyPath_B3F': dict(src='MtEmber_RubyPath_B3F_Frlg', objects={0: BOULDER, 1: BOULDER, 2: BOULDER, **{i: ROCK for i in range(3, 9)}, 9: BOULDER}),
'KantoMtEmber_RubyPath_B4F': dict(src='MtEmber_RubyPath_B4F_Frlg', objects={}),
'KantoMtEmber_RubyPath_B5F': dict(src='MtEmber_RubyPath_B5F_Frlg', objects={}),
'KantoMtEmber_SummitPath_1F': dict(src='MtEmber_SummitPath_1F_Frlg', objects={}),
'KantoMtEmber_SummitPath_2F': dict(src='MtEmber_SummitPath_2F_Frlg', objects={i: ROCK for i in range(9)}),
'KantoMtEmber_SummitPath_3F': dict(src='MtEmber_SummitPath_3F_Frlg', objects={}),
'KantoMtEmber_Summit': dict(
    src='MtEmber_Summit_Frlg', objects={1: BOULDER, 2: BOULDER, 3: BOULDER, 4: BOULDER},
    extra_objects=[{'graphics_id': 'OBJ_EVENT_GFX_SPECIES(HEATRAN)', 'x': 9, 'y': 6, 'elevation': 3, 'script': 'Leg_EventScript_Heatran', 'flag': 'FLAG_HIDE_LEG_HEATRAN'}],
),
# ================================================================ ISLA SECUNDA
'KantoTwoIsland': dict(
    src='TwoIsland_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_TIMER_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_RARE_CANDY', 'ITEM_PP_UP']),
        1: ('npc', 'El hermano del tendero encontró trabajo en los RECREATIVOS.|Y pretende ahorrar dinero para comprar más artículos para la tienda.'),
        2: ('npc', 'Oye, oye, ¿sabes una cosa?|Hace poco, vino un ENTRENADOR a la ISLA.|Era uno de los miembros del ALTO MANDO. Se llamaba BRUNO.|Pero se fue decepcionado cuando vio que no quedaban bastones de caramelo superfuertes.'),
        3: ('npc', 'Ese tipo de ahí, vino de CIUDAD AZULONA para instalarse aquí.|Montó una tienda con su hermano pequeño.|Ahora vende objetos raros a los CAMPEONES como tú.'),
        4: ('npc', '¡El experto ENTRENADOR sabe comprar objetos raros!'),
        5: CUT,
        6: ('item', 'ITEM_REVIVE'),
        7: ('npc', '¡Boing! ¡Boing! ¿Has probado el juego de los saltos?|Los POKéMON que pueden participar... ¡Boing! ¡Boing!|¡Algunos dan saltos!|¡Y otros, dan saaaaaaaaaaaltos!|¿Lo sabías? ¡Boing! ¡Boing!'),
        8: ('npc', 'Hay una señora que vive en una casita en el cabo.|Es un poco desconcertante, ¡le tira los tejos a los POKéMON!'),
    },
    signs={0: 'ISLA SECUNDA|Isla ideal para dos.', 1: 'RECREATIVOS|¡Salta y atrapa!', 2: '¡PELIGRO! ¡FUERTES RÁPIDOS!|Queda terminantemente prohibido pescar y bañarse.'},
),
'KantoTwoIsland_Harbor': harbor('TwoIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromTwo'),
'KantoTwoIsland_House': dict(src='TwoIsland_House_Frlg', objects={0: ('script', TUTOR)}, extra_scripts=TUTOR_S, texts=TUTOR_T),
'KantoTwoIsland_JoyfulGameCorner': dict(
    src='TwoIsland_JoyfulGameCorner_Frlg',
    objects={0: ('npc', 'Mi hija PEDRITA está en casa, en ISLA TERA.|Desde que la ayudaste está muy contenta. ¡Gracias otra vez!'),
             2: ('npc', '¡Eh, eh!|¡Ede guay, tú hace aggo guay!'),
             3: ('npc', 'Lo siento. En este momento no se puede jugar a nada.|Estamos esperando máquinas nuevas de HOENN.')},
),
'KantoTwoIsland_PokemonCenter_1F': pc1f('KantoTwoIsland_PokemonCenter_1F', 'TwoIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_TWO_ISLAND', {
    1: ('npc', '¿Conoces ya los RECREATIVOS?|Lo suyo es ir al menos con un amigo. Si no, es un rollo.'),
    2: ('npc', 'ISLA SECUNDA tiene muy pocos habitantes.|En el mismo cabo vive una señora mayor.|Lleva allí ni se sabe...'),
}),
'KantoTwoIsland_CapeBrink': dict(src='TwoIsland_CapeBrink_Frlg', objects={}),
'KantoTwoIsland_CapeBrink_House': dict(
    src='TwoIsland_CapeBrink_House_Frlg',
    objects={0: ('npc', '¡Ay, qué POKéMON tan fuertes traes! Me tienes enamorada.|Antes enseñaba a los POKéMON iniciales sus movimientos más poderosos: ANUCATÁSTROFE, ANILLO ÍGNEO, HIDROCAÑÓN…|Hoy ya los saben de memoria. ¡Ay, cómo pasa el tiempo!')},
),
# ================================================================ ISLA TERA
'KantoThreeIsland': dict(
    src='ThreeIsland_Frlg',
    objects={
        0: ('npc', 'Tienes unos POKéMON espectaculares.|¡Ojalá echaras a esos MOTORISTAS de la isla!'),
        1: ('npc', 'Los MOTORISTAS dicen que la isla es suya.|¡Y su jefe, el de la cabeza rapada, es el peor!'),
        2: ('trainer', 'TRAINER_KANTO_GOON', 'Eh, eres muy valiente.|Vas a salir perdiendo, pero...', '¡¿Qué?!...|Pero ¿tú de dónde sales?', '¡Que no se te ocurra reírte!'),
        3: ('trainer', 'TRAINER_KANTO_GOON_2', 'Pero ¿tú no eres de KANTO?|¡Pues deberías estar de nuestro lado!', 'Bueno, ¡ya está bien!', 'Pero ¿a ti qué te pasa?|¡Ya te vale!'),
        4: ('trainer', 'TRAINER_KANTO_GOON_3', 'Le dijimos a nuestro jefe que viniera ¡y tú incordiando!|¡Eres un petardo!', 'Ufff...', 'Jefe, ¡no podemos dejar que nos saquen los colores!'),
        5: ('trainer', 'TRAINER_KANTO_PAXTON', 'He estado observándote y creo que te has pasado.|¿Pero tú, de parte de quién estás?|Ahora te las quieres ver conmigo, ¿no?', 'Mira, ya me tienes harto.|¡Nos piramos!', '¡Hala, que te lo pases bien en este petardo de isla!'),
        8: CUT,
        9: ('item', 'ITEM_ZINC'),
        10: ('npc', 'ISLA TERA es la isla más poblada de esta zona.|Vale que no sea la más animada, pero mejor así que tener a los salvajes de las motos por aquí.'),
        11: ('npc', 'Voy a entrenar a mi DODUO en el BOSQUE BAYA.|Cuando evolucione, participaré en algún juego en ISLA SECUNDA.'),
        12: ('npc', 'DODUO: ¡Dodu, odudodu!'),
    },
    signs={0: 'ISLA TERA|Isla familiar para familiares.'},
),
'KantoThreeIsland_Harbor': harbor('ThreeIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromThree'),
'KantoThreeIsland_House1': dict(
    src='ThreeIsland_House1_Frlg',
    objects={0: ('npc', 'PEDRITA: ¡Hola, {PLAYER}! ¡Iempre edes guay!|¡He hecho comidita pada ti, {PLAYER}!')},
    signs={0: 'Hay rocas raras y gemas.'},
),
'KantoThreeIsland_House2': dict(
    src='ThreeIsland_House2_Frlg',
    objects={0: ('npc', '¡Urrrrrrrrgggg!... ¡Fffwaaaaah!|¡Nada!... ¡No hay manera! ¡No consigo doblar la cuchara con la mente!|A ver si va a resultar que no tengo poderes psíquicos...'),
             1: ('npc', '¿Sabes algo de la LÍDER del GIMNASIO de AZAFRÁN?|Usa POKéMON del tipo PSÍQUICO, ¿no?|Yo la admiro, la verdad.|He oído que es guay y, además, muy mona.')},
),
'KantoThreeIsland_House3': dict(src='ThreeIsland_House3_Frlg', objects={0: ('npc', 'Me compré esta casa porque quería vivir en un sitio tranquilo.|Hoy, creo que voy a ir a pescar.')}),
'KantoThreeIsland_House4': dict(
    src='ThreeIsland_House4_Frlg',
    objects={0: ('npc', 'Que no se te ocurra ir nunca al BOSQUE BAYA sin compañía.|¡Está lleno de fantasmas!'),
             1: ('npc', '¡Mi padre me cuenta unas historias que no se las cree ni él! ¡Y no me deja salir a jugar!')},
),
'KantoThreeIsland_House5': dict(
    src='ThreeIsland_House5_Frlg',
    objects={0: ('npc', '¿Yo? No, yo no soy PEDRITA.|PEDRITA está en la casa del tejado rojo.|Se dedica a recoger BAYAS para hacer la comida.')},
),
'KantoThreeIsland_Mart': dict(
    src='ThreeIsland_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_NEST_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', '¿De verdad?|¿Seguro que el CENTRO COMERCIAL de AZULONA es mucho mayor que esta tienda?'),
        2: ('npc', 'A veces compro medicinas aquí.|Pero hay mucha gente que cura a los POKéMON con BAYAS del BOSQUE BAYA.|Hombre, yo lo entiendo; las BAYAS son gratis y nunca se acaban.'),
        3: ('npc', 'Los MOTORISTAS han estado a punto de destrozar la TIENDA POKéMON.|¡A ver si alguien les para los pies!'),
    },
),
'KantoThreeIsland_PokemonCenter_1F': pc1f('KantoThreeIsland_PokemonCenter_1F', 'ThreeIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_THREE_ISLAND', {
    1: ('npc', 'Eh, ¿te has enterado?|Ahora podemos estar en red con los PCs de KANTO.|¡No sé quién lo habrá organizado, pero me parece una idea estupenda!'),
    2: ('npc', '¡Vamos a MACHACAR BAYAS! ¿Que sería un desperdicio de BAYAS dices?...|¡Pero si el BOSQUE BAYA está hasta arriba!'),
    3: ('npc', 'Es imposible hacer SURF entre las islas de esta zona.|Hay corrientes y remolinos.|Para ir de una a otra, coge el SURCAMAR.'),
}),
'KantoThreeIsland_Port': dict(
    src='ThreeIsland_Port_Frlg',
    objects={0: ('npc', '¡Aaaaaaah!|Pero ¿qui-qui-quiénes sois? Voy a... ¡a llamar a la policía!'),
             1: ('npc', 'FEDERACIÓN MOTORISTA de KANTO|¡Rrruuunn! ¡Rrruuun! ¡Rruunnn!|¡Mi moto no es muy potente, por eso hago los ruidos yo mismo!')},
),
'KantoThreeIsland_DunsparceTunnel': dict(
    src='ThreeIsland_DunsparceTunnel_Frlg',
    objects={0: ('npc', 'Eh, ¿qué tal?|¿Que qué hago aquí? Pues estoy buscando oro.|Cuando consiga una fortuna, me compraré una casita en KANTO.')},
),
'KantoThreeIsland_BondBridge': dict(
    src='ThreeIsland_BondBridge_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_NIKKI', 'El intenso olor a sal del mar, aaaah... me llega al corazón.', 'Pero ahora me huele... ¡a derrota!', '¿No serán tus POKéMON los que huelen mal?'),
        1: ('trainer', 'TRAINER_KANTO_VIOLET', '¿Por qué vas con tanta prisa?', '¡Estás entrenando a tus POKéMON de maravilla!', 'Si sigues el camino que llevas, llegarás al BOSQUE BAYA.'),
        2: ('trainer', 'TRAINER_KANTO_AMIRA', 'Mi mami me ha dicho que no debo nadar sin flotador.', '¡Buaaaaa! ¡Buaaaaaaaaaaa!', 'Este año, seguro que aprendo a nadar sola.'),
        3: ('trainer', 'TRAINER_KANTO_ALEXIS', '¡POKéMON, POKéMON! ¡A mí me gustan los POKéMON!', '¿Qué ha pasado?', '¿Mis POKéMON me han fallado?'),
        4: ('trainer', 'TRAINER_KANTO_TISHA', '¡No, no, déjame, por favor! ¡Déjame en paz!', 'Vale, has ganado, ¿te irás ahora?', '¡Un POKéMON me ha enganchado por el bañador!|¡No me puedo mover!'),
        5: ('trainer', 'TRAINER_KANTO_JOY', 'FELI: Te vamos a enseñar cuál es nuestro POKéMON preferido.', 'FELI: Oh..., MATI...', 'FELI: Bueno, me lo he pasado bien. Espero que podamos repetirlo.'),
        6: ('trainer', 'TRAINER_KANTO_MEG', 'MATI: Te vamos a enseñar cuál es nuestro POKéMON favorito.', 'MATI: Oh..., FELI...', 'MATI: FELI, ¿te lo has pasado bien?'),
        7: CUT, 8: CUT,
    },
    signs={0: 'HACIA EL BOSQUE BAYA', 4: 'PUENTE UNIÓN|Crucen con cuidado.|HACIA EL BOSQUE BAYA'},
),
'KantoThreeIsland_BerryForest': dict(
    src='ThreeIsland_BerryForest_Frlg',
    objects={**{i: CUT for i in range(1, 11)},
             11: ('item', 'ITEM_MAX_ETHER'), 12: ('item', 'ITEM_FULL_HEAL'), 13: ('item', 'ITEM_MAX_ELIXIR')},
    signs={0: 'Atención: Presencia de POKéMON salvajes devoradores de BAYAS.', 1: 'Éste es el BOSQUE BAYA.|¡Hay que compartir BAYAS con la gente y los POKéMON!'},
),
}


def _t(const, name, cls, pic, lv, mons, f=False):
    return simple(const, name, cls, pic, lv, mons, gender='Female' if f else 'Male', music='Female' if f else 'Male')

TRAINERS = [
    _t('TRAINER_KANTO_AMARA', 'AMARA', 'Swimmer F', 'Swimmer F', 66, ['Lapras', 'Milotic', 'Starmie'], f=True),
    _t('TRAINER_KANTO_MARIA', 'MIRIAM', 'Swimmer F', 'Swimmer F', 66, ['Seaking', 'Starmie', 'Golduck'], f=True),
    _t('TRAINER_KANTO_ABIGAIL', 'ADELA', 'Swimmer F', 'Swimmer F', 67, ['Vaporeon', 'Lanturn', 'Dewgong'], f=True),
    _t('TRAINER_KANTO_FINN', 'AMARO', 'Swimmer M', 'Swimmer M', 66, ['Tentacruel', 'Kingdra', 'Poliwrath']),
    _t('TRAINER_KANTO_GARRETT', 'MONTI', 'Swimmer M', 'Swimmer M', 67, ['Gyarados', 'Swampert', 'Floatzel']),
    _t('TRAINER_KANTO_TOMMY', 'TOMI', 'Fisherman Frlg', 'Fisherman Frlg', 67, ['Gyarados', 'Seaking', 'Qwilfish', 'Kingler']),
    _t('TRAINER_KANTO_SHARON', 'SILVANA', 'Crush Girl Frlg', 'Crush Girl Frlg', 67, ['Machamp', 'Hitmonlee', 'Lucario'], f=True),
    _t('TRAINER_KANTO_TANYA', 'TANIA', 'Crush Girl Frlg', 'Crush Girl Frlg', 68, ['Hitmonchan', 'Medicham', 'Primeape'], f=True),
    _t('TRAINER_KANTO_SHEA', 'SHEA', 'Black Belt', 'Black Belt', 67, ['Machamp', 'Hariyama', 'Hitmontop']),
    _t('TRAINER_KANTO_HUGH', 'HUGO', 'Black Belt', 'Black Belt', 68, ['Poliwrath', 'Conkeldurr', 'Hitmonlee']),
    _t('TRAINER_KANTO_BRYCE', 'SUSO', 'Camper', 'Camper', 67, ['Rapidash', 'Arcanine', 'Sandslash']),
    _t('TRAINER_KANTO_CLAIRE', 'ISA', 'Picnicker', 'Picnicker', 67, ['Ninetales', 'Bellossom', 'Persian'], f=True),
    _t('TRAINER_KANTO_MIK', 'FER', 'Crush Kin Frlg', 'Crush Kin Frlg', 68, ['Primeape', 'Machamp', 'Hitmonchan']),
    _t('TRAINER_KANTO_KIA', 'PÍA', 'Crush Kin Frlg', 'Crush Kin Frlg', 68, ['Hitmonlee', 'Medicham', 'Lucario'], f=True),
    _t('TRAINER_KANTO_JOCELYN', 'CESARINA', 'Crush Girl Frlg', 'Crush Girl Frlg', 69, ['Machamp', 'Breloom', 'Hawlucha'], f=True),
    _t('TRAINER_KANTO_LOGAN', 'GONZALO', 'Pkmn Ranger Frlg', 'Pokemon Ranger M Frlg', 69, ['Arcanine', 'Magmortar', 'Rhyperior']),
    _t('TRAINER_KANTO_BETH', 'BEATRIZ', 'Pkmn Ranger Frlg', 'Pokemon Ranger F Frlg', 70, ['Ninetales', 'Camerupt', 'Torkoal', 'Houndoom'], f=True),
    _t('TRAINER_KANTO_GOON', 'NANDO', 'Biker Frlg', 'Biker Frlg', 67, ['Weezing', 'Muk', 'Crobat']),
    _t('TRAINER_KANTO_GOON_2', 'ROCO', 'Biker Frlg', 'Biker Frlg', 67, ['Weezing', 'Skuntank', 'Toxicroak']),
    _t('TRAINER_KANTO_GOON_3', 'DUQUE', 'Biker Frlg', 'Biker Frlg', 68, ['Muk', 'Weezing', 'Scrafty']),
    _t('TRAINER_KANTO_PAXTON', 'PANCHO', 'Cue Ball Frlg', 'Cue Ball Frlg', 70, ['Weezing', 'Muk', 'Machamp', 'Scrafty', 'Krookodile']),
    _t('TRAINER_KANTO_NIKKI', 'MÓNICA', 'Aroma Lady Frlg', 'Aroma Lady Frlg', 68, ['Vileplume', 'Bellossom', 'Roserade'], f=True),
    _t('TRAINER_KANTO_VIOLET', 'VIOLETA', 'Aroma Lady Frlg', 'Aroma Lady Frlg', 68, ['Victreebel', 'Exeggutor', 'Lilligant'], f=True),
    _t('TRAINER_KANTO_AMIRA', 'PIZPI', 'Tuber Frlg', 'Tuber F Frlg', 67, ['Azumarill', 'Marill', 'Psyduck'], f=True),
    _t('TRAINER_KANTO_ALEXIS', 'ALEXA', 'Tuber Frlg', 'Tuber F Frlg', 67, ['Clefable', 'Wigglytuff', 'Azumarill'], f=True),
    _t('TRAINER_KANTO_TISHA', 'TALÍA', 'Swimmer F', 'Swimmer F', 68, ['Starmie', 'Lapras', 'Primarina'], f=True),
    _t('TRAINER_KANTO_JOY', 'FELI', 'Twins Frlg', 'Twins Frlg', 68, ['Clefable', 'Jigglypuff', 'Sylveon'], f=True),
    _t('TRAINER_KANTO_MEG', 'MATI', 'Twins Frlg', 'Twins Frlg', 68, ['Wigglytuff', 'Clefairy', 'Togekiss'], f=True),
]

WILD = [
    dict(wild('MAP_KANTO_ONE_ISLAND_KINDLE_ROAD', 'gKantoOneIsland_KindleRoad',
              ['FEAROW', 'RAPIDASH', 'PERSIAN', 'FEAROW', 'RAPIDASH', 'PERSIAN', 'GOLEM', 'MAGMAR', 'ARCANINE', 'MAGMORTAR', 'GOLEM', 'ARCANINE'], 64),
         **surf('MAP_KANTO_ONE_ISLAND_KINDLE_ROAD', 'gKantoOneIsland_KindleRoad', ['TENTACRUEL', 'GOLDUCK', 'SLOWBRO', 'LAPRAS', 'KINGDRA'], 64)),
    dict(wild('MAP_KANTO_ONE_ISLAND_TREASURE_BEACH', 'gKantoOneIsland_TreasureBeach',
              ['FEAROW', 'PERSIAN', 'TANGELA', 'FEAROW', 'PERSIAN', 'TANGROWTH', 'SLOWBRO', 'GOLDUCK', 'CORSOLA', 'STARMIE', 'TANGROWTH', 'LAPRAS'], 64),
         **surf('MAP_KANTO_ONE_ISLAND_TREASURE_BEACH', 'gKantoOneIsland_TreasureBeach', ['TENTACRUEL', 'GOLDUCK', 'SLOWBRO', 'STARMIE', 'CORSOLA'], 64)),
    surf('MAP_KANTO_ONE_ISLAND', 'gKantoOneIsland', ['TENTACRUEL', 'GOLDUCK', 'SLOWBRO', 'STARMIE', 'LAPRAS'], 64),
    wild('MAP_KANTO_MT_EMBER_EXTERIOR', 'gKantoMtEmber_Exterior',
         ['FEAROW', 'RAPIDASH', 'GOLEM', 'MACHAMP', 'MAGMAR', 'RAPIDASH', 'GOLEM', 'MACHAMP', 'MAGMORTAR', 'ARCANINE', 'TORKOAL', 'HOUNDOOM'], 66),
    *[wild(f'MAP_KANTO_MT_EMBER_{m.upper()}', f'gKantoMtEmber_{c}',
           ['GOLEM', 'MACHAMP', 'MACHOKE', 'GRAVELER', 'GOLEM', 'MACHAMP', 'ONIX', 'STEELIX', 'MAGCARGO', 'TORKOAL', 'STEELIX', 'MAGMORTAR'], 67, rate=7)
      for m, c in [('SUMMIT_PATH_1F', 'SummitPath_1F'), ('SUMMIT_PATH_2F', 'SummitPath_2F'), ('SUMMIT_PATH_3F', 'SummitPath_3F')]],
    *[wild(f'MAP_KANTO_MT_EMBER_{m}', f'gKantoMtEmber_{c}',
           ['MAGCARGO', 'GOLEM', 'MAGCARGO', 'GRAVELER', 'TORKOAL', 'GOLEM', 'MAGMAR', 'CAMERUPT', 'MAGMORTAR', 'TORKOAL', 'HEATMOR', 'CAMERUPT'], 68, rate=7)
      for m, c in [('RUBY_PATH_1F', 'RubyPath_1F'), ('RUBY_PATH_B1F', 'RubyPath_B1F'), ('RUBY_PATH_B2F', 'RubyPath_B2F'),
                   ('RUBY_PATH_B3F', 'RubyPath_B3F'), ('RUBY_PATH_B1F_STAIRS', 'RubyPath_B1F_Stairs'), ('RUBY_PATH_B2F_STAIRS', 'RubyPath_B2F_Stairs')]],
    dict(wild('MAP_KANTO_TWO_ISLAND_CAPE_BRINK', 'gKantoTwoIsland_CapeBrink',
              ['FEAROW', 'PERSIAN', 'VILEPLUME', 'VICTREEBEL', 'GOLDUCK', 'SLOWBRO', 'BELLOSSOM', 'FEAROW', 'PERSIAN', 'SLOWKING', 'VILEPLUME', 'VICTREEBEL'], 65),
         **surf('MAP_KANTO_TWO_ISLAND_CAPE_BRINK', 'gKantoTwoIsland_CapeBrink', ['GOLDUCK', 'SLOWBRO', 'SLOWKING', 'TENTACRUEL', 'LAPRAS'], 65)),
    dict(wild('MAP_KANTO_THREE_ISLAND_BOND_BRIDGE', 'gKantoThreeIsland_BondBridge',
              ['PIDGEOT', 'PERSIAN', 'VENOMOTH', 'VILEPLUME', 'VICTREEBEL', 'PIDGEOT', 'PERSIAN', 'VENOMOTH', 'SLOWBRO', 'GOLDUCK', 'BELLOSSOM', 'TAUROS'], 66),
         **surf('MAP_KANTO_THREE_ISLAND_BOND_BRIDGE', 'gKantoThreeIsland_BondBridge', ['TENTACRUEL', 'GOLDUCK', 'SLOWBRO', 'STARMIE', 'LAPRAS'], 66)),
    dict(wild('MAP_KANTO_THREE_ISLAND_BERRY_FOREST', 'gKantoThreeIsland_BerryForest',
              ['PIDGEOT', 'HYPNO', 'EXEGGUTOR', 'VENOMOTH', 'VILEPLUME', 'VICTREEBEL', 'HYPNO', 'EXEGGUTOR', 'SLOWBRO', 'TROPIUS', 'SNORLAX', 'BELLOSSOM'], 67),
         **surf('MAP_KANTO_THREE_ISLAND_BERRY_FOREST', 'gKantoThreeIsland_BerryForest', ['GOLDUCK', 'SLOWBRO', 'SLOWKING', 'POLIWRATH', 'POLITOED'], 67)),
    wild('MAP_KANTO_THREE_ISLAND_PORT', 'gKantoThreeIsland_Port', ['DUNSPARCE'] * 12, 65),
    wild('MAP_KANTO_THREE_ISLAND_DUNSPARCE_TUNNEL', 'gKantoThreeIsland_DunsparceTunnel',
         ['DUNSPARCE', 'DUNSPARCE', 'GOLEM', 'GRAVELER', 'DUNSPARCE', 'ONIX', 'STEELIX', 'DUNSPARCE', 'DUDUNSPARCE', 'DUNSPARCE', 'STEELIX', 'DUDUNSPARCE'], 66, rate=7),
]

HEAL = [
    {'id': f'HEAL_LOCATION_KANTO_{n}_ISLAND', 'map': f'MAP_KANTO_{n}_ISLAND', 'x': x, 'y': y,
     'respawn_map': f'MAP_KANTO_{n}_ISLAND_POKEMON_CENTER_1F', 'respawn_npc': f'LOCALID_KANTO_{n}_ISLAND_POKEMON_CENTER_1F_NURSE'}
    for n, x, y in [('ONE', 14, 6), ('TWO', 21, 8), ('THREE', 14, 28)]
]
