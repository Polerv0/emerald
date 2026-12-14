# Kanto (postgame), tanda 2: Ruta 3, Monte Moon, Ruta 4, Ciudad Celeste, Rutas 24 y 25.
# Formato: ver la cabecera de kanto_maps.py.
from kanto_maps import party, mon, simple, land, gym_leader, PC_MAP_SCRIPTS

def cave(map_, label, species, rate=7):
    lv = [(53, 55), (53, 55), (54, 56), (54, 56), (55, 57), (55, 57), (55, 57), (55, 57), (56, 58), (56, 58), (57, 59), (57, 59)]
    return {'map': map_, 'base_label': label, 'land_mons': {'encounter_rate': rate, 'mons': [
        {'min_level': a, 'max_level': b, 'species': 'SPECIES_' + s} for (a, b), s in zip(lv, species)]}}

def route(map_, label, species, rate=21):
    lv = [(53, 55), (53, 55), (54, 56), (54, 56), (55, 57), (55, 57), (55, 57), (55, 57), (56, 58), (56, 58), (57, 59), (57, 59)]
    return {'map': map_, 'base_label': label, 'land_mons': {'encounter_rate': rate, 'mons': [
        {'min_level': a, 'max_level': b, 'species': 'SPECIES_' + s} for (a, b), s in zip(lv, species)]}}

MISTY_P, MISTY_S, MISTY_T = gym_leader(
    'KantoCeruleanCity_Gym', 'TRAINER_KANTO_MISTY', 'MISTY', 2, 'MEDALLA CASCADA',
    'ITEM_SLOWBRONITE', 'SLOWBRONITA',
    intro='MISTY: ¡Hola! Así que tú eres el famoso CAMPEÓN de HOENN.|Ya me han contado que le ganaste a BROCK.|Pero el agua erosiona hasta la roca más dura.|¡Mi estrategia es el ataque total con POKéMON de agua!',
    defeat='¡Uf! Eres tan bueno como decían…|Toma, te has ganado la MEDALLA CASCADA.',
    badge_info='MISTY: Con la MEDALLA CASCADA demuestras que dominas el agua tanto como yo.|Y llévate esto. Lo encontré en la orilla de la RUTA 25.',
    stone_info='MISTY: Es una SLOWBRONITA. Con ella, SLOWBRO megaevoluciona y se vuelve casi indestructible.|El siguiente GIMNASIO está en CIUDAD CARMÍN, al sur.',
    post='MISTY: Algún día iré a HOENN a retar a su GIMNASIO de agua.|¿Me dejarás nadar en tu playa?',
)

MAPS = {
# ------------------------------------------------------------------ RUTA 3
'KantoRoute3': dict(
    src='Route3_Frlg',
    objects={
        0: ('npc', 'El MONTE MOON está al final de esta ruta.|Los entrenadores de aquí entrenan muy duro para cruzarlo.'),
        1: ('trainer', 'TRAINER_KANTO_ROBIN', '¡Oye! ¡Mis POKéMON son más monos que los tuyos!', '¡Monos, pero no tan fuertes!', 'Ser mono también es una virtud, ¿vale?'),
        2: ('trainer', 'TRAINER_KANTO_JAMES', '¡He cazado bichos rarísimos en la RUTA 3!', '¡Mis bichos rarísimos!', 'Volveré al BOSQUE VERDE a por más.'),
        5: ('trainer', 'TRAINER_KANTO_CALVIN', '¡Llevo pantalones cortos para entrenar mejor!', '¡No era cosa de los pantalones!', 'Tengo que entrenar más… ¡y con pantalones largos!'),
        6: ('trainer', 'TRAINER_KANTO_JANICE', '¿Te gustan los POKéMON de hada? ¡A mí me encantan!', 'Ay… Son fuertes, pero tú más.', 'Las hadas siempre vuelven a levantarse.'),
        8: ('trainer', 'TRAINER_KANTO_BEN', '¡Mi sueño es ganar la LIGA POKéMON de KANTO!', '¡Aún me queda mucho!', 'Primero tengo que vencer a BROCK…'),
    },
    signs={0: 'RUTA 3|CIUDAD PLATEADA - MONTE MOON'},
),
# ------------------------------------------------------------------ MONTE MOON
'KantoMtMoon_1F': dict(
    src='MtMoon_1F_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_IRIS', '¡Busco CLEFAIRY! ¿Has visto alguno?', '¡Ay! ¡No era un CLEFAIRY!', 'Dicen que los CLEFAIRY bailan a la luz de la luna.'),
        2: ('trainer', 'TRAINER_KANTO_JOVAN', 'Estoy estudiando los meteoritos del MONTE MOON. ¡No me molestes!', 'Mis cálculos han fallado…', 'Los meteoritos atraen a POKéMON de otros mundos.'),
        3: ('trainer', 'TRAINER_KANTO_MIRIAM', '¡Me he perdido en la cueva! ¡Combate conmigo para distraerme!', '¡Sigo perdida!', '¿La salida está por aquí? … ¿O por allí?'),
        5: ('trainer', 'TRAINER_KANTO_JOSH', '¡Los ZUBAT no me dejan en paz! ¡Me desahogaré contigo!', '¡Ni los ZUBAT ni tú me dejáis en paz!', 'Voy a comprar REPELENTES. Muchos.'),
        6: ('trainer', 'TRAINER_KANTO_MARCOS', '¡Ja, ja! ¡Las montañas son mi casa!', '¡Me has derrumbado!', 'Un buen montañero nunca se rinde.'),
        8: ('item', 'ITEM_MOON_STONE'),
        9: ('item', 'ITEM_MAX_POTION'),
        10: ('item', 'ITEM_RARE_CANDY'),
        12: ('item', 'ITEM_MOON_STONE'),
        13: ('npc', 'Hay quien dice que en lo más hondo del MONTE MOON cayó un meteorito.|Yo solo he encontrado ZUBAT.'),
    },
    signs={0: '¡Cuidado con los ZUBAT!|Si te molestan, usa REPELENTE.'},
),
'KantoMtMoon_B1F': dict(src='MtMoon_B1F_Frlg', objects={}),
'KantoMtMoon_B2F': dict(
    src='MtMoon_B2F_Frlg',
    objects={
        2: ('npc', '¡Los fósiles de este monte se los llevaron al MUSEO de PLATEADA!|Cuando reabra, podrás verlos.'),
        4: ('trainer', 'TRAINER_KANTO_GORDON', '¡Llevo tres días excavando! ¡No me interrumpas!', '¡Has removido toda la tierra!', 'Seguiré excavando. Seguro que encuentro algo.'),
        7: ('item', 'ITEM_STAR_PIECE'),
        8: ('item', 'ITEM_PP_UP'),
        9: ('item', 'ITEM_REVIVE'),
    },
    objects_gfx={4: {'gfx': 'OBJ_EVENT_GFX_HIKER_FRLG'}},
),
# ------------------------------------------------------------------ RUTA 4
'KantoRoute4': dict(
    src='Route4_Frlg',
    objects={
        0: ('npc', 'Uf… Cruzar el MONTE MOON me ha dejado agotada.|¡Menos mal que hay un CENTRO POKéMON a la salida!'),
        1: ('trainer', 'TRAINER_KANTO_CRISSY', '¡Vengo de CIUDAD CELESTE a entrenar! ¿Combatimos?', '¡Qué fuerte eres!', 'MISTY es todavía más fuerte que tú… creo.'),
        2: ('item', 'ITEM_PP_UP'),
        3: ('npc', '¡Mi padre dice que en CIUDAD CELESTE hay una cueva llena de POKéMON fortísimos!'),
        4: ('npc', '¡Hah! ¡Mi puño es tan fuerte como una roca!|… Pero no tanto como los POKéMON de BROCK.'),
        5: ('npc', '¡Hah! ¡Mi patada lo destroza todo!|… Bueno, casi todo.'),
    },
    signs={0: 'MONTE MOON|Entrada al túnel', 1: 'RUTA 4|MONTE MOON - CIUDAD CELESTE'},
),
'KantoRoute4_PokemonCenter_1F': dict(
    src='Route4_PokemonCenter_1F_Frlg',
    map_scripts=PC_MAP_SCRIPTS('KantoRoute4_PokemonCenter_1F'),
    objects={
        0: ('nurse',),
        1: ('npc', 'Antes vendía MAGIKARP por 500 ¥… pero nadie me los compraba.|Ahora me dedico a criarlos. ¡Algún día serán GYARADOS!'),
        2: ('npc', 'Los entrenadores que cruzan el MONTE MOON siempre paran aquí a descansar.'),
        3: ('npc', '¡He visto un CLEFAIRY en el MONTE MOON! ¡De verdad!'),
        4: ('npc', 'Dicen que el CAMPEÓN de HOENN está recorriendo KANTO. ¡Ojalá lo vea!'),
    },
    extra_scripts='''KantoRoute4_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_ROUTE4
	end
''',
),
# ------------------------------------------------------------------ CIUDAD CELESTE
'KantoCeruleanCity': dict(
    src='CeruleanCity_Frlg',
    objects={
        0: ('npc', 'Hace tiempo robaron en esa casa. Desde entonces vigilo la zona.|Hoy todo está tranquilo.'),
        2: ('npc', '¡MISTY es la mejor! ¡De mayor quiero ser como ella!'),
        3: ('npc', 'Dicen que en la cueva del oeste viven POKéMON de una fuerza inimaginable.|Solo dejan entrar a los entrenadores más fuertes.'),
        4: ('npc', 'SLOWBRO: … … … ¿Bro?'),
        5: ('npc', 'Mi SLOWBRO es tan lento que tarda un día en darse cuenta de que le hablo.|¡Pero lo quiero mucho!'),
        6: ('npc', 'El GIMNASIO de CIUDAD CELESTE es de tipo agua.|¡Lleva POKéMON de tipo planta o eléctrico!'),
        8: ('cut', 'FLAG_TEMP_13'),
        10: ('npc', 'CIUDAD CELESTE es famosa por su agua cristalina.|¡Y por MISTY, claro!'),
        11: ('npc', 'La CUEVA CELESTE está cerrada.|Allí dentro hay algo muy peligroso. Nadie puede pasar.'),
    },
    signs={
        0: 'CIUDAD CELESTE|Una ciudad misteriosa y azul.',
        1: 'GIMNASIO POKéMON de CIUDAD CELESTE|LÍDER: MISTY|La sirena de los POKéMON de agua.',
        3: 'TRUCOS DEL ENTRENADOR|Los POKéMON de agua son débiles ante la planta y la electricidad.',
    },
),
'KantoCeruleanCity_PokemonCenter_1F': dict(
    src='CeruleanCity_PokemonCenter_1F_Frlg',
    map_scripts=PC_MAP_SCRIPTS('KantoCeruleanCity_PokemonCenter_1F'),
    objects={
        0: ('nurse',),
        1: ('npc', 'He oído que el investigador BILL vive al norte, en la RUTA 25.|Ahora mismo está de viaje.'),
        2: ('npc', '¡El GIMNASIO de MISTY es un desafío precioso!|¡Hasta el agua brilla!'),
        3: ('npc', 'Mi hermano cruzó el PUENTE PEPITA al norte y volvió agotado.'),
        4: ('npc', 'Me encanta CIUDAD CELESTE. ¡El agua es tan clara que se ven los GOLDEEN!'),
    },
    extra_scripts='''KantoCeruleanCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_CERULEAN_CITY
	end
''',
),
'KantoCeruleanCity_Mart': dict(
    src='CeruleanCity_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_POKE_BALL', 'ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_DIVE_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_HEAL', 'ITEM_REVIVE', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', 'Las BUCEO BALL son perfectas para capturar POKéMON de agua.'),
        2: ('npc', '¿Vas al GIMNASIO? ¡No olvides las REVIVIR!'),
    },
),
'KantoCeruleanCity_Gym': dict(
    src='CeruleanCity_Gym_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_LUIS', '¡Splash! ¡Te reto a un combate acuático!', '¡Glu, glu! ¡Me hundo!', 'MISTY nada mejor que nadie. Y combate aún mejor.'),
        1: ('trainer', 'TRAINER_KANTO_DIANA', '¡No te acerques a MISTY sin pasar por mí!', '¡Ay! Tú sí que mereces verla.', 'MISTY tiene un SLOWBRO muy especial…'),
        2: ('script', MISTY_P),
        3: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo agua.|Los movimientos de tipo planta y eléctrico son tu mejor baza.|¡Ojo con el MEGA-SLOWBRO de MISTY! Es duro como un muro.'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD CELESTE|LÍDER: MISTY', 1: 'GIMNASIO POKéMON de CIUDAD CELESTE|LÍDER: MISTY'},
    extra_scripts=MISTY_S,
    texts=MISTY_T,
),
# ------------------------------------------------------------------ RUTA 24 (PUENTE PEPITA)
'KantoRoute24': dict(
    src='Route24_Frlg',
    objects={
        1: ('trainer', 'TRAINER_KANTO_ETHAN', '¡Esto es el PUENTE PEPITA! ¡Vence a los cinco y tendrás premio!', '¡Primero de cinco!', 'Aún te quedan cuatro.'),
        2: ('trainer', 'TRAINER_KANTO_RELI', '¡Soy la segunda del PUENTE PEPITA!', '¡Uy! ¡Qué rapidez!', 'Quedan tres. ¡Ánimo!'),
        3: ('trainer', 'TRAINER_KANTO_TIMMY', '¡Tercero del PUENTE! ¡No pasarás!', '¡Has pasado!', 'Solo dos más.'),
        4: ('trainer', 'TRAINER_KANTO_ALI', '¡Cuarta del PUENTE! ¡Prepárate!', '¡No me lo puedo creer!', 'El último es el más fuerte.'),
        5: ('trainer', 'TRAINER_KANTO_CALE', '¡Soy el último del PUENTE PEPITA!', '¡Has superado el PUENTE!', 'Al final del camino hay una PEPITA esperándote.'),
        6: ('trainer', 'TRAINER_KANTO_SHANE', '¡Eh! ¿Te has saltado el PUENTE? ¡Combate conmigo!', '¡Vale, vale, no te has saltado nada!', 'La RUTA 25 lleva a la casa de BILL.'),
        7: ('item', 'ITEM_NUGGET'),
    },
),
# ------------------------------------------------------------------ RUTA 25
'KantoRoute25': dict(
    src='Route25_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_FRANKLIN', '¡Desde aquí se ve todo el mar! ¡Y a un rival!', '¡Me has dejado sin vistas!', 'Sube a lo alto de una montaña alguna vez. Merece la pena.'),
        4: ('trainer', 'TRAINER_KANTO_KELSEY', '¡Estoy de picnic! ¿Un combate de postre?', '¡Ay, mi picnic!', 'Bueno, sigo comiendo.'),
        5: ('trainer', 'TRAINER_KANTO_NOB', '¡Mis POKéMON de roca son mi orgullo!', '¡Hecho polvo!', 'Volveré a la montaña a entrenar.'),
        6: ('trainer', 'TRAINER_KANTO_FLINT', '¡Acampo aquí para ver el atardecer! Pero antes…', '¡Qué atardecer más triste!', 'Al menos las vistas son bonitas.'),
        8: ('trainer', 'TRAINER_KANTO_HALEY', '¡Voy a visitar a BILL! … Ah, ¿que no está?', '¡Encima pierdo!', 'Bueno, volveré otro día.'),
        9: ('item', 'ITEM_MAX_ELIXIR'),
        10: ('cut', 'FLAG_TEMP_12'),
        11: ('npc', 'BILL se ha ido de viaje a las ISLAS SETE.|¡Qué envidia!'),
        12: ('npc', 'Soy amigo de BILL. Le estoy cuidando la casa.|Lo siento, no puedes pasar.'),
    },
    signs={0: 'CASA DE BILL|Investigador POKéMON. Ahora mismo de viaje.'},
),
}

TRAINERS = [
    # Ruta 3
    simple('TRAINER_KANTO_ROBIN', 'ROBIN', 'Lass', 'Lass', 54, ['Wigglytuff', 'Sylveon', 'Lopunny'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_JAMES', 'JAMES', 'Bug Catcher', 'Bug Catcher', 54, ['Scyther', 'Volcarona', 'Forretress']),
    simple('TRAINER_KANTO_CALVIN', 'CALVIN', 'Youngster', 'Youngster', 54, ['Raticate', 'Arbok', 'Sandslash']),
    simple('TRAINER_KANTO_JANICE', 'JANICE', 'Lass', 'Lass', 55, ['Clefable', 'Granbull', 'Togekiss'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_BEN', 'BEN', 'Youngster', 'Youngster', 55, ['Fearow', 'Nidoking', 'Primeape', 'Golduck']),
    # Monte Moon
    simple('TRAINER_KANTO_IRIS', 'IRIS', 'Lass', 'Lass', 55, ['Clefable', 'Clefairy', 'Wigglytuff'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_JOVAN', 'JOVAN', 'Pokemaniac', 'Pokemaniac', 55, ['Magnezone', 'Electrode', 'Porygon-Z'], music='Suspicious'),
    simple('TRAINER_KANTO_MIRIAM', 'MIRIAM', 'Lass', 'Lass', 55, ['Vileplume', 'Victreebel', 'Bellossom'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_JOSH', 'JOSH', 'Youngster', 'Youngster', 56, ['Crobat', 'Raticate', 'Swoobat']),
    simple('TRAINER_KANTO_MARCOS', 'MARCOS', 'Hiker', 'Hiker', 56, ['Golem', 'Steelix', 'Graveler', 'Probopass'], music='Hiker'),
    simple('TRAINER_KANTO_GORDON', 'GORDON', 'Hiker', 'Hiker', 57, ['Rhydon', 'Onix', 'Gigalith', 'Excadrill'], music='Hiker'),
    # Ruta 4
    simple('TRAINER_KANTO_CRISSY', 'CRISSY', 'Lass', 'Lass', 57, ['Seaking', 'Starmie', 'Azumarill'], gender='Female', music='Girl'),
    # Gimnasio de Celeste
    simple('TRAINER_KANTO_LUIS', 'LUIS', 'Swimmer M', 'Swimmer M', 59, ['Kingdra', 'Cloyster', 'Tentacruel'], music='Swimmer'),
    simple('TRAINER_KANTO_DIANA', 'DIANA', 'Picnicker', 'Picnicker', 60, ['Seaking', 'Golduck', 'Vaporeon'], gender='Female', music='Girl'),
    party('TRAINER_KANTO_MISTY', 'MISTY', 'Leader', 'Leader Misty Frlg', [
        mon('Starmie', 62, 'Analytic', 'Timid', 'Life Orb', ['Hydro Pump', 'Psychic', 'Thunderbolt', 'Ice Beam']),
        mon('Lapras', 62, 'Water Absorb', 'Modest', 'Leftovers', ['Freeze-Dry', 'Hydro Pump', 'Thunderbolt', 'Ice Shard']),
        mon('Gyarados', 63, 'Intimidate', 'Jolly', 'Lum Berry', ['Dragon Dance', 'Waterfall', 'Earthquake', 'Ice Fang']),
        mon('Primarina', 63, 'Liquid Voice', 'Modest', 'Throat Spray', ['Hyper Voice', 'Moonblast', 'Psychic', 'Calm Mind']),
        mon('Kingdra', 64, 'Swift Swim', 'Modest', 'Choice Specs', ['Draco Meteor', 'Hydro Pump', 'Ice Beam', 'Flash Cannon']),
        mon('Slowbro', 66, 'Regenerator', 'Bold', 'Slowbronite', ['Scald', 'Psyshock', 'Slack Off', 'Calm Mind']),
    ], gender='Female', music='Female', items=['Full Restore', 'Full Restore'], extra='Mugshot: Blue'),
    # Ruta 24
    simple('TRAINER_KANTO_ETHAN', 'ETHAN', 'Camper', 'Camper', 57, ['Arcanine', 'Sandslash']),
    simple('TRAINER_KANTO_RELI', 'RELI', 'Lass', 'Lass', 57, ['Ninetales', 'Persian', 'Dewgong'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_TIMMY', 'TIMMY', 'Youngster', 'Youngster', 58, ['Nidoking', 'Fearow', 'Dugtrio']),
    simple('TRAINER_KANTO_ALI', 'ALI', 'Lass', 'Lass', 58, ['Jynx', 'Mr. Mime', 'Clefable'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_CALE', 'CALE', 'Bug Catcher', 'Bug Catcher', 59, ['Scizor', 'Pinsir', 'Beedrill', 'Venomoth']),
    simple('TRAINER_KANTO_SHANE', 'SHANE', 'Camper', 'Camper', 58, ['Rapidash', 'Marowak', 'Tauros']),
    # Ruta 25
    simple('TRAINER_KANTO_FRANKLIN', 'FRANKLIN', 'Hiker', 'Hiker', 58, ['Golem', 'Machamp', 'Onix'], music='Hiker'),
    simple('TRAINER_KANTO_KELSEY', 'KELSEY', 'Picnicker', 'Picnicker', 58, ['Meganium', 'Bellossom', 'Ninetales'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_NOB', 'NOB', 'Hiker', 'Hiker', 59, ['Rhyperior', 'Tyranitar', 'Golem'], music='Hiker'),
    simple('TRAINER_KANTO_FLINT', 'FLINT', 'Camper', 'Camper', 59, ['Arcanine', 'Hitmonlee', 'Dodrio']),
    simple('TRAINER_KANTO_HALEY', 'HALEY', 'Lass', 'Lass', 59, ['Blissey', 'Clefable', 'Porygon2'], gender='Female', music='Girl'),
]

WILD = [
    route('MAP_KANTO_ROUTE3', 'gKantoRoute3',
          ['SPEAROW', 'FEAROW', 'NIDORINA', 'NIDORINO', 'JIGGLYPUFF', 'MANKEY', 'PRIMEAPE', 'SANDSLASH', 'WIGGLYTUFF', 'ARBOK', 'NIDOQUEEN', 'NIDOKING']),
    cave('MAP_KANTO_MT_MOON_1F', 'gKantoMtMoon1F',
         ['GOLBAT', 'GRAVELER', 'PARASECT', 'CLEFAIRY', 'GOLBAT', 'CROBAT', 'ONIX', 'CLEFABLE', 'LUNATONE', 'SOLROCK', 'MINIOR', 'CLEFABLE']),
    cave('MAP_KANTO_MT_MOON_B1F', 'gKantoMtMoonB1F',
         ['GOLBAT', 'GRAVELER', 'CLEFAIRY', 'ONIX', 'GOLBAT', 'CROBAT', 'GOLEM', 'CLEFABLE', 'LUNATONE', 'SOLROCK', 'MINIOR', 'STEELIX']),
    cave('MAP_KANTO_MT_MOON_B2F', 'gKantoMtMoonB2F',
         ['GOLBAT', 'GRAVELER', 'CLEFAIRY', 'PARASECT', 'CROBAT', 'GOLEM', 'CLEFABLE', 'LUNATONE', 'SOLROCK', 'MINIOR', 'STEELIX', 'CLEFABLE']),
    route('MAP_KANTO_ROUTE4', 'gKantoRoute4',
          ['FEAROW', 'RATICATE', 'ARBOK', 'SANDSLASH', 'SPEAROW', 'PRIMEAPE', 'NIDORINA', 'NIDORINO', 'ARBOK', 'FEAROW', 'NIDOQUEEN', 'NIDOKING']),
    route('MAP_KANTO_ROUTE24', 'gKantoRoute24',
          ['BUTTERFREE', 'BEEDRILL', 'PIDGEOTTO', 'VILEPLUME', 'VICTREEBEL', 'KADABRA', 'ABRA', 'VENOMOTH', 'PIDGEOT', 'BELLOSSOM', 'ALAKAZAM', 'GLOOM']),
    route('MAP_KANTO_ROUTE25', 'gKantoRoute25',
          ['BUTTERFREE', 'BEEDRILL', 'PIDGEOTTO', 'VILEPLUME', 'VICTREEBEL', 'KADABRA', 'ABRA', 'VENOMOTH', 'PIDGEOT', 'BELLOSSOM', 'ALAKAZAM', 'WEEPINBELL']),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_ROUTE4', 'map': 'MAP_KANTO_ROUTE4', 'x': 12, 'y': 6,
     'respawn_map': 'MAP_KANTO_ROUTE4_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_ROUTE4_POKEMON_CENTER_1F_NURSE'},
    {'id': 'HEAL_LOCATION_KANTO_CERULEAN_CITY', 'map': 'MAP_KANTO_CERULEAN_CITY', 'x': 22, 'y': 20,
     'respawn_map': 'MAP_KANTO_CERULEAN_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_CERULEAN_CITY_POKEMON_CENTER_1F_NURSE'},
]
