# Kanto (postgame), tanda 15: ISLAS SETE 6-7 (ISLA EXTA e ISLA SÉTIMA). Última tanda de las islas.
# Textos: los oficiales de RojoFuego en español (pokefirered, rama pret_europe), adaptados al postgame:
# sin el ZAFIRO ni el TEAM ROCKET de la historia, sin el puzle de la LLAVE SETE (las cámaras están abiertas
# y UNOWN aparece desde el principio) y con la TORRE DESAFÍO cerrada (no está convertida).
from kanto_maps import simple
from kanto_zona3 import wild
from kanto_zona6 import surf
from kanto_zona13 import harbor, pc1f, ROCK, BOULDER, _t

# La puerta de la CUEVA PUNTEADA está abierta (en RojoFuego había que usar CORTE ante el texto en braille).
RUIN_MS = '\tmap_script MAP_SCRIPT_ON_LOAD, KantoSixIsland_RuinValley_OnLoad\n'
RUIN_S = '''KantoSixIsland_RuinValley_OnLoad::
	setmetatile 24, 24, METATILE_SeviiIslands67_DottedHoleDoor_Open, 0
	end
'''

MAPS = {
# ================================================================ ISLA EXTA
'KantoSixIsland': dict(
    src='SixIsland_Frlg',
    objects={0: ('npc', 'Al estar tan lejos de las ciudades, por la noche el cielo se ve muy despejado.'),
             1: ('npc', 'Si sigues por aquí, llegarás a la VÍA ACUÁTICA.|Cuando alcances la VÍA, ve hacia el sur si quieres ir al VALLE de las RUINAS.')},
    signs={0: 'ISLA EXTA|Isla de la fortuna y el saber.'},
),
'KantoSixIsland_Harbor': harbor('SixIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromSix'),
'KantoSixIsland_House': dict(
    src='SixIsland_House_Frlg',
    objects={0: ('npc', 'Aquí la gente joven no encuentra nada de su interés.|Pero éste es un lugar único por la naturaleza y la historia que tiene.|Relájate y disfruta de la estancia.')},
),
'KantoSixIsland_Mart': dict(
    src='SixIsland_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_TIMER_BALL', 'ITEM_NET_BALL', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE', 'ITEM_DREAM_MAIL']),
        1: ('npc', '¡Juega con los POKéMON y vivirás mucho tiempo!|Mira a AGATHA, por ejemplo.|Es el miembro de más edad del ALTO MANDO.|¡A mí me anima a superarme día a día!'),
        2: ('npc', 'Debería escribir alguna CARTA...'),
    },
),
'KantoSixIsland_PokemonCenter_1F': pc1f('KantoSixIsland_PokemonCenter_1F', 'SixIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_SIX_ISLAND', {
    2: ('npc', 'Llevo diez años buscando las RUINAS.|No, mucho más, ¡llevo veinte!|Creo que en esta isla hay algo raro.'),
    3: ('npc', 'Tú ya sabes que hay POKéMON que evolucionan durante el intercambio, ¿no?|¿Y sabes que algunos necesitan un objeto concreto para evolucionar durante el intercambio?'),
}),
'KantoSixIsland_WaterPath': dict(
    src='SixIsland_WaterPath_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_ROSE', 'He llegado hasta aquí dejándome llevar por un agradable aroma.', 'Ganas en encanto cuando muestras la fuerza que tienes.', 'Me gustaría ir al bosque que hay por ahí, pero...|Está lleno de POKéMON del tipo BICHO, y me dan mucho miedo.'),
        1: ('trainer', 'TRAINER_KANTO_EDWARD', 'Practico en secreto para que no me vea nadie.', 'No me habrá visto nadie, ¿no?', 'Como artista, no me gusta que nadie me vea cuando ensayo.'),
        2: ('trainer', 'TRAINER_KANTO_SAMIR', '¿Perdona? ¿Que no te gusta la gente que hace natación como yo?|¡No fastidies!', '¡Vale, me queda claro!', 'Vaya, no he conseguido dejar alto el pabellón de natación...'),
        3: ('trainer', 'TRAINER_KANTO_DENISE', 'Como mi chico está siempre liado, me voy a nadar yo sola.', '¡Sabía que acabaría así!', 'Cuando mi chico está ocupado, me entretengo con los POKéMON que me dio.'),
        4: ('trainer', 'TRAINER_KANTO_MIU', 'MARU: ¡Queridos POKéMON! ¡Vamos a jugar!', 'MARU: ¡Nooooo! ¡Mamiiiiiii!', 'MARU: Cuando pierdo me pongo muy triste...'),
        5: ('trainer', 'TRAINER_KANTO_MIA', 'MÍA: ¡Queridos POKéMON! ¡Vamos a luchar!', 'MÍA: ¡Hay que ver cómo eres! ¡No está bien que ganes!', 'MÍA: Ooooh... Lo siento, queridos POKéMON...'),
        6: ('trainer', 'TRAINER_KANTO_EARL', 'Oye, ¿dónde están las montañas de esta zona?', '¡Me he perdido con tanta lucha!', '¿Hay montañas por aquí o no?'),
        7: ('item', 'ITEM_ELIXIR'), 8: ('item', 'ITEM_DRAGON_SCALE'),
    },
    signs={0: 'Se busca el cuerno perdido.', 4: 'VÍA ACUÁTICA|LLEVA AL VALLE DE LAS RUINAS'},
),
'KantoSixIsland_WaterPath_House1': dict(
    src='SixIsland_WaterPath_House1_Frlg',
    objects={0: ('npc', '¡Me encantan los HERACROSS!|Cuando atrapes uno en el BOSQUEJO, ¡ven a enseñármelo!')},
    signs={0: 'Es una especie de cuadro y está en blanco.|Tiene casillas para anotar cosas.'},
),
'KantoSixIsland_WaterPath_House2': dict(
    src='SixIsland_WaterPath_House2_Frlg',
    objects={0: ('npc', "Yo mido 1'70.|Lo sé, porque mi vecina me midió.")},
),
'KantoSixIsland_RuinValley': dict(
    src='SixIsland_RuinValley_Frlg',
    map_scripts=RUIN_MS, extra_scripts=RUIN_S,  # sin el CIENTÍFICO: estaba plantado delante de la puerta
    objects={
        1: ('trainer', 'TRAINER_KANTO_STANLY', 'Creo que en este mundo quedan misterios por resolver.', 'Mmmm...', 'Creo que también deberías dedicar un tiempo a pensar en la cantidad de cosas que hay por averiguar.'),
        2: ('trainer', 'TRAINER_KANTO_FOSTER', 'Oye, ¿qué te trae hasta aquí?', 'Llevo tanto sin luchar que no tengo reflejos...', 'Hay varias ruinas en ARCHI7.|La mayoría datan de tiempos inmemoriales.'),
        3: ('trainer', 'TRAINER_KANTO_LARRY', 'Dicen que hay misteriosas piedras en esta isla.|Supongo que tendrán algo que ver con las ruinas de aquí.', 'Eh... muy interesante.', 'Las ruinas de ahí...|Dicen que en lo más hondo duerme un POKéMON que retuerce el espacio.'),
        4: ('trainer', 'TRAINER_KANTO_DARYL', '¿Luchar contigo? ¡Ahora mismo!', 'No soporto el sabor de la derrota ante ti...', 'Deberías hacer escalada.'),
        5: ('trainer', 'TRAINER_KANTO_HECTOR', 'Yo me conozco bien toda esta zona.', 'Tampoco es para ponerse así. Puedes preguntarme lo que quieras.', 'La entrada a las ruinas... Tiene unos dibujos extrañísimos grabados.|Y no tengo ni idea de lo que significan.'),
        **{i: BOULDER for i in range(6, 14)},
        14: ('item', 'ITEM_HP_UP'), 15: ('item', 'ITEM_FULL_RESTORE'), 16: ('item', 'ITEM_SUN_STONE'),
    },
),
'KantoSixIsland_DottedHole_1F': dict(src='SixIsland_DottedHole_1F_Frlg', objects={}),
'KantoSixIsland_DottedHole_B1F': dict(src='SixIsland_DottedHole_B1F_Frlg', objects={}),
'KantoSixIsland_DottedHole_B2F': dict(src='SixIsland_DottedHole_B2F_Frlg', objects={}),
'KantoSixIsland_DottedHole_B3F': dict(src='SixIsland_DottedHole_B3F_Frlg', objects={}),
'KantoSixIsland_DottedHole_B4F': dict(src='SixIsland_DottedHole_B4F_Frlg', objects={}),
'KantoSixIsland_DottedHole_SapphireRoom': dict(
    src='SixIsland_DottedHole_SapphireRoom_Frlg', objects={},
    extra_objects=[{'graphics_id': 'OBJ_EVENT_GFX_SPECIES(PALKIA)', 'x': 7, 'y': 8, 'elevation': 3, 'script': 'Leg_EventScript_Palkia', 'flag': 'FLAG_HIDE_LEG_PALKIA'}],
),
'KantoSixIsland_GreenPath': dict(
    src='SixIsland_GreenPath_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_JACLYN', '¿Mmm?...|Me pareció haber elegido mi casa con TELETRANSPORTE, pero... ¿dónde estoy?', '¡Auuuuuch!', 'No sé muy bien dónde estoy...|Debo centrarme en TELETRANSPORTE para volver a mi casa...')},
    signs={0: 'VÍA VERDE|¡Hay que tener respeto hasta por el último seto!', 1: 'VÍA VERDE|HACIA EL BOSQUEJO'},
),
'KantoSixIsland_PatternBush': dict(
    src='SixIsland_PatternBush_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_BETHANY', 'Oye, que me pica la curiosidad, ¿cómo crías a tus POKéMON?', '¡Veo que con mucho cariño!', 'Hay que criarlos con el mismo cariño con el que una madre cría a sus pequeños.'),
        1: ('trainer', 'TRAINER_KANTO_ALLISON', 'Yo me encargo de preservar el entorno natural de los POKéMON.', '¡Para la edad que tienes, eres increíble!', '¡Yo no he dicho que no debas atrapar POKéMON!|Sólo quiero que la gente los críe de forma responsable.'),
        2: ('trainer', 'TRAINER_KANTO_GARRET', 'He atrapado un POKéMON del tipo BICHO que sólo vive por aquí.', 'Je, je, je... ¿No es impresionante mi POKéMON?', 'Hay una chica cerca del arbusto, que mide las fuerzas de HERACROSS.'),
        3: ('trainer', 'TRAINER_KANTO_JONAH', '¿Sabes? Si no uso POKéMON del tipo BICHO, no disfruto los combates.', 'No pasa nada, perder tiene también su encanto.', 'A todo esto, lo del “encanto” lo digo porque hay que saber ganar y perder.|Es como el blanco y el negro, como el día y la noche. ¿No?'),
        4: ('trainer', 'TRAINER_KANTO_VANCE', '¡Mira qué POKéMON del tipo BICHO tengo! ¡Sí, señor!', '¡Me han ganado en plena euforia!', 'La próxima vez, me vengo con mi hermano pequeño.'),
        5: ('trainer', 'TRAINER_KANTO_NASH', '¡Mira al suelo! Qué dibujos más raros... ¿verdad?', '¡Increíble!', 'Los dibujos tan raros del suelo...|¡Se parecen al estampado de la ropa de mi abuelo!'),
        6: ('trainer', 'TRAINER_KANTO_CORDELL', 'Crees que soy inofensivo, ¿eh?', 'Crees que soy débil, ¿no?', 'La gente de ciudad siempre viene dándose demasiados aires...|Aunque a mí no me vendrían mal unos pocos...'),
        7: ('trainer', 'TRAINER_KANTO_DALIA', '¡Mmmm, respira hondo! Qué aire tan puro...', 'Si quieres, puedo enseñarte técnicas de respiración.', 'Espira... Hasta que no te quede aire...|Cuando no puedas espirar más, ¡inspira!|¿No es una sensación de frescor fantástica?'),
        8: ('trainer', 'TRAINER_KANTO_JOANA', 'Me encantan los POKéMON del tipo BICHO. Por eso estoy siempre aquí.|Supongo que no seré la única...', 'No pienso perder la sonrisa. Supongo que no soy la única...', 'Voy a seguir coleccionando POKéMON del tipo BICHO.|Supongo que no soy la única...'),
        9: ('trainer', 'TRAINER_KANTO_RILEY', 'Este sitio es estupendo. Voy a colocar la tienda aquí.', 'Qué paliza...', 'Me quedaré aquí para observar las estrellas.'),
        10: ('trainer', 'TRAINER_KANTO_MARCY', '¡Ay! Creo que me ha picado algo...', 'No ha sido ningún bicho, me he cortado con el césped.', 'Un cortecillo así... Se cura con un poco de saliva.'),
        11: ('trainer', 'TRAINER_KANTO_LAYTON', '¿Has visto algo raro por aquí?', 'Yo que tú, miraría bien por el suelo.', 'Hay sitios en el BOSQUEJO, en los que no crece la hierba.|¿Por qué será?'),
    },
),
'KantoSixIsland_OutcastIsland': dict(
    src='SixIsland_OutcastIsland_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_GRUNT_52', 'Por aquí no hay ni un sólo POKéMON raro. ¡Ni uno!|¡Estoy hasta el gorro de buscar! ¡Te ha tocado pagar el mosqueo, lo siento!', '¡¿Qué?!', 'Tú no has visto ningún POKéMON raro, ¿no?'),
        1: ('trainer', 'TRAINER_KANTO_TYLOR', '¡Qué mala suerte tengo hoy! ¡Igual la cosa cambia si luchamos!', 'Nada, hoy no es mi día.', '¡Pero es que no puedo volver a casa con las manos vacías!'),
        2: ('trainer', 'TRAINER_KANTO_MYMO', 'Ufff... Ufff...|Vengo nadando desde el PUERTO de ISLA EXTA sin parar.', 'Ufff... Ufff...', 'Voy por la mitad... Y ya no puedo más...'),
        3: ('trainer', 'TRAINER_KANTO_NICOLE', 'No es fácil sacar POKéMON mientras se nada, ¿lo sabías?', 'He perdido, pero seguro que nadando no me ganas.', '¿Vas a la isla que hay al norte? Yo no vi nada de interés.'),
        4: ('trainer', 'TRAINER_KANTO_AVA', 'ALI: ¡Vamos a echarnos un combate disfrutando de la brisa marina!', 'ALI: ¡Eres increíble! ¡Además no te hace falta nadie de apoyo!', 'ALI: Prefiero mil veces el mar antes que la piscina.'),
        5: ('trainer', 'TRAINER_KANTO_GEB', 'ROS: Hermanita, ¡ayuda! ¡Lucha conmigo!', 'ROS: Hermanita, ¡qué fuerte es!', 'ROS: Yo me agarro a mi hermanita, porque no hago pie.'),
        6: ('item', 'ITEM_PP_UP'),
    },
),
'KantoSixIsland_AlteringCave': dict(src='SixIsland_AlteringCave_Frlg', objects={}),
# ================================================================ ISLA SÉTIMA
'KantoSevenIsland': dict(
    src='SevenIsland_Frlg',
    objects={0: ('npc', 'Antes enseñaba DANZA ESPADA a los POKéMON.|Ahora el TUTOR de MOVIMIENTOS de ISLA SECUNDA se los enseña todos. ¡Qué competencia!'),
             1: ('npc', 'A estas islas las llamamos ARCHI7 porque son siete, je.|O, por lo menos, es lo que la gente joven cree.|Pero en realidad es porque las islas se crearon en siete días.'),
             2: ('npc', 'Esta isla es prácticamente virgen, apenas ha sufrido modificaciones.|Por ello, es peligroso y difícil hacer escalada por aquí.')},
    signs={0: 'ISLA SÉTIMA|Isla de aventura infinita.'},
),
'KantoSevenIsland_Harbor': harbor('SevenIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromSeven'),
'KantoSevenIsland_House_Room1': dict(
    src='SevenIsland_House_Room1_Frlg',
    objects={0: ('npc', 'Ahora no lo aparento, pero cuando era más joven...|Iba volando de aquí para allá, desafiando a los ENTRENADORES con los que me encontraba.|Ahora, me conformo recordando viejos tiempos y viendo combates.')},
    signs={0: 'Alrededor de la caja hay corriente...'},
),
'KantoSevenIsland_House_Room2': dict(src='SevenIsland_House_Room2_Frlg', objects={}),
'KantoSevenIsland_Mart': dict(
    src='SevenIsland_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_QUICK_BALL', 'ITEM_DUSK_BALL', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_MAX_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', 'Los POKéMON tienen su propia personalidad, como cualquiera.|Mi PIKACHU, por ejemplo, tiene una naturaleza ACTIVA, y realmente no para.'),
        2: ('npc', 'Tengo que pescar en ISLA SÉTIMA.|Es la que me falta para completar mi ruta por ARCHI7.|Pero antes, voy a hacerme con unas cuantas POKé BALLS.'),
        3: ('npc', 'Bueno, ya lo tengo todo para explorar las RUINAS.'),
    },
),
'KantoSevenIsland_PokemonCenter_1F': pc1f('KantoSevenIsland_PokemonCenter_1F', 'SevenIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_SEVEN_ISLAND', {
    1: ('npc', 'En la isla, ocurren distintas cosas según las conexiones.|¿Que qué son las conexiones?|Eso tendrás que descubrirlo sin ayuda de nadie.'),
    2: ('npc', '¿Has venido a bordo del SURCAMAR?|Creo que en total hay diez barcos rápidos de esos.|Pero no sé las rutas que cubren.'),
    3: ('npc', 'La TORRE DESAFÍO está cerrada por obras.|¡Qué rabia! Con lo que me apetecía ir...'),
}),
'KantoSevenIsland_TrainerTower': dict(
    src='SevenIsland_TrainerTower_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_DARIO', 'He notado que te acercabas.', 'Me rindo...', 'Siento que te vas a encontrar con mucha gente.|Establecerás cierta conexión mediante una extraña fuerza.'),
        1: ('trainer', 'TRAINER_KANTO_RODETTE', 'En alguna parte de esta isla, hay extraños POKéMON durmiendo.', '¡Tú sí que sabes entrenar POKéMON!', 'En alguna parte de esta isla, hay extraños POKéMON durmiendo.|¿Te estarán esperando?'),
    },
    signs={3: 'TORRE DESAFÍO|Cerrada por obras. ¡Disculpen las molestias!', 4: 'HACIA LA TORRE DESAFÍO'},
),
'KantoSevenIsland_SevaultCanyon_Entrance': dict(
    src='SevenIsland_SevaultCanyon_Entrance_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_MIAH', '¡Voy a acabar contigo en un abrir y cerrar de ojos!', '¡Ufff... demasiado para mí!', '¿Cómo? ¿Que las apariencias engañan?|¡Eh, es parte de mi estrategia!'),
        1: ('trainer', 'TRAINER_KANTO_EVE', 'ELE: Yo formo equipo con RUS para luchar.', 'ELE: Pues hemos perdido RUS y yo, je.', 'ELE: Tengo que entrenarme más con RUS.'),
        2: ('trainer', 'TRAINER_KANTO_JON', 'RUS: Cuando estoy con ELE, creo que no voy a perder nunca.', 'RUS: Cuando estoy con ELE, no tengo sensación de derrota.', 'RUS: Cuando estoy con ELE, me da igual ganar o perder.|¡Es una sensación inexplicable!'),
        3: ('trainer', 'TRAINER_KANTO_NICOLAS', 'Esta isla tiene una extensión muy particular, no es fácil patrullar.', 'Vaya...', 'Los ENTRENADORES de ciudad, como tú, deben de ser fuertes.'),
        4: ('trainer', 'TRAINER_KANTO_MADELINE', '¡La gente que se pasa con los POKéMON se las ve conmigo!', '¡Tú te portas como debe ser!', 'Si tratas a los POKéMON con amabilidad, reaccionarán bien.'),
        5: ('trainer', 'TRAINER_KANTO_MASON', '¡Hola, cara de bola! ¿Eres de mi club de fans?', 'O sea, que de fan nada...|Pues ¿qué le vamos a hacer? ¿Y si te canto un poco?', 'Oye el boom, boom...|Oye el boom, boom, boom, de mis POKéMON, ven y dime tú, no me digas no...'),
    },
    signs={1: 'ENTRADA AL CAÑÓN SÉTANO|Se ruega a los ENTRENADORES respetar la vegetación del CAÑÓN.'},
),
'KantoSevenIsland_SevaultCanyon': dict(
    src='SevenIsland_SevaultCanyon_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_CYNDY', '¡Estoy realmente en forma!', '¿Mmm? Aquí hay algo que falla...', 'Así no puedo presentarme a la TORRE DESAFÍO...'),
        1: ('trainer', 'TRAINER_KANTO_EVAN', 'Da igual que tengas los POKéMON más fuertes...|¡Lo importante es saber cómo tratarlos!', 'Sabes bien lo que haces...', 'Hay mucho ENTRENADOR por ahí suelto con POKéMON increíbles y sin idea de cómo hay que tratarlos.|Antes de entrenar POKéMON, son los propios ENTRENADORES los que deben crecer como personas.'),
        2: ('trainer', 'TRAINER_KANTO_JACKSON', 'Yo protejo el medio ambiente y él me protege a mí.', '¡Buah, eres fuerte! ¿Y a mí quién me protege ahora?', 'Visto desde las estrellas, nuestro planeta es un granito de arena.|Y debemos proteger ese granito de arena por el bien de todos.'),
        3: ('trainer', 'TRAINER_KANTO_KATELYN', 'Tienes unos zapatos muy llamativos.', '¡Cualquiera diría que eres tan fuerte! ¡No lo aparentas!', '¿Te ha comprado tu mamá esas DEPORTIVAS tan chulas?|¡Debe de adorarte!'),
        4: ('trainer', 'TRAINER_KANTO_LEROY', '¡Pareces fuerte! ¡Vamos a luchar, anda!', '¡Lo sabía! ¡Sabía que eras increíble!', 'La forma de luchar que tienes dice mucho de ti.|¡Gracias!'),
        5: ('trainer', 'TRAINER_KANTO_MICHELLE', 'He recibido la mejor educación para tener la fuerza que tengo.|¡No pienso perder ante nadie!', 'Gracias, ya no tengo la presión de antes.', 'La cosa más mínima, me ponía de mal humor.|Ahora, con respirar hondo, se me pasa.'),
        6: ('trainer', 'TRAINER_KANTO_LEX', 'LINO: Mi adorada ABA, ¡no hay nadie que pueda con nosotros!', 'LINO: Me parece que he bajado la guardia...', 'LINO: Creo que ha sido una buena experiencia para ABA. Gracias.'),
        7: ('trainer', 'TRAINER_KANTO_NYA', 'ABA: Me esforzaré mucho para no defraudar a mi maestro LINO.', 'ABA: Oooh... Lo siento...', 'ABA: Creo que voy a necesitar que LINO me tutele y me oriente más...|LINO, ¿te parece bien?...'),
        **{i: ROCK for i in (8, 10, 11, 12, 13, 15)}, 9: BOULDER, 14: BOULDER,
        16: ('item', 'ITEM_KINGS_ROCK'), 17: ('item', 'ITEM_MAX_ELIXIR'), 18: ('item', 'ITEM_NUGGET'),
        19: ('npc', 'En este cañón entreno cada día.|Más al sur están las RUINAS SETE. Allí viven unos POKéMON con forma de letra.'),
    },
    signs={1: 'CAÑÓN SÉTANO|HACIA LAS RUINAS SETE'},
),
'KantoSevenIsland_SevaultCanyon_House': dict(
    src='SevenIsland_SevaultCanyon_House_Frlg',
    objects={0: ('npc', '¡A bailar el baile de CHANSEY, a bailar!|¡Baila tú también! ¡A bailar, a bailar!|... ... ... ... ... ...|¡Ja, ja, ja! ¡Ahora estáis más animados! ¡Qué bien!'),
             1: ('npc', 'CHANSEY: ¡Chansi, chansi!'),
             2: ('item', 'ITEM_LUCKY_PUNCH')},
),
'KantoSevenIsland_SevaultCanyon_TanobyKey': dict(src='SevenIsland_SevaultCanyon_TanobyKey_Frlg', objects={i: BOULDER for i in range(7)}),
'KantoSevenIsland_TanobyRuins': dict(
    src='SevenIsland_TanobyRuins_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_BRANDON', '¿Sabes algo de esta cámara de piedra?', 'Oye, tampoco había que recurrir a la fuerza.', 'Las RUINAS SETE tienen unos 1.500 años.|Pero nadie ha conseguido averiguar cuál es su razón de ser.'),
        1: ('trainer', 'TRAINER_KANTO_BENJAMIN', 'Dicen que aquí dentro duerme un mítico POKéMON.', 'A mí lo de los combates no se me da bien.', 'Yo he oído que hay otras ruinas como éstas.|¿Serán lugares de descanso de otros míticos POKéMON?'),
        2: ('trainer', 'TRAINER_KANTO_EDNA', 'CLEN está enseñándome a pintar.', 'Igual nos llaman la atención por haber hecho tanto ruido.', 'Yo quería pintar un edificio antiguo.|Por eso me trajo CLEN hasta aquí.'),
        3: ('trainer', 'TRAINER_KANTO_CLIFFORD', 'Hoy, como complemento a la clase, hemos venido a visitar la cámara.', 'Qué barbaridad...', 'Así que tú estudias a los POKéMON por tu cuenta...|La verdad es que es digno de admiración...'),
    },
),
**{f'KantoSevenIsland_TanobyRuins_{c}Chamber': dict(src=f'SevenIsland_TanobyRuins_{c}Chamber_Frlg', objects={})
   for c in ('Dilford', 'Liptoo', 'Monean', 'Rixy', 'Scufib', 'Viapois', 'Weepth')},
}

TRAINERS = [
    # ISLA EXTA
    _t('TRAINER_KANTO_ROSE', 'ROSA', 'Aroma Lady Frlg', 'Aroma Lady Frlg', 72, ['Vileplume', 'Bellossom', 'Roserade'], f=True),
    _t('TRAINER_KANTO_EDWARD', 'EDUARDO', 'Juggler Frlg', 'Juggler Frlg', 72, ['Mr. Mime', 'Hypno', 'Electrode']),
    _t('TRAINER_KANTO_SAMIR', 'SAMEL', 'Swimmer M', 'Swimmer M', 72, ['Gyarados', 'Kingdra', 'Tentacruel']),
    _t('TRAINER_KANTO_DENISE', 'DESIRÉ', 'Swimmer F', 'Swimmer F', 72, ['Starmie', 'Milotic', 'Lanturn'], f=True),
    _t('TRAINER_KANTO_MIU', 'MARU', 'Twins Frlg', 'Twins Frlg', 72, ['Clefable', 'Wigglytuff'], f=True),
    _t('TRAINER_KANTO_MIA', 'MÍA', 'Twins Frlg', 'Twins Frlg', 72, ['Pikachu', 'Raichu'], f=True),
    _t('TRAINER_KANTO_EARL', 'VÍCTOR', 'Hiker', 'Hiker', 73, ['Golem', 'Steelix', 'Rhyperior']),
    _t('TRAINER_KANTO_STANLY', 'SILVANO', 'Hiker', 'Hiker', 72, ['Graveler', 'Golem', 'Onix', 'Probopass']),
    _t('TRAINER_KANTO_FOSTER', 'FAUSTO', 'Hiker', 'Hiker', 72, ['Machamp', 'Golem', 'Donphan']),
    _t('TRAINER_KANTO_LARRY', 'LEANDRO', 'Hiker', 'Hiker', 73, ['Rhydon', 'Marowak', 'Sudowoodo']),
    _t('TRAINER_KANTO_DARYL', 'CIPRI', 'Hiker', 'Hiker', 73, ['Steelix', 'Gigalith', 'Golem']),
    _t('TRAINER_KANTO_HECTOR', 'HÉCTOR', 'Pokemaniac', 'Pokemaniac', 73, ['Rhyperior', 'Kangaskhan', 'Tyranitar']),
    _t('TRAINER_KANTO_JACLYN', 'JACINTA', 'Psychic', 'Psychic F Frlg', 72, ['Alakazam', 'Xatu', 'Espeon'], f=True),
    _t('TRAINER_KANTO_BETHANY', 'MARISA', 'Pkmn Breeder Frlg', 'Pokemon Breeder Frlg', 72, ['Blissey', 'Togekiss', 'Ampharos'], f=True),
    _t('TRAINER_KANTO_ALLISON', 'ARACELI', 'Pkmn Breeder Frlg', 'Pokemon Breeder Frlg', 72, ['Bellossom', 'Azumarill', 'Miltank'], f=True),
    _t('TRAINER_KANTO_GARRET', 'GABRIEL', 'Bug Catcher', 'Bug Catcher', 72, ['Heracross', 'Scizor', 'Pinsir']),
    _t('TRAINER_KANTO_JONAH', 'JONÁS', 'Bug Catcher', 'Bug Catcher', 72, ['Ledian', 'Ariados', 'Yanmega', 'Forretress']),
    _t('TRAINER_KANTO_VANCE', 'VAN', 'Bug Catcher', 'Bug Catcher', 72, ['Beedrill', 'Butterfree', 'Venomoth']),
    _t('TRAINER_KANTO_NASH', 'NEMO', 'Youngster', 'Youngster Frlg', 72, ['Arcanine', 'Sandslash', 'Primeape']),
    _t('TRAINER_KANTO_CORDELL', 'JUACO', 'Youngster', 'Youngster Frlg', 72, ['Nidoking', 'Fearow', 'Raticate']),
    _t('TRAINER_KANTO_DALIA', 'DALILA', 'Lass Frlg', 'Lass Frlg', 72, ['Jumpluff', 'Clefable', 'Granbull'], f=True),
    _t('TRAINER_KANTO_JOANA', 'SONIA', 'Lass Frlg', 'Lass Frlg', 72, ['Butterfree', 'Ledian', 'Volbeat', 'Illumise'], f=True),
    _t('TRAINER_KANTO_RILEY', 'RAÚL', 'Camper', 'Camper', 72, ['Ursaring', 'Arcanine', 'Sandslash']),
    _t('TRAINER_KANTO_MARCY', 'MARCELA', 'Picnicker', 'Picnicker', 72, ['Meganium', 'Vileplume', 'Sunflora'], f=True),
    _t('TRAINER_KANTO_LAYTON', 'LANTEO', 'Ruin Maniac Frlg', 'Ruin Maniac Frlg', 73, ['Golem', 'Claydol', 'Rhyperior']),
    simple('TRAINER_KANTO_GRUNT_52', 'SOLDADO', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', 72, ['Houndoom', 'Crobat', 'Muk', 'Weezing'], music='Suspicious'),
    _t('TRAINER_KANTO_TYLOR', 'TONIO', 'Fisherman Frlg', 'Fisherman Frlg', 72, ['Gyarados', 'Kingler', 'Quagsire', 'Seaking']),
    _t('TRAINER_KANTO_MYMO', 'JUAN', 'Swimmer M', 'Swimmer M', 72, ['Starmie', 'Golduck', 'Poliwrath']),
    _t('TRAINER_KANTO_NICOLE', 'NICOLASA', 'Swimmer F', 'Swimmer F', 72, ['Lapras', 'Dewgong', 'Vaporeon'], f=True),
    _t('TRAINER_KANTO_AVA', 'ALI', 'Sis And Bro', 'Sis And Bro', 72, ['Lapras', 'Starmie'], f=True),
    _t('TRAINER_KANTO_GEB', 'ROS', 'Sis And Bro', 'Sis And Bro', 72, ['Kingdra', 'Golduck']),
    # ISLA SÉTIMA
    _t('TRAINER_KANTO_DARIO', 'FERMÍN', 'Psychic', 'Psychic M', 73, ['Alakazam', 'Slowbro', 'Gallade']),
    _t('TRAINER_KANTO_RODETTE', 'ROSANA', 'Psychic', 'Psychic F Frlg', 73, ['Gardevoir', 'Espeon', 'Bronzong'], f=True),
    _t('TRAINER_KANTO_MIAH', 'JAZMÍN', 'Aroma Lady Frlg', 'Aroma Lady Frlg', 73, ['Venusaur', 'Meganium', 'Lilligant'], f=True),
    _t('TRAINER_KANTO_EVE', 'ELE', 'Young Couple Frlg', 'Young Couple Frlg', 73, ['Ninetales', 'Lopunny'], f=True),
    _t('TRAINER_KANTO_JON', 'RUS', 'Young Couple Frlg', 'Young Couple Frlg', 73, ['Arcanine', 'Lucario']),
    _t('TRAINER_KANTO_NICOLAS', 'NICOLÁS', 'Pkmn Ranger Frlg', 'Pokemon Ranger M Frlg', 73, ['Tauros', 'Exeggutor', 'Venusaur']),
    _t('TRAINER_KANTO_MADELINE', 'MIRANDA', 'Pkmn Ranger Frlg', 'Pokemon Ranger F Frlg', 73, ['Bellossom', 'Ninetales', 'Blissey'], f=True),
    _t('TRAINER_KANTO_MASON', 'MARIANO', 'Juggler Frlg', 'Juggler Frlg', 73, ['Electrode', 'Magnezone', 'Mr. Mime', 'Porygon2']),
    _t('TRAINER_KANTO_CYNDY', 'CECILIA', 'Crush Girl Frlg', 'Crush Girl Frlg', 74, ['Machamp', 'Hitmonlee', 'Lucario'], f=True),
    _t('TRAINER_KANTO_EVAN', 'BLASCO', 'Tamer Frlg', 'Tamer Frlg', 74, ['Arbok', 'Sandslash', 'Ursaring', 'Arcanine']),
    _t('TRAINER_KANTO_JACKSON', 'JOAQUÍN', 'Pkmn Ranger Frlg', 'Pokemon Ranger M Frlg', 74, ['Skarmory', 'Golem', 'Donphan']),
    _t('TRAINER_KANTO_KATELYN', 'CATALINA', 'Pkmn Ranger Frlg', 'Pokemon Ranger F Frlg', 74, ['Chansey', 'Tauros', 'Marowak'], f=True),
    _t('TRAINER_KANTO_LEROY', 'LORENZO', 'Cooltrainer', 'Cooltrainer M', 75, ['Tyranitar', 'Salamence', 'Metagross', 'Gyarados']),
    _t('TRAINER_KANTO_MICHELLE', 'MICAELA', 'Cooltrainer', 'Cooltrainer F', 75, ['Dragonite', 'Gardevoir', 'Milotic', 'Togekiss'], f=True),
    _t('TRAINER_KANTO_LEX', 'LINO', 'Cool Couple Frlg', 'Cool Couple Frlg', 75, ['Nidoking', 'Garchomp', 'Aerodactyl']),
    _t('TRAINER_KANTO_NYA', 'ABA', 'Cool Couple Frlg', 'Cool Couple Frlg', 75, ['Nidoqueen', 'Kingdra', 'Ninetales'], f=True),
    _t('TRAINER_KANTO_BRANDON', 'BARTOLO', 'Ruin Maniac Frlg', 'Ruin Maniac Frlg', 74, ['Golem', 'Claydol', 'Omastar', 'Kabutops']),
    _t('TRAINER_KANTO_BENJAMIN', 'BENJAMÍN', 'Ruin Maniac Frlg', 'Ruin Maniac Frlg', 74, ['Rhyperior', 'Aerodactyl', 'Steelix']),
    _t('TRAINER_KANTO_EDNA', 'ELSA', 'Painter Frlg', 'Painter Frlg', 74, ['Smeargle', 'Smeargle', 'Smeargle'], f=True),
    simple('TRAINER_KANTO_CLIFFORD', 'CLEN', 'Gentleman Frlg', 'Gentleman Frlg', 75, ['Arcanine', 'Persian', 'Ninetales', 'Kangaskhan']),
]

ALTERING = ['ZUBAT', 'GOLBAT', 'MAREEP', 'PINECO', 'HOUNDOUR', 'TEDDIURSA', 'AIPOM', 'SHUCKLE', 'STANTLER', 'SMEARGLE', 'CROBAT', 'HOUNDOOM']
DOTTED = ['NATU', 'XATU', 'DROWZEE', 'HYPNO', 'KADABRA', 'GIRAFARIG', 'WOBBUFFET', 'GOLBAT', 'XATU', 'BRONZONG', 'ALAKAZAM', 'CROBAT']
UNOWN = ['UNOWN'] * 12
CANYON = ['MAROWAK', 'SKARMORY', 'TAUROS', 'GOLEM', 'RHYDON', 'DONPHAN', 'GLIGAR', 'CHANSEY', 'PUPITAR', 'GLISCOR', 'KANGASKHAN', 'TYRANITAR']
SEA67 = ['TENTACRUEL', 'LAPRAS', 'MANTINE', 'KINGDRA', 'STARMIE']

WILD = [
    surf('MAP_KANTO_SIX_ISLAND', 'gKantoSixIsland', SEA67, 70),
    dict(wild('MAP_KANTO_SIX_ISLAND_WATER_PATH', 'gKantoSixIsland_WaterPath',
              ['PERSIAN', 'GOLDUCK', 'SLOWBRO', 'SPINARAK', 'ARIADOS', 'HOPPIP', 'JUMPLUFF', 'PSYDUCK', 'MEOWTH', 'ARIADOS', 'SLOWKING', 'GIRAFARIG'], 70),
         **surf('MAP_KANTO_SIX_ISLAND_WATER_PATH', 'gKantoSixIsland_WaterPath', SEA67, 70)),
    dict(wild('MAP_KANTO_SIX_ISLAND_RUIN_VALLEY', 'gKantoSixIsland_RuinValley',
              ['NATU', 'XATU', 'YANMA', 'WOOPER', 'QUAGSIRE', 'MARILL', 'AZUMARILL', 'SPINARAK', 'YANMEGA', 'XATU', 'SLOWKING', 'SUDOWOODO'], 71),
         **surf('MAP_KANTO_SIX_ISLAND_RUIN_VALLEY', 'gKantoSixIsland_RuinValley', SEA67, 71)),
    *[wild(f'MAP_KANTO_SIX_ISLAND_DOTTED_HOLE_{f}', f'gKantoSixIsland_DottedHole_{f}', DOTTED, 71 + i, rate=7)
      for i, f in enumerate(['1F', 'B1F', 'B2F', 'B3F', 'B4F'])],
    dict(wild('MAP_KANTO_SIX_ISLAND_GREEN_PATH', 'gKantoSixIsland_GreenPath',
              ['PSYDUCK', 'GOLDUCK', 'HOPPIP', 'SKIPLOOM', 'JUMPLUFF', 'SLOWPOKE', 'SLOWBRO', 'MEOWTH', 'PERSIAN', 'JUMPLUFF', 'SLOWKING', 'GIRAFARIG'], 70),
         **surf('MAP_KANTO_SIX_ISLAND_GREEN_PATH', 'gKantoSixIsland_GreenPath', SEA67, 70)),
    wild('MAP_KANTO_SIX_ISLAND_PATTERN_BUSH', 'gKantoSixIsland_PatternBush',
         ['HERACROSS', 'LEDIAN', 'ARIADOS', 'BEEDRILL', 'BUTTERFREE', 'YANMA', 'PINSIR', 'SCYTHER', 'HERACROSS', 'FORRETRESS', 'SCIZOR', 'HERACROSS'], 71),
    surf('MAP_KANTO_SIX_ISLAND_OUTCAST_ISLAND', 'gKantoSixIsland_OutcastIsland', SEA67, 71),
    wild('MAP_KANTO_SIX_ISLAND_ALTERING_CAVE', 'gKantoSixIsland_AlteringCave', ALTERING, 70, rate=7),
    wild('MAP_KANTO_SEVEN_ISLAND', 'gKantoSevenIsland',
         ['FEAROW', 'SPEAROW', 'MEOWTH', 'PERSIAN', 'SNUBBULL', 'GRANBULL', 'SLUGMA', 'MAGCARGO', 'HITMONTOP', 'FEAROW', 'GRANBULL', 'PERSIAN'], 71),
    dict(wild('MAP_KANTO_SEVEN_ISLAND_TRAINER_TOWER', 'gKantoSevenIsland_TrainerTower',
              ['FEAROW', 'PERSIAN', 'GRANBULL', 'MAGCARGO', 'HITMONTOP', 'TAUROS', 'MILTANK', 'GRANBULL', 'FEAROW', 'PERSIAN', 'HITMONTOP', 'MAGCARGO'], 72),
         **surf('MAP_KANTO_SEVEN_ISLAND_TRAINER_TOWER', 'gKantoSevenIsland_TrainerTower', SEA67, 72)),
    wild('MAP_KANTO_SEVEN_ISLAND_SEVAULT_CANYON_ENTRANCE', 'gKantoSevenIsland_SevaultCanyon_Entrance', CANYON, 72),
    wild('MAP_KANTO_SEVEN_ISLAND_SEVAULT_CANYON', 'gKantoSevenIsland_SevaultCanyon', CANYON, 73),
    surf('MAP_KANTO_SEVEN_ISLAND_TANOBY_RUINS', 'gKantoSevenIsland_TanobyRuins', SEA67, 72),
    *[wild(f'MAP_KANTO_SEVEN_ISLAND_TANOBY_RUINS_{c.upper()}_CHAMBER', f'gKantoSevenIsland_TanobyRuins_{c}Chamber', UNOWN, 50, rate=7)
      for c in ('Dilford', 'Liptoo', 'Monean', 'Rixy', 'Scufib', 'Viapois', 'Weepth')],
]

HEAL = [
    {'id': f'HEAL_LOCATION_KANTO_{n}_ISLAND', 'map': f'MAP_KANTO_{n}_ISLAND', 'x': x, 'y': y,
     'respawn_map': f'MAP_KANTO_{n}_ISLAND_POKEMON_CENTER_1F', 'respawn_npc': f'LOCALID_KANTO_{n}_ISLAND_POKEMON_CENTER_1F_NURSE'}
    for n, x, y in [('SIX', 11, 12), ('SEVEN', 12, 4)]
]
