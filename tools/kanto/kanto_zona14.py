# Kanto (postgame), tanda 14: ISLAS SETE 4-5 (ISLA QUARTA e ISLA INTA).
# Textos: los oficiales de RojoFuego en español (pokefirered, rama pret_europe), adaptados al postgame:
# sin las escenas de LORELEI en la CUEVA GLACIADA ni la búsqueda de CONSU; el ALMACÉN ROCKET está abierto.
from kanto_maps import simple
from kanto_zona3 import wild, pc
from kanto_zona6 import surf
from kanto_zona13 import harbor, pc1f, ROCK, CUT, _t

# Puerta del ALMACÉN ROCKET siempre abierta (en RojoFuego hacían falta dos contraseñas).
MEADOW_MS = '\tmap_script MAP_SCRIPT_ON_LOAD, KantoFiveIsland_Meadow_OnLoad\n'
MEADOW_S = '''KantoFiveIsland_Meadow_OnLoad::
	setmetatile 12, 21, METATILE_SeviiIslands45_RocketWarehouseDoor_Unlocked, 1
	end
'''

DOLL = '¡Qué cantidad de MUÑECOS POKéMON de peluche!'

MAPS = {
# ================================================================ ISLA QUARTA
'KantoFourIsland': dict(
    src='FourIsland_Frlg',
    objects={
        0: ('script', 'Route117_EventScript_DaycareMan'),  # comparte la GUARDERÍA con la de la RUTA 117
        5: ('npc', 'LORELEI ha vuelto.|Creo que la vida de la ciudad le resultaba demasiado estresante...'),
        6: ROCK,
        7: ('item', 'ITEM_STAR_PIECE'), 8: ('item', 'ITEM_STARDUST'),
        10: ('npc', '¡Uyyy, qué fresquito!|Me he hecho un granizado con hielo de la CUEVA GLACIADA.|¡Está fresquito y riquísimo!'),
        11: ('npc', '¡Me has encontrado! ¡No se lo digas a LORELEI!|¿Sabías que LORELEI tiene un montón de muñecos de peluche?|¡Cada vez que vuelve a ISLA QUARTA, aumenta la colección!'),
    },
    signs={0: 'ISLA QUARTA|La isla cálida, azul y rara.', 3: 'CASA DE LORELEI'},
),
'KantoFourIsland_Harbor': harbor('FourIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromFour'),
'KantoFourIsland_House1': dict(
    src='FourIsland_House1_Frlg',
    objects={0: ('npc', 'Antes enseñaba GOLPE CUERPO a los POKéMON.|Pero los tuyos ya pegan más fuerte que cualquier cosa que yo sepa.'),
             1: ('npc', '¡Hala, qué golpe! ¡Qué fuerza tienes!')},
),
'KantoFourIsland_House2': dict(
    src='FourIsland_House2_Frlg',
    objects={0: ('npc', 'Me encantan los ENTRENADORES que lo coleccionan todo.|¿Has completado ya la POKéDEX? ¡Ánimo, que tú puedes!')},
),
'KantoFourIsland_PokemonDayCare': dict(
    src='FourIsland_PokemonDayCare_Frlg',
    objects={0: ('npc', 'Soy la ENCARGADA de la GUARDERÍA.|Trabajamos con la GUARDERÍA de la RUTA 117, en HOENN.|Los POKéMON que dejes allí, mi marido los vigila también desde aquí. ¡Si hay un HUEVO, te lo dará él!')},
),
'KantoFourIsland_LoreleisHouse': dict(
    src='FourIsland_LoreleisHouse_Frlg',
    objects={0: ('npc', 'LORELEI: ¿Tú eres el CAMPEÓN de HOENN?|Cuando no estoy en la LIGA POKéMON, vuelvo a la isla en la que nací.|Si ocurriera algo aquí y no me enterase, me sentiría responsable.'),
             **{i: ('npc', DOLL) for i in range(1, 15)}},
),
'KantoFourIsland_Mart': dict(
    src='FourIsland_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_DUSK_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE', 'ITEM_REVIVE',
                     'ITEM_FULL_HEAL', 'ITEM_ICE_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', 'En esta tienda se vende de todo para la CUEVA GLACIADA.|¡No te olvides del ANTIHIELO!'),
        2: ('npc', 'En realidad, ARCHI7 está en una zona cálida.|Pero hay una excepción de la que quiero hablarte.|La CUEVA GLACIADA es un lugar frío por el POKéMON que la habita.'),
    },
),
'KantoFourIsland_PokemonCenter_1F': pc1f('KantoFourIsland_PokemonCenter_1F', 'FourIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_FOUR_ISLAND', {
    1: ('npc', 'En la CUEVA GLACIADA hay un POKéMON raro del tipo HIELO.|Aquí viene mucha gente para verlo.'),
    2: ('npc', '¿Cómo? ¿Un HUEVO POKéMON? Ni idea...|Eh..., sí, espera, los ENCARGADOS de la GUARDERÍA comentaron algo sobre eso.|Dijeron que habían encontrado HUEVOS en la propia GUARDERÍA.'),
    3: ('npc', '¡Pero bueno!|¿Que aún no ha llegado el nuevo DIARIO POKéMON a esta isla?'),
}),
'KantoFourIsland_IcefallCave_Entrance': dict(src='FourIsland_IcefallCave_Entrance_Frlg', objects={}),
'KantoFourIsland_IcefallCave_1F': dict(src='FourIsland_IcefallCave_1F_Frlg', objects={0: ('item', 'ITEM_ULTRA_BALL'), 1: ('item', 'ITEM_HM07')}),
'KantoFourIsland_IcefallCave_B1F': dict(src='FourIsland_IcefallCave_B1F_Frlg', objects={0: ('item', 'ITEM_FULL_RESTORE'), 1: ('item', 'ITEM_NEVER_MELT_ICE')}),
'KantoFourIsland_IcefallCave_Back': dict(src='FourIsland_IcefallCave_Back_Frlg', objects={}),
# ================================================================ ISLA INTA
'KantoFiveIsland': dict(
    src='FiveIsland_Frlg',
    objects={0: ('npc', 'Últimamente ha habido mucho movimiento por aquí...|Y la pesca no ha sido buena... Mmmm...'),
             1: ('npc', 'Uf, qué rollo, yo quería jugar en el PRADO...|Pero han puesto un raro edificio en medio y ya no hay dónde jugar.'),
             2: CUT},
    signs={0: 'ISLA INTA|Isla que marca el paso del tiempo.'},
),
'KantoFiveIsland_Harbor': harbor('FiveIsland_Harbor_Frlg', 'KantoSeagallop_EventScript_FromFive'),
'KantoFiveIsland_House1': dict(
    src='FiveIsland_House1_Frlg',
    objects={0: ('npc', 'Que no comprara nada de cena hoy, que no me preocupara.|Eso fue lo que me dijo mi marido al irse a pescar esta mañana.|No sé yo si me puedo fiar mucho teniendo en cuenta la hora que es...')},
),
'KantoFiveIsland_House2': dict(
    src='FiveIsland_House2_Frlg',
    objects={0: ('npc', 'El PRADO ha pertenecido a nuestra familia durante generaciones.|Tendría que haber aprovechado para construir una mansión gigante.|Mejor eso, a tener a la gentuza pisoteándolo a sus anchas.')},
),
'KantoFiveIsland_PokemonCenter_1F': pc1f('KantoFiveIsland_PokemonCenter_1F', 'FiveIsland_PokemonCenter_1F_Frlg', 'HEAL_LOCATION_KANTO_FIVE_ISLAND', {
    1: ('npc', '¿Quieres atrapar a todos los POKéMON que te encuentres?|¡Qué increíble!... ¡Oye, pues avísame si atrapas alguno fuerte!'),
    2: ('npc', 'Voy a preparar una comida para una persona muy importante.'),
}),
'KantoFiveIsland_Meadow': dict(
    src='FiveIsland_Meadow_Frlg',
    map_scripts=MEADOW_MS, extra_scripts=MEADOW_S,
    objects={
        0: ('trainer', 'TRAINER_KANTO_GRUNT_51', 'Aunque me ganaras, estarías perdiendo el tiempo.', '¡Agggrrr! ¡Qué fastidio!', 'Bueno, de todas formas no te servirá de nada entrar en el ALMACÉN.'),
        1: ('trainer', 'TRAINER_KANTO_GRUNT_49', '¡Ésta es una zona privada! ¡Fuera de aquí!', '¿Por qué me pasa esto a mí?', 'Aquí no tienes nada que hacer. ¡Vete a casa!'),
        2: ('trainer', 'TRAINER_KANTO_GRUNT_50', 'Esto no es más que nuestro ALMACÉN.|No entiendo qué te trae por aquí.', 'No entiendo cómo he podido perder...', '¿Tienes curiosidad por ver qué hay en el ALMACÉN?|Yo creo que es mejor que no lo sepas. Por tu propio bien...'),
        3: CUT, 4: CUT,
        5: ('item', 'ITEM_MAX_POTION'), 6: ('item', 'ITEM_PP_UP'),
    },
    signs={0: 'La puerta del ALMACÉN está abierta. Alguien se ha dejado las contraseñas puestas.'},
),
'KantoFiveIsland_RocketWarehouse': dict(
    src='FiveIsland_RocketWarehouse_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_GRUNT_47', '¿Has venido hasta aquí sabiendo que era el ALMACÉN ROCKET?', 'Pero bueno, ¿tú qué te crees?', '¿Que si el TEAM ROCKET se ha separado? Pero ¿tú de qué planeta vienes?'),
        1: ('trainer', 'TRAINER_KANTO_GRUNT_48', 'Me han hablado mucho de ti.|¡Ante nuestro JEFE GIOVANNI no vas a poder hacer nada!', 'No... te... rías... Grrr...', '¡No deberías meter las narices en las cosas de los mayores, cotilla!'),
        2: ('trainer', 'TRAINER_KANTO_ROCKET_ADMIN', 'Ni sé ni me importa si lo que hago está bien o no...|Yo confío en GIOVANNI y cumplo con lo que se me dice.', 'Es-estoy... sin aliento...', 'GIOVANNI volverá. Y cuando lo haga, el TEAM ROCKET será más fuerte que nunca.'),
        3: ('trainer', 'TRAINER_KANTO_ROCKET_ADMIN_2', 'Ya está bien de ir de guay.|Lo de contar que el TEAM ROCKET se ha separado es...|un intento descarado de causar el desconcierto entre nosotros.|¡Te vas a enterar de lo que llegan a molestar estas cosas!', 'Grrrrrr... ¡Eres demasiado fuerte!...|Entonces, ¿es verdad que el TEAM ROCKET se ha disuelto?', 'No te pienses que la cosa se queda ahí. ¡Ya me ocuparé yo!|Iré a buscar a GIOVANNI y reuniré al TEAM ROCKET. ¡Ya lo verás!'),
        4: ('trainer', 'TRAINER_KANTO_GRUNT_42', 'Tus POKéMON parecen muy fuertes. ¿No te gustaría venderlos?|¡Ah, que quieres luchar!', 'Ufff... Ha sido mucha paliza...', '¡Oye, te podemos pagar mucho por tus POKéMON!'),
        5: ('trainer', 'TRAINER_KANTO_GIDEON', 'He estado a punto de vender mis inventos por un buen pellizco...|¡Y vas tú y apareces justo cuando iba a cerrar el trato!|¡Grrrrrrrrrrrrrrrrr...! ¡No tienes perdón!', '¡Ufff! ¿Será posible? ¡Grrrrrrr!', 'Mis investigaciones sobre las ondas magnéticas valen una fortuna. ¡Que lo sepas!'),
        6: ('item', 'ITEM_BIG_PEARL'), 7: ('item', 'ITEM_TM36'), 8: ('item', 'ITEM_PEARL'), 9: ('item', 'ITEM_UP_GRADE'),
    },
    signs={**{i: 'Hay un montón de POKéMON encerrados en el cobertizo...' for i in [0] + list(range(4, 25))},
           1: 'Hay un informe con gráficos y anotaciones en el monitor del PC.|“La influencia de las ondas magnéticas en la evolución de los POKéMON”...|... ... ... ... ... ...|Cualquiera entiende esto...'},
),
'KantoFiveIsland_MemorialPillar': dict(
    src='FiveIsland_MemorialPillar_Frlg',
    objects={
        0: ('npc', 'Mmm, así me gusta, que esté reluciente...|Aquí descansa mi ONIX... Se llamaba TECTONIX...'),
        1: ('trainer', 'TRAINER_KANTO_MILO', 'Soy el mayor de los HERMANOS PÁJARO.|Lo mejor que tienen los pájaros debe de ser el pico.', '¡Eso sí que ha sido como un picotazo!', 'Desde aquí se puede ir volando a ISLA QUARTA.'),
        2: ('trainer', 'TRAINER_KANTO_CHAZ', 'Soy el mediano de los HERMANOS PÁJARO.|Lo mejor que tienen los pájaros deben de ser las alas.', '¡Qué batida!', 'Más adelante hay un tipo de lo más extraño.'),
        3: ('trainer', 'TRAINER_KANTO_HAROLD', 'Soy el pequeño de los HERMANOS PÁJARO.|Lo mejor que tienen los pájaros deben de ser las plumas.', 'Con tanta pluma me he despistado...', 'A mí me encanta ver pájaros POKéMON jugueteando tan contentos.'),
        4: ('item', 'ITEM_METAL_COAT'),
    },
    signs={0: '“Aquí yace TECTONIX”, pone en una piedra.|Enfrente, hay una LIMONADA a modo de ofrenda.'},
),
'KantoFiveIsland_WaterLabyrinth': dict(
    src='FiveIsland_WaterLabyrinth_Frlg',
    objects={0: ('npc', 'Vas de aquí para allá, ¿no?|¿Y no es mucha paliza para tus POKéMON?|Voy a echarles un vistazo. ... ... ... ... ... ...|Mmm... Ya veo... ¡Están en plena forma!'),
             1: ('trainer', 'TRAINER_KANTO_ALIZE', 'Éste es un sitio estupendo para criar POKéMON.', '¡Tus POKéMON van de maravilla!', 'Creo que eres genial criando POKéMON.')},
),
'KantoFiveIsland_ResortGorgeous': dict(
    src='FiveIsland_ResortGorgeous_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_DAISY', '¡Con mis manos, crearé mi propia victoria!', 'Qué vergüenza... Estoy como un tomate...', '¡Se me han caído todos los tubos de pintura!'),
        1: ('trainer', 'TRAINER_KANTO_CELINA', 'Perdona, estoy pintando, ¿te puedes quitar de ahí?', 'Qué forma de perder... Estoy abatida.', 'GALENIA, por favor gira un poco la cabeza. ¡Así, perfecto!'),
        2: ('trainer', 'TRAINER_KANTO_RAYNA', 'Mmm... Este ángulo no es el mejor...', 'Oh... Qué tristeza tan profunda...', 'El mar y el cielo son tan... volubles. Es difícil plasmarlos en el lienzo.'),
        3: ('trainer', 'TRAINER_KANTO_JACKI', 'Estoy de visita en la zona de recreo, para tu información.', '¡Qué fuerte eres!', 'Es un auténtico placer combatir disfrutando de la brisa marina.'),
        4: ('trainer', 'TRAINER_KANTO_GILLIAN', 'Estoy pensando en construir una piscina para mis POKéMON.', '¡Aaaaaaah! ¡Qué bochorno!', 'Una piscina no estaría nada mal, pero un solárium sería fabuloso.'),
        5: ('trainer', 'TRAINER_KANTO_DESTIN', 'No hay nadie que corra más rápido que yo.', '¡Vaya, la velocidad no lo es todo!', 'Cuando corro en el sentido del viento es como si volara.'),
        6: ('trainer', 'TRAINER_KANTO_TOBY', 'La fauna marina de esta zona me fascina.', '¡Que me pase esto a mí!', 'Me parece que te lo has tomado demasiado en serio.'),
    },
    signs={4: 'CASA de CONSU'},
),
'KantoFiveIsland_ResortGorgeous_House': dict(
    src='FiveIsland_ResortGorgeous_House_Frlg',
    objects={0: ('npc', 'CONSU: ¿Mmm? ¿No te conozco de algo?|¡Ah, sí! ¡El CAMPEÓN de HOENN!|Me aburro como una ostra... Si algún día me traes un POKéMON de HOENN, ¡me harías muy feliz!'),
             1: ('npc', 'MAYORDOMO: La Señora CONSU tiene una sonrisa deslumbrante.|Espero que no se le borre.')},
),
'KantoFiveIsland_LostCave_Entrance': dict(src='FiveIsland_LostCave_Entrance_Frlg', objects={}),
'KantoFiveIsland_LostCave_Room1': dict(
    src='FiveIsland_LostCave_Room1_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_LAWSON', '¡Ay, mamaíta, qué miedo!|Yo pensaba que en estas ruinas tan antiguas no había nada de nada, ¡pero creo que hay fantasmas!', '¡Aaaaaah! ¡Estoy temblando de miedo!', 'Estoy intentando salir de aquí, pero siempre llego al mismo sitio.|Yo creo que el número de piedras que hay, quiere decir algo...')},
),
'KantoFiveIsland_LostCave_Room4': dict(
    src='FiveIsland_LostCave_Room4_Frlg',
    objects={0: ('trainer', 'TRAINER_KANTO_LAURA', 'A mí me parece que en esta cueva se está cociendo algo.', 'Como no tomes el túnel adecuado, no conseguirás avanzar.', 'Dicen que en lo más profundo hay objetos que nadie ha recogido nunca.')},
),
'KantoFiveIsland_LostCave_Room10': dict(src='FiveIsland_LostCave_Room10_Frlg', objects={1: ('item', 'ITEM_SILK_SCARF')}),
'KantoFiveIsland_LostCave_Room11': dict(src='FiveIsland_LostCave_Room11_Frlg', objects={0: ('item', 'ITEM_LAX_INCENSE')}),
'KantoFiveIsland_LostCave_Room12': dict(src='FiveIsland_LostCave_Room12_Frlg', objects={0: ('item', 'ITEM_SEA_INCENSE')}),
'KantoFiveIsland_LostCave_Room13': dict(src='FiveIsland_LostCave_Room13_Frlg', objects={0: ('item', 'ITEM_MAX_REVIVE')}),
'KantoFiveIsland_LostCave_Room14': dict(src='FiveIsland_LostCave_Room14_Frlg', objects={0: ('item', 'ITEM_RARE_CANDY')}),
**{f'KantoFiveIsland_LostCave_Room{n}': dict(src=f'FiveIsland_LostCave_Room{n}_Frlg', objects={}) for n in (2, 3, 5, 6, 7, 8, 9)},
}

def _rocket(const, lv, mons, f=False):
    return simple(const, 'SOLDADO', 'Team Rocket Frlg', 'Rocket Grunt F Frlg' if f else 'Rocket Grunt M Frlg', lv, mons,
                  gender='Female' if f else 'Male', music='Suspicious')

TRAINERS = [
    _rocket('TRAINER_KANTO_GRUNT_51', 69, ['Arbok', 'Weezing', 'Golbat'], f=True),
    _rocket('TRAINER_KANTO_GRUNT_49', 69, ['Muk', 'Raticate', 'Crobat']),
    _rocket('TRAINER_KANTO_GRUNT_50', 70, ['Houndoom', 'Weezing', 'Hypno']),
    _rocket('TRAINER_KANTO_GRUNT_47', 70, ['Golbat', 'Muk', 'Persian']),
    _rocket('TRAINER_KANTO_GRUNT_48', 71, ['Crobat', 'Arbok', 'Sneasel']),
    _rocket('TRAINER_KANTO_GRUNT_42', 70, ['Weezing', 'Hypno', 'Raticate'], f=True),
    simple('TRAINER_KANTO_ROCKET_ADMIN', 'ADMIN', 'Team Rocket Frlg', 'Rocket Grunt F Frlg', 72, ['Arbok', 'Vileplume', 'Houndoom', 'Weavile'], gender='Female', music='Suspicious'),
    simple('TRAINER_KANTO_ROCKET_ADMIN_2', 'ADMIN', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', 73, ['Crobat', 'Weezing', 'Houndoom', 'Tyranitar', 'Honchkrow'], music='Suspicious'),
    simple('TRAINER_KANTO_GIDEON', 'GIL', 'Scientist Frlg', 'Scientist Frlg', 72, ['Magnezone', 'Porygon-Z', 'Electrode', 'Rotom']),
    _t('TRAINER_KANTO_MILO', 'MILO', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 69, ['Pidgeot', 'Fearow', 'Staraptor']),
    _t('TRAINER_KANTO_CHAZ', 'TEO', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 69, ['Dodrio', 'Noctowl', 'Swellow']),
    _t('TRAINER_KANTO_HAROLD', 'HORACIO', 'Bird Keeper Frlg', 'Bird Keeper Frlg', 70, ['Skarmory', 'Altaria', 'Talonflame']),
    _t('TRAINER_KANTO_ALIZE', 'FLOR', 'Pkmn Breeder Frlg', 'Pokemon Breeder Frlg', 70, ['Blissey', 'Miltank', 'Togekiss', 'Lapras'], f=True),
    _t('TRAINER_KANTO_DAISY', 'AZUCENA', 'Painter Frlg', 'Painter Frlg', 70, ['Smeargle', 'Smeargle', 'Smeargle'], f=True),
    _t('TRAINER_KANTO_CELINA', 'ANABEL', 'Painter Frlg', 'Painter Frlg', 70, ['Smeargle', 'Delcatty', 'Furfrou'], f=True),
    _t('TRAINER_KANTO_RAYNA', 'RANIA', 'Painter Frlg', 'Painter Frlg', 71, ['Smeargle', 'Milotic', 'Gardevoir'], f=True),
    _t('TRAINER_KANTO_JACKI', 'JADE', 'Lady Frlg', 'Lady Frlg', 71, ['Persian', 'Bellossom', 'Togekiss'], f=True),
    _t('TRAINER_KANTO_GILLIAN', 'GALENIA', 'Lady Frlg', 'Lady Frlg', 71, ['Milotic', 'Lopunny', 'Sylveon'], f=True),
    _t('TRAINER_KANTO_DESTIN', 'DIEGO', 'Youngster', 'Youngster Frlg', 70, ['Ninjask', 'Jolteon', 'Crobat']),
    _t('TRAINER_KANTO_TOBY', 'TANIO', 'Swimmer M', 'Swimmer M', 70, ['Kingdra', 'Sharpedo', 'Starmie']),
    _t('TRAINER_KANTO_LAWSON', 'LENI', 'Ruin Maniac Frlg', 'Ruin Maniac Frlg', 71, ['Golem', 'Rhyperior', 'Marowak', 'Claydol']),
    _t('TRAINER_KANTO_LAURA', 'LAURA', 'Psychic', 'Psychic F Frlg', 71, ['Alakazam', 'Gardevoir', 'Espeon', 'Slowking'], f=True),
]

LOST_CAVE = ['GENGAR', 'HAUNTER', 'GOLBAT', 'CROBAT', 'MISDREAVUS', 'MISMAGIUS', 'DUSKNOIR', 'SABLEYE', 'BANETTE', 'GENGAR', 'SPIRITOMB', 'MISMAGIUS']
ICEFALL = ['DEWGONG', 'CLOYSTER', 'SNEASEL', 'WEAVILE', 'PILOSWINE', 'MAMOSWINE', 'JYNX', 'GLALIE', 'FROSLASS', 'DELIBIRD', 'LAPRAS', 'WALREIN']
SEA45 = ['TENTACRUEL', 'LAPRAS', 'DEWGONG', 'KINGDRA', 'STARMIE']

WILD = [
    surf('MAP_KANTO_FOUR_ISLAND', 'gKantoFourIsland', SEA45, 66),
    dict(wild('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE', 'gKantoFourIsland_IcefallCave_Entrance', ICEFALL, 67, rate=7),
         **surf('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE', 'gKantoFourIsland_IcefallCave_Entrance', ['DEWGONG', 'CLOYSTER', 'LAPRAS', 'WALREIN', 'SEAKING'], 67)),
    wild('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_1F', 'gKantoFourIsland_IcefallCave_1F', ICEFALL, 68, rate=7),
    wild('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_B1F', 'gKantoFourIsland_IcefallCave_B1F', ICEFALL, 69, rate=7),
    dict(wild('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_BACK', 'gKantoFourIsland_IcefallCave_Back', ICEFALL, 70, rate=7),
         **surf('MAP_KANTO_FOUR_ISLAND_ICEFALL_CAVE_BACK', 'gKantoFourIsland_IcefallCave_Back', ['DEWGONG', 'CLOYSTER', 'LAPRAS', 'WALREIN', 'SEAKING'], 70)),
    surf('MAP_KANTO_FIVE_ISLAND', 'gKantoFiveIsland', SEA45, 67),
    surf('MAP_KANTO_FIVE_ISLAND_RESORT_GORGEOUS', 'gKantoFiveIsland_ResortGorgeous', SEA45, 68),
    surf('MAP_KANTO_FIVE_ISLAND_WATER_LABYRINTH', 'gKantoFiveIsland_WaterLabyrinth', SEA45, 68),
    dict(wild('MAP_KANTO_FIVE_ISLAND_MEADOW', 'gKantoFiveIsland_Meadow',
              ['PIDGEOT', 'SENTRET', 'FURRET', 'HOPPIP', 'JUMPLUFF', 'MEOWTH', 'PERSIAN', 'SKIPLOOM', 'FURRET', 'JUMPLUFF', 'PIDGEOT', 'MILTANK'], 66),
         **surf('MAP_KANTO_FIVE_ISLAND_MEADOW', 'gKantoFiveIsland_Meadow', SEA45, 67)),
    dict(wild('MAP_KANTO_FIVE_ISLAND_MEMORIAL_PILLAR', 'gKantoFiveIsland_MemorialPillar',
              ['PIDGEOT', 'FEAROW', 'FURRET', 'JUMPLUFF', 'PERSIAN', 'NOCTOWL', 'SKIPLOOM', 'FURRET', 'STARAPTOR', 'JUMPLUFF', 'PIDGEOT', 'MILTANK'], 67),
         **surf('MAP_KANTO_FIVE_ISLAND_MEMORIAL_PILLAR', 'gKantoFiveIsland_MemorialPillar', SEA45, 67)),
    *[wild(f'MAP_KANTO_FIVE_ISLAND_LOST_CAVE_ROOM{n}', f'gKantoFiveIsland_LostCave_Room{n}', LOST_CAVE, 68 + n // 5, rate=7) for n in range(1, 15)],
]

HEAL = [
    {'id': f'HEAL_LOCATION_KANTO_{n}_ISLAND', 'map': f'MAP_KANTO_{n}_ISLAND', 'x': x, 'y': y,
     'respawn_map': f'MAP_KANTO_{n}_ISLAND_POKEMON_CENTER_1F', 'respawn_npc': f'LOCALID_KANTO_{n}_ISLAND_POKEMON_CENTER_1F_NURSE'}
    for n, x, y in [('FOUR', 18, 21), ('FIVE', 18, 7)]
]
