# Kanto (postgame), tanda 12: el S.S. ANNE, amarrado en el puerto de CIUDAD CARMÍN.
# Textos: los oficiales de RojoFuego en español (pokefirered, rama pret_europe), adaptados al postgame.
from kanto_maps import simple
from kanto_zona6 import surf

CAPTAIN = 'KantoSSAnne_CaptainsOffice_EventScript_Captain'
CAPTAIN_S = f'''{CAPTAIN}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LUCKY_EGG, {CAPTAIN}After
	msgbox KantoSSAnne_CaptainsOffice_Text_Seasick, MSGBOX_DEFAULT
	closemessage
	delay 30
	msgbox KantoSSAnne_CaptainsOffice_Text_Better, MSGBOX_DEFAULT
	giveitem ITEM_LUCKY_EGG
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_LUCKY_EGG
	msgbox KantoSSAnne_CaptainsOffice_Text_After, MSGBOX_DEFAULT
	release
	end

{CAPTAIN}After::
	msgbox KantoSSAnne_CaptainsOffice_Text_After, MSGBOX_DEFAULT
	release
	end
'''

REST = 'KantoSSAnne_1F_Room6_EventScript_Woman'
REST_S = f'''{REST}::
	lock
	faceplayer
	msgbox KantoSSAnne_1F_Room6_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoSSAnne_1F_Room6_Text_Rested, MSGBOX_DEFAULT
	release
	end
'''


def sailor(const, name, lv, mons):
    return simple(const, name, 'Sailor Frlg', 'Sailor Frlg', lv, mons)


def gentleman(const, name, lv, mons):
    return simple(const, name, 'Gentleman Frlg', 'Gentleman Frlg', lv, mons, music='Rich')


MAPS = {
'KantoSSAnne_Exterior': dict(src='SSAnne_Exterior_Frlg', objects={0: ('npc', 'Es el S.S. ANNE, el crucero más lujoso del mundo.')}),
'KantoSSAnne_1F_Corridor': dict(
    src='SSAnne_1F_Corridor_Frlg',
    objects={0: ('npc', '¡Los pasajeros se están impacientando!|¡Los que están más aburridos podrían retarte!'),
             1: ('npc', '¡Bonjour! ¡Soy el camarero de este barco!|¡Encantado de servirte en todo lo que quieras!|Tienes cara de ser una persona fuerte y discreta.')},
),
'KantoSSAnne_1F_Room1': dict(src='SSAnne_1F_Room1_Frlg', objects={0: ('npc', '¡Ssh! ¡Soy agente de POLICÍA!|¡Estoy siguiendo la pista del TEAM ROCKET!|Dicen que alguien acabó con ATLAS y ATENEA… ¿Habrás sido tú?')}),
'KantoSSAnne_1F_Room2': dict(
    src='SSAnne_1F_Room2_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_ANN', '¡He atrapado POKéMON por todo el mundo!', '¡Vaya! ¡Con lo que he viajado por ellos!', '¡Les has hecho daño a mis pobres POKéMON!|¡¡¡Y exijo que los cures en un CENTRO POKéMON!!!'),
        1: ('trainer', 'TRAINER_KANTO_TYLER', '¡Me gustan los POKéMON! ¿Y a ti?', '¡Guauu! ¡Eres genial!', 'Seamos amigos, ¿vale?|¡Y así podremos intercambiar POKéMON!'),
        2: ('npc', '¡Viajamos en crucero por todo el mundo!'),
        3: ('item', 'ITEM_TM_SHADOW_BALL'),
    },
),
'KantoSSAnne_1F_Room3': dict(
    src='SSAnne_1F_Room3_Frlg',
    objects={0: ('npc', '¡Siempre viajo con WIGGLYTUFF!'), 1: ('npc', 'WIGGLYTUFF: ¡Wig, tuuuf, tuuuf!'),
             2: ('npc', '¡Los cruceros son tan elegantes y acogedores!')},
),
'KantoSSAnne_1F_Room4': dict(src='SSAnne_1F_Room4_Frlg', objects={0: ('npc', '¡Camarera, me gustaría tomar un trozo de tarta de cereza!')}),
'KantoSSAnne_1F_Room5': dict(
    src='SSAnne_1F_Room5_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_ARTHUR', '¡Oye, tú, impertinente! ¿Cómo te atreves a entrar aquí?', '¡Oye! ¡¡No tienes educación!!', '¡Me gustaría que me dejaras solo! ¡¡Fuera de aquí!!')},
),
'KantoSSAnne_1F_Room6': dict(
    src='SSAnne_1F_Room6_Frlg', objects={0: ('script', REST)}, extra_scripts=REST_S,
    texts={'KantoSSAnne_1F_Room6_Text_Rest': '¡Tienes una cara de agotamiento! ¿Quieres descansar un ratito?',
           'KantoSSAnne_1F_Room6_Text_Rested': '¡Eso ya es otra cosa! ¡Me encanta ver a todo el mundo descansado!'},
),
'KantoSSAnne_1F_Room7': dict(
    src='SSAnne_1F_Room7_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_THOMAS', '¡Viajo solo!|¡Mis POKéMON son mis únicos amigos!', '¡Oh! ¡Mis amigos!', '¡Deberías portarte bien con los amigos!')},
),
'KantoSSAnne_2F_Corridor': dict(
    src='SSAnne_2F_Corridor_Frlg',
    objects={1: ('npc', '¡Este lujoso barco es para los ENTRENADORES!|¡En cada puerto celebramos una fiesta para los ENTRENADORES!')},
),
'KantoSSAnne_2F_Room1': dict(src='SSAnne_2F_Room1_Frlg', objects={0: ('npc', 'Este barco ha dado la vuelta al mundo muchas veces.|Pero nunca había visto a un CAMPEÓN de otra región a bordo.')}),
'KantoSSAnne_2F_Room2': dict(
    src='SSAnne_2F_Room2_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_DALE', '¡Mira lo que he pescado!', '¡Estoy acabado!', '¿Una fiesta?|La fiesta del crucero debe de haber terminado.'),
        1: ('trainer', 'TRAINER_KANTO_BROOKS', '¡Competir contra los jóvenes me mantiene como un chaval!', '¡Buena pelea! ¡Vuelvo a sentirme joven!', '¡Hace 15 años, yo habría ganado!'),
        2: ('item', 'ITEM_STAR_PIECE'),
    },
),
'KantoSSAnne_2F_Room3': dict(
    src='SSAnne_2F_Room3_Frlg',
    objects={0: ('npc', '¡Ah, sí! ¡Vi a unos POKéMON transportando a gente por el agua!'),
             1: ('npc', 'Los POKéMON pueden CORTAR pequeños arbustos.|Pero ten en cuenta que CORTE es una técnica de MO.|Una vez aprendida, cuesta mucho olvidarla.')},
),
'KantoSSAnne_2F_Room4': dict(
    src='SSAnne_2F_Room4_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_LAMAR', '¿Qué prefieres, un POKéMON fuerte o uno raro?', '¡Debo felicitarte!', '¡Prefiero los POKéMON fuertes y raros!'),
        1: ('trainer', 'TRAINER_KANTO_DAWN', 'No te he visto en la fiesta.', '¡Oye! ¡¡¡No había que ponerse así!!!', '¡Oh! ¡Adoro a tus fuertes POKéMON!'),
        2: ('item', 'ITEM_PP_UP'),
    },
),
'KantoSSAnne_2F_Room5': dict(
    src='SSAnne_2F_Room5_Frlg',
    objects={0: ('npc', '¿Has ido a la ZONA del SAFARI en CIUDAD FUCSIA?|¡Había muchos tipos raros de POKéMON!'),
             1: ('npc', '¡Mi padre y yo pensamos que la ZONA del SAFARI es genial!')},
),
'KantoSSAnne_2F_Room6': dict(
    src='SSAnne_2F_Room6_Frlg',
    objects={0: ('npc', '¡Dicen que hay mucha gente que se marea!'), 1: ('npc', '¡El CAPITÁN parecía muy mareado y pálido!')},
),
'KantoSSAnne_3F_Corridor': dict(
    src='SSAnne_3F_Corridor_Frlg',
    objects={0: ('npc', '¡Nuestro CAPITÁN es un maestro de la esgrima!|¡Dicen que enseña a los POKéMON la técnica del CORTE!')},
),
'KantoSSAnne_B1F_Corridor': dict(src='SSAnne_B1F_Corridor_Frlg', objects={}),
'KantoSSAnne_B1F_Room1': dict(
    src='SSAnne_B1F_Room1_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_BARNY', '¡Eh, tú!|¡No sé si eres de tierra o mar, pero para y habla conmigo!|¡Todos mis POKéMON vienen del mar!', '¡Vaya! ¡He dejado que te escaparas!', '¡Yo también te iba a hacer mi ayudante!'),
        1: ('trainer', 'TRAINER_KANTO_PHILLIP', '¡Como pierdas, caminarás por el tablón!', '¡Argh! ¡Derrotado por alguien más joven que yo!', 'A veces, algunas medusas caen dentro del barco.'),
    },
),
'KantoSSAnne_B1F_Room2': dict(
    src='SSAnne_B1F_Room2_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_HUEY', '¡Los marineros también tenemos POKéMON!', '¡Eres bastante fuerte!', '¡Pescamos a todos nuestros POKéMON en alta mar!'),
             1: ('item', 'ITEM_TM_WATER_PULSE')},
),
'KantoSSAnne_B1F_Room3': dict(
    src='SSAnne_B1F_Room3_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_DYLAN', '¡Me gusta la gente activa como tú!', '¡Argh! ¡He perdido!', 'Los POKéMON del mar viven en las profundidades. ¡Necesitarás una CAÑA!'),
             1: ('item', 'ITEM_MAX_ETHER')},
),
'KantoSSAnne_B1F_Room4': dict(
    src='SSAnne_B1F_Room4_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_DUNCAN', '¡Está en juego mi fama de marinero!', '¡Menuda paliza!', '¿Viste al GURÚ de los PESCADORES en CIUDAD CARMÍN?'),
        1: ('trainer', 'TRAINER_KANTO_LEONARD', '¡Ya sabes lo que dicen sobre los marineros y las peleas!', '¡Has peleado muy bien, sí, sí!', '¡Ajá! ¿Quieres unirte a los marineros?'),
    },
),
'KantoSSAnne_B1F_Room5': dict(
    src='SSAnne_B1F_Room5_Frlg',
    objects={0: ('npc', '¡Mi amigo, MACHOKE, es superfuerte!|¡Tiene tanta FUERZA que puede mover hasta grandes rocas!'),
             1: ('npc', 'MACHOKE: ¡Cho! ¡Chokecho!'), 2: ('item', 'ITEM_MAX_POTION')},
),
'KantoSSAnne_CaptainsOffice': dict(
    src='SSAnne_CaptainsOffice_Frlg',
    objects={0: ('script', CAPTAIN)},
    signs={0: 'Cómo combatir el mareo… ¡El CAPITÁN está leyendo esto!', 1: '¡Puaj! ¡No debería haber mirado!',
           2: 'Cómo combatir el mareo… ¡El CAPITÁN está leyendo esto!'},
    extra_scripts=CAPTAIN_S,
    _flags=['FLAG_KANTO_RECEIVED_LUCKY_EGG'],
    texts={
        'KantoSSAnne_CaptainsOffice_Text_Seasick': 'CAPITÁN: ¡Puajj! Me siento fatal. Me he mareado…|Un capitán mareado en su propio barco… ¡Qué vergüenza!|{PLAYER} le frota la espalda al CAPITÁN…',
        'KantoSSAnne_CaptainsOffice_Text_Better': 'CAPITÁN: ¡Uff! ¡Gracias! Ya me siento mucho mejor…|Te mostraría mi técnica de CORTE, pero seguro que ya la conoces.|Toma, mejor quédate con esto. Me lo regaló un pasajero de otra región.',
        'KantoSSAnne_CaptainsOffice_Text_After': 'CAPITÁN: El HUEVO SUERTE hace que el POKéMON que lo lleva gane más experiencia.|¡Que tengas buen viaje, CAMPEÓN!',
    },
),
'KantoSSAnne_Deck': dict(
    src='SSAnne_Deck_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_TREVOR', '¡Eh, hola! ¿Tienes mareo?', '¡No he estado muy atento!', 'Mi papá decía que hay 100 tipos de POKéMON. Pero yo creo que hay más.'),
        1: ('npc', '¡Uff! Me siento fatal…|He salido a tomar el aire.'),
        2: ('npc', '¡Limpiar las cubiertas es un trabajo duro!'),
        3: ('trainer', 'TRAINER_KANTO_EDMOND', '¡Eh, colega!|¡Bailemos una jota!', '¡Eres impresionante!', '¿Cuántos tipos de POKéMON crees que hay?'),
        4: ('npc', '¡El S.S. ANNE se queda una temporada en CARMÍN! ¡Fiesta todas las noches!'),
    },
),
'KantoSSAnne_Kitchen': dict(
    src='SSAnne_Kitchen_Frlg',
    objects={
        0: ('npc', '¡Hola, peque! ¡Ahora estamos ocupados! ¡Fuera de aquí!'),
        1: ('npc', 'He visto una BAYA muy rara en la basura. No sé de qué tipo será…'),
        2: ('npc', '¡Estoy tan ocupado que me estoy mareando!'),
        3: ('npc', '¡Ejem! ¡Por algo soy el CHEF!|El menú de hoy es: sopa de SHELLDER y tarta de BAYA ZIDRA.'),
        4: ('npc', '¿Por qué? ¿Por qué yo?|¡Me paso todo el día pelando patatas!'),
        5: ('npc', '¿Has oído hablar de SNORLAX?|¡Se pasa todo el día comiendo y durmiendo!'),
        6: ('npc', 'Sniff… sniff…|Yo sólo pelo cebollas… Sniff…'),
        7: ('item', 'ITEM_ULTRA_BALL'),
    },
),
}

TRAINERS = [
    simple('TRAINER_KANTO_ANN', 'ADA', 'Lass Frlg', 'Lass Frlg', 62, ['Clefable', 'Wigglytuff', 'Togekiss'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_TYLER', 'TILEN', 'Youngster', 'Youngster Frlg', 62, ['Raticate', 'Fearow', 'Sandslash']),
    gentleman('TRAINER_KANTO_ARTHUR', 'ARMANDO', 63, ['Arcanine', 'Persian', 'Granbull']),
    gentleman('TRAINER_KANTO_THOMAS', 'TOMÁS', 63, ['Ninetales', 'Arcanine', 'Stoutland']),
    simple('TRAINER_KANTO_DALE', 'DANIEL', 'Fisherman Frlg', 'Fisherman Frlg', 63, ['Gyarados', 'Kingler', 'Seaking']),
    gentleman('TRAINER_KANTO_BROOKS', 'CELIO', 64, ['Persian', 'Furfrou', 'Kangaskhan']),
    gentleman('TRAINER_KANTO_LAMAR', 'LENER', 64, ['Tauros', 'Lapras', 'Ditto']),
    simple('TRAINER_KANTO_DAWN', 'ARRATE', 'Lass Frlg', 'Lass Frlg', 64, ['Sylveon', 'Lopunny', 'Clefable'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_BARNY', 'BELTRÁN', 'Fisherman Frlg', 'Fisherman Frlg', 64, ['Tentacruel', 'Cloyster', 'Starmie', 'Kingdra']),
    sailor('TRAINER_KANTO_PHILLIP', 'FELIPE', 64, ['Machamp', 'Tentacruel', 'Pelipper']),
    sailor('TRAINER_KANTO_HUEY', 'HUMBERTO', 65, ['Poliwrath', 'Hariyama', 'Sharpedo']),
    sailor('TRAINER_KANTO_DYLAN', 'DAN', 65, ['Golduck', 'Machamp', 'Wailord']),
    sailor('TRAINER_KANTO_DUNCAN', 'DATO', 65, ['Tentacruel', 'Kingler', 'Conkeldurr']),
    sailor('TRAINER_KANTO_LEONARD', 'LEONARDO', 66, ['Gyarados', 'Machamp', 'Barbaracle']),
    sailor('TRAINER_KANTO_TREVOR', 'TORIBIO', 66, ['Poliwrath', 'Crawdaunt', 'Hitmonchan']),
    sailor('TRAINER_KANTO_EDMOND', 'EDMUNDO', 66, ['Machamp', 'Gyarados', 'Toxapex', 'Dragalge']),
]

WILD = []
HEAL = []
