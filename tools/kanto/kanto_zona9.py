# Kanto (postgame), tanda 9: Ruta 11, Cueva Diglett, Vía subterránea y Rutas 16-18 (Camino de Bicis).
# Textos de entrenadores y carteles: los oficiales de RojoFuego en español (pokefirered, rama pret_europe).
from kanto_maps import party, mon, simple
from kanto_zona3 import wild

SNORLAX = 'KantoRoute16_EventScript_Snorlax'
SNORLAX_SCRIPTS = f'''{SNORLAX}::
	lock
	faceplayer
	msgbox KantoRoute16_Text_SnorlaxSleeping, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {SNORLAX}End
	msgbox KantoRoute16_Text_SnorlaxWakes, MSGBOX_DEFAULT
	closemessage
	setwildbattle SPECIES_SNORLAX, 65
	waitse
	playmoncry SPECIES_SNORLAX, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, {SNORLAX}Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, {SNORLAX}Ran
	setflag FLAG_KANTO_ROUTE16_SNORLAX
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject LOCALID_KANTO_ROUTE16_SNORLAX
	fadescreenswapbuffers FADE_FROM_BLACK
	release
	end

{SNORLAX}Ran::
	msgbox KantoRoute16_Text_SnorlaxBackToSleep, MSGBOX_DEFAULT
{SNORLAX}End::
	release
	end
'''

MAPS = {
# ------------------------------------------------------------------ RUTA 11
'KantoRoute11': dict(
    src='Route11_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_EDDIE', '¡Vamos allá, pero no hagas trampas!', '¿Qué? ¡No puede ser!', '¡He hecho lo que he podido! ¡Y no me arrepiento!'),
        1: ('trainer', 'TRAINER_KANTO_HUGO', '¡Gana, pierde o empata!', '¡Vale! ¡Has ganado!', '¡Los POKéMON son vida! ¡Y vivir es jugar!'),
        2: ('trainer', 'TRAINER_KANTO_DILLON', '¡Me acabo de hacer ENTRENADOR! ¡Pero creo que puedo ganar!', '¡Mis POKéMON han perdido!', '¿Qué quieres? ¡Déjame en paz!'),
        3: ('trainer', 'TRAINER_KANTO_DAVE', '¡Mis POKéMON ya deberían estar listos!', '¡Soy demasiado joven!', '¡Voy a buscarme unos más fuertes!'),
        4: ('trainer', 'TRAINER_KANTO_JASPER', '¡Competición! ¡No me canso de competir!', '¡He perdido la oportunidad!', '¡No se puede ser cobarde en el mundo de los POKéMON!'),
        5: ('trainer', 'TRAINER_KANTO_DARIAN', 'Nunca he ganado…', 'Lo veía venir…', 'Has tenido mucha suerte.'),
        6: ('trainer', 'TRAINER_KANTO_BRAXTON', '¡Cuidado! ¡Estoy colocando unos cables!', '¡Electrizante!', '¡Di a todos que ahorren energía!'),
        7: ('trainer', 'TRAINER_KANTO_YASU', '¡Soy el mejor de mi clase!', '¡Vaya! ¡Mis POKéMON deberían ser más fuertes!', 'Hay un POKéMON muy gordo que duerme en la RUTA 16.|Seguro que es muy fuerte.'),
        8: ('trainer', 'TRAINER_KANTO_DIRK', '¡Ja, ja, ja! ¡No he perdido nunca!', '¡La primera vez que pierdo!', '¡Has tenido mucha suerte!'),
        9: ('trainer', 'TRAINER_KANTO_BERNIE', '¡Cuidado con esos cables!', '¡Uaauu! ¡Vaya chispazo!', '¡Más vale que vuelva al trabajo!'),
        10: ('item', 'ITEM_HP_UP'),
        11: ('item', 'ITEM_ULTRA_BALL'),
        12: ('item', 'ITEM_MAX_REPEL'),
    },
    signs={0: 'CUEVA DE DIGLETT'},
),
'KantoRoute11_EastEntrance_1F': dict(
    src='Route11_EastEntrance_1F_Frlg',
    objects={
        0: ('npc', 'Al este está la RUTA 12, que baja hacia CIUDAD FUCSIA.|Al oeste, CIUDAD CARMÍN.'),
        1: ('npc', 'Si quieres ir a PUEBLO LAVANDA, ve por el TÚNEL ROCA.|Podrás tomar el TÚNEL ROCA desde CIUDAD CELESTE.'),
    },
),
# ------------------------------------------------------------------ CUEVA DIGLETT
'KantoDiglettsCave_NorthEntrance': dict(
    src='DiglettsCave_NorthEntrance_Frlg',
    objects={0: ('npc', '¡Vaya sorpresa! ¡Los DIGLETT cavaron este largo túnel!|Va hasta la RUTA 11, junto a CIUDAD CARMÍN.')},
),
'KantoDiglettsCave_SouthEntrance': dict(
    src='DiglettsCave_SouthEntrance_Frlg',
    objects={0: ('npc', '¡Vaya sorpresa! ¡Los DIGLETT cavaron este largo túnel!|¡Va a CIUDAD VERDE!')},
),
'KantoDiglettsCave_B1F': dict(src='DiglettsCave_B1F_Frlg', objects={}),
# ------------------------------------------------------------------ VÍA SUBTERRÁNEA
'KantoUndergroundPath_NorthEntrance': dict(
    src='UndergroundPath_NorthEntrance_Frlg',
    objects={0: ('npc', 'Esta VÍA SUBTERRÁNEA une la RUTA 5 con la RUTA 6.|Es el camino más seguro entre CIUDAD CELESTE y CIUDAD CARMÍN.')},
),
'KantoUndergroundPath_NorthSouthTunnel': dict(src='UndergroundPath_NorthSouthTunnel_Frlg', objects={}),
'KantoUndergroundPath_SouthEntrance': dict(
    src='UndergroundPath_SouthEntrance_Frlg',
    objects={0: ('npc', 'La gente suele perder cosas en esta VÍA SUBTERRÁNEA.')},
),
'KantoUndergroundPath_WestEntrance': dict(
    src='UndergroundPath_WestEntrance_Frlg',
    objects={0: ('npc', 'Dicen que hay un POKéMON durmiendo cerca de CIUDAD AZULONA.')},
),
'KantoUndergroundPath_EastWestTunnel': dict(src='UndergroundPath_EastWestTunnel_Frlg', objects={}),
'KantoUndergroundPath_EastEntrance': dict(
    src='UndergroundPath_EastEntrance_Frlg',
    objects={0: ('npc', '¡El CENTRO COMERCIAL de AZULONA tiene muchas cosas!')},
),
# ------------------------------------------------------------------ RUTA 16
'KantoRoute16': dict(
    src='Route16_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_LAO', '¿Qué quieres?', '¡No te atrevas a reírte!', 'Nos gusta correr por aquí. ¿Y a ti?'),
        1: ('trainer', 'TRAINER_KANTO_KOJI', '¡Bonita BICI! ¡Dámela!', '¡Fuera de combate!', '¡Olvídalo, nadie necesita tu BICI!'),
        2: ('trainer', 'TRAINER_KANTO_LUKE', '¡Baja de ahí y lucha, enclenque!', '¡Eres lo peor!', '¡Odio perder! ¡No te acerques a mí!'),
        3: ('trainer', 'TRAINER_KANTO_RUBEN', '¡Eh, vamos a echar el rato!', '¡No me fastidies!', 'Yo me parto tomándole el pelo a la gente con mis POKéMON.|¡Son los mejores para asustar a la gente y, además, muerden!'),
        4: ('trainer', 'TRAINER_KANTO_HIDEO', '¡Oye! ¡Me has dado!', '¡Qué golpe!', 'Te guste o no, de aquí no nos va a echar nadie.|A FUCSIA puedes llegar también desde CARMÍN, por la costa.'),
        5: ('trainer', 'TRAINER_KANTO_CAMRON', '¡Tengo hambre y no estoy de humor!', '¡Mal, mal, muy mal!', '¡Me gustan mis fuertes POKéMON! ¡Son tremendos contra mis enemigos!'),
        6: ('cut', 'FLAG_TEMP_11'),
        7: ('npc', 'LIZ: Lo siento, pero no hay nadie como JOEL.|Si quieres combatir, habla con él.'),
        8: ('trainer', 'TRAINER_KANTO_LEA_JED', 'JOEL: Nuestro amor no conoce límites.|Estamos enamorados y no lo ocultamos.', 'JOEL: ¡He perdido, pero no en el amor!', 'JOEL: ¡Oye, LIZ, no te quedes embobada conmigo!'),
        9: ('script', SNORLAX, 'LOCALID_KANTO_ROUTE16_SNORLAX', 'FLAG_KANTO_ROUTE16_SNORLAX'),
    },
    signs={0: 'RUTA 16|CIUDAD AZULONA - CIUDAD FUCSIA', 1: 'CAMINO DE BICIS|¡Buen descenso!'},
    extra_scripts=SNORLAX_SCRIPTS,
    texts={
        'KantoRoute16_Text_SnorlaxSleeping': 'Un SNORLAX duerme profundamente en mitad del camino.|¿Quieres despertarlo?',
        'KantoRoute16_Text_SnorlaxWakes': '¡SNORLAX se ha despertado!|¡Y está de muy mal humor!',
        'KantoRoute16_Text_SnorlaxBackToSleep': 'SNORLAX ha vuelto a quedarse dormido…',
    },
),
'KantoRoute16_NorthEntrance_1F': dict(
    src='Route16_NorthEntrance_1F_Frlg',
    objects={
        0: ('npc', 'El CAMINO DE BICIS va cuesta abajo junto al mar. ¡Es estupendo!'),
        1: ('npc', '¿Cómo has llegado hasta aquí? ¡Bien hecho!'),
    },
),
'KantoRoute16_House': dict(
    src='Route16_House_Frlg',
    objects={
        0: ('npc', '¡Oh! ¡Has encontrado mi escondite!|Por favor, no le digas a nadie que estoy aquí.|Mi FEAROW y yo vemos desde aquí a los ciclistas bajar por la cuesta.'),
        1: ('npc', 'FEAROW: ¡Fea, row, row!'),
    },
),
# ------------------------------------------------------------------ RUTA 17
'KantoRoute17': dict(
    src='Route17_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_VIRGIL', '¿Te diriges a CIUDAD FUCSIA?', '¡Destrozado y vencido!', 'Me gusta pedalear cuesta abajo.'),
        1: ('trainer', 'TRAINER_KANTO_ISAIAH', '¿Y tú qué quieres?', '¡Uauuu!', '¡Podría echarte de aquí de un barrigazo!'),
        2: ('trainer', 'TRAINER_KANTO_RAUL', '¡No compensa luchar con niños!', '¡Qué chasco!', '¡Por el CAMINO DE BICIS hay cosas estupendas!|¡Se puede ganar mucha pasta vendiendo lo que se encuentra!'),
        3: ('trainer', 'TRAINER_KANTO_NIKOLAS', '¡Deja que VOLTORB te dé un poco de su energía!', '¡Qué bajón!', '¡Atrapé mis VOLTORB en la CENTRAL DE ENERGÍA abandonada!'),
        4: ('trainer', 'TRAINER_KANTO_BILLY', '¡Somos los MOTORISTAS! ¡Las estrellas de la autopista!', '¡Qué trompazo!', '¿Vas en busca de aventuras?'),
        5: ('trainer', 'TRAINER_KANTO_JAMAL', '¡Necesito un poco de ejercicio!', '¡Ufff! ¡Qué buen entrenamiento!', '¡Seguro que he perdido peso!'),
        6: ('trainer', 'TRAINER_KANTO_ZEEK', '¡Mi POKéMON no evoluciona! ¿Por qué será?', '¡Tú tienes la culpa!', 'Puede que ciertos POKéMON necesiten PIEDRAS para evolucionar.'),
        7: ('trainer', 'TRAINER_KANTO_COREY', '¡Sé rebelde!', '¡Aaaargh!', '¡Prepárate para luchar por tus ideas!'),
        8: ('trainer', 'TRAINER_KANTO_WILLIAM', '¡Lárgate! ¡Estoy agotado!', '¿Te has quedado a gusto?', '¡Tengo que recuperar sueño atrasado!'),
        9: ('trainer', 'TRAINER_KANTO_JAXON', '¡Bonita BICI! ¿Cómo se conduce?', '¡Me dejas fuera de juego!', '¡La pendiente dificulta la conducción!'),
    },
    signs={
        0: 'RUTA 17|CIUDAD AZULONA - CIUDAD FUCSIA',
        1: 'PISTAS DEL ENTRENADOR|Si quieres ir más despacio cuesta abajo, baja de la BICI.',
        2: 'PISTAS DEL ENTRENADOR|Todo POKéMON es único.|Hasta los POKéMON del mismo tipo y nivel crecen a diferente ritmo.',
        3: '¡Aviso!|¡Ojo con las cosas que hay por el suelo!',
        4: '¡Aviso!|¡No tires el juego, mejor tira POKé BALLS!',
        5: 'CAMINO DE BICIS|¡La pendiente termina aquí!',
    },
),
# ------------------------------------------------------------------ RUTA 18
'KantoRoute18': dict(
    src='Route18_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_JACOB', '¡Es mi césped! ¡Fuera de aquí!', '¡Qué rabia!', '¡Es mi zona preferida para atrapar POKéMON!'),
        1: ('trainer', 'TRAINER_KANTO_RAMIRO', '¡Cucu, cucu! ¿Te gusta el reclamo de mi pájaro?', '¡No he podido contigo!', '¡También recojo POKéMON del mar los fines de semana!'),
        2: ('trainer', 'TRAINER_KANTO_WILTON', 'Compruebo siempre las zonas de hierba en busca de nuevos POKéMON.', '¡Tch!', '¡Ojalá tuviera una BICICLETA!'),
    },
    signs={0: 'CAMINO DE BICIS|¡Prohibido el paso a los peatones!', 1: 'RUTA 18|CIUDAD AZULONA - CIUDAD FUCSIA'},
),
'KantoRoute18_EastEntrance_1F': dict(
    src='Route18_EastEntrance_1F_Frlg',
    objects={0: ('npc', 'Desde aquí todo el CAMINO DE BICIS va cuesta arriba.')},
),
}

YB = dict(gender='Male', music='Male')
GIRL = dict(gender='Female', music='Girl')
TRAINERS = [
    # Ruta 11 (cerca de CARMÍN)
    simple('TRAINER_KANTO_EDDIE', 'EDU', 'Youngster', 'Youngster Frlg', 60, ['Raticate', 'Ekans', 'Sandslash']),
    simple('TRAINER_KANTO_HUGO', 'HUGUE', 'Gamer Frlg', 'Gamer Frlg', 60, ['Poliwrath', 'Hypno', 'Persian']),
    simple('TRAINER_KANTO_DILLON', 'DIONI', 'Youngster', 'Youngster Frlg', 60, ['Arbok', 'Sandslash', 'Nidorino']),
    simple('TRAINER_KANTO_DAVE', 'DAVI', 'Youngster', 'Youngster Frlg', 61, ['Nidoking', 'Nidoqueen']),
    simple('TRAINER_KANTO_JASPER', 'JAREN', 'Gamer Frlg', 'Gamer Frlg', 61, ['Vileplume', 'Exeggutor', 'Tangrowth']),
    simple('TRAINER_KANTO_DARIAN', 'DARIAN', 'Gamer Frlg', 'Gamer Frlg', 61, ['Growlithe', 'Arcanine', 'Ninetales']),
    simple('TRAINER_KANTO_BRAXTON', 'PERICO', 'Engineer Frlg', 'Engineer Frlg', 62, ['Magnezone', 'Electrode', 'Klinklang']),
    simple('TRAINER_KANTO_YASU', 'YASU', 'Youngster', 'Youngster Frlg', 62, ['Rapidash', 'Raticate', 'Dodrio']),
    simple('TRAINER_KANTO_DIRK', 'GASPAR', 'Gamer Frlg', 'Gamer Frlg', 62, ['Golduck', 'Clefable', 'Starmie']),
    simple('TRAINER_KANTO_BERNIE', 'BERNARDO', 'Engineer Frlg', 'Engineer Frlg', 63, ['Magneton', 'Electivire', 'Rotom-Heat']),
    # Ruta 16
    simple('TRAINER_KANTO_LAO', 'LAO', 'Biker Frlg', 'Biker Frlg', 65, ['Weezing', 'Muk', 'Crobat']),
    simple('TRAINER_KANTO_KOJI', 'KOJI', 'Cue Ball Frlg', 'Cue Ball Frlg', 65, ['Machamp', 'Primeape', 'Hitmonlee']),
    simple('TRAINER_KANTO_LUKE', 'LEO', 'Cue Ball Frlg', 'Cue Ball Frlg', 65, ['Poliwrath', 'Conkeldurr', 'Hitmonchan']),
    simple('TRAINER_KANTO_RUBEN', 'RUBÉN', 'Biker Frlg', 'Biker Frlg', 66, ['Weezing-Galar', 'Skuntank', 'Toxicroak']),
    simple('TRAINER_KANTO_HIDEO', 'HIDEO', 'Biker Frlg', 'Biker Frlg', 66, ['Muk-Alola', 'Drapion']),
    simple('TRAINER_KANTO_CAMRON', 'CADEL', 'Cue Ball Frlg', 'Cue Ball Frlg', 66, ['Machamp', 'Hariyama', 'Pangoro']),
    party('TRAINER_KANTO_LEA_JED', 'LIZ Y JOEL', 'Young Couple Frlg', 'Young Couple Frlg', [
        mon('Clefable', 66, 'Magic Guard', 'Calm', 'Leftovers', ['Moonblast', 'Follow Me', 'Thunder Wave', 'Moonlight']),
        mon('Togekiss', 66, 'Serene Grace', 'Timid', 'Sitrus Berry', ['Air Slash', 'Dazzling Gleam', 'Tailwind', 'Protect']),
        mon('Gardevoir', 67, 'Trace', 'Modest', 'Choice Specs', ['Psychic', 'Moonblast', 'Shadow Ball', 'Mystical Fire']),
        mon('Gallade', 67, 'Sharpness', 'Adamant', 'Life Orb', ['Sacred Sword', 'Psycho Cut', 'Leaf Blade', 'Protect']),
    ], double=True),
    # Ruta 17 (Camino de Bicis)
    simple('TRAINER_KANTO_VIRGIL', 'VIRGILIO', 'Biker Frlg', 'Biker Frlg', 66, ['Weezing', 'Koffing', 'Salazzle']),
    simple('TRAINER_KANTO_ISAIAH', 'ISAÍAS', 'Cue Ball Frlg', 'Cue Ball Frlg', 66, ['Machamp', 'Sawk', 'Throh']),
    simple('TRAINER_KANTO_RAUL', 'RALE', 'Cue Ball Frlg', 'Cue Ball Frlg', 66, ['Primeape', 'Annihilape']),
    simple('TRAINER_KANTO_NIKOLAS', 'NICO', 'Biker Frlg', 'Biker Frlg', 67, ['Electrode', 'Electrode-Hisui', 'Magnezone']),
    simple('TRAINER_KANTO_BILLY', 'BERTO', 'Biker Frlg', 'Biker Frlg', 67, ['Muk', 'Garbodor', 'Weezing']),
    simple('TRAINER_KANTO_JAMAL', 'JAVI', 'Cue Ball Frlg', 'Cue Ball Frlg', 67, ['Machamp', 'Hitmontop', 'Lucario']),
    simple('TRAINER_KANTO_ZEEK', 'DERO', 'Cue Ball Frlg', 'Cue Ball Frlg', 67, ['Golem', 'Rhydon', 'Machamp']),
    simple('TRAINER_KANTO_COREY', 'CEFE', 'Cue Ball Frlg', 'Cue Ball Frlg', 68, ['Hitmonlee', 'Hitmonchan', 'Hitmontop']),
    simple('TRAINER_KANTO_WILLIAM', 'GUILLERMO', 'Biker Frlg', 'Biker Frlg', 68, ['Crobat', 'Toxapex', 'Weezing']),
    simple('TRAINER_KANTO_JAXON', 'JULIO', 'Biker Frlg', 'Biker Frlg', 68, ['Muk', 'Revavroom', 'Scolipede']),
    # Ruta 18
    simple('TRAINER_KANTO_JACOB', 'JACOBO', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 67, ['Fearow', 'Pidgeot', 'Dodrio']),
    simple('TRAINER_KANTO_RAMIRO', 'RAMIRO', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 67, ['Staraptor', 'Talonflame', 'Noctowl']),
    simple('TRAINER_KANTO_WILTON', 'VALENTÍN', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 68, ['Pidgeot', 'Swellow', 'Braviary', 'Corviknight']),
]

WILD = [
    wild('MAP_KANTO_ROUTE11', 'gKantoRoute11',
         ['RATICATE', 'SPEAROW', 'FEAROW', 'EKANS', 'ARBOK', 'SANDSHREW', 'SANDSLASH', 'DROWZEE', 'HYPNO', 'DROWZEE', 'RATICATE', 'HYPNO'], 58),
    wild('MAP_KANTO_DIGLETTS_CAVE_B1F', 'gKantoDiglettsCaveB1F',
         ['DIGLETT', 'DIGLETT', 'DUGTRIO', 'DIGLETT', 'DUGTRIO', 'DIGLETT_ALOLA', 'DUGTRIO', 'DUGTRIO_ALOLA', 'DIGLETT', 'DUGTRIO', 'DUGTRIO', 'DUGTRIO_ALOLA'], 56, rate=7),
    wild('MAP_KANTO_ROUTE16', 'gKantoRoute16',
         ['RATICATE', 'SPEAROW', 'FEAROW', 'DODUO', 'DODRIO', 'RATICATE', 'FEAROW', 'DODRIO', 'GRIMER', 'MUK', 'KOFFING', 'WEEZING'], 62),
    wild('MAP_KANTO_ROUTE17', 'gKantoRoute17',
         ['RATICATE', 'FEAROW', 'DODUO', 'DODRIO', 'PONYTA', 'RAPIDASH', 'FEAROW', 'DODRIO', 'GRIMER', 'MUK', 'KOFFING', 'WEEZING'], 63),
    wild('MAP_KANTO_ROUTE18', 'gKantoRoute18',
         ['RATICATE', 'SPEAROW', 'FEAROW', 'DODUO', 'DODRIO', 'RATICATE', 'FEAROW', 'DODRIO', 'PIDGEOTTO', 'PIDGEOT', 'STARAVIA', 'STARAPTOR'], 64),
]

HEAL = []
