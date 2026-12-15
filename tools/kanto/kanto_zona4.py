# Kanto (postgame), tanda 4: Ruta 7, Ciudad Azulona (Erika), Ruta 8, Pueblo Lavanda, Rutas 9 y 10 y Túnel Roca.
from kanto_maps import party, mon, simple, gym_leader
from kanto_zona3 import wild, pc

ERIKA_P, ERIKA_S, ERIKA_T = gym_leader(
    'KantoCeladonCity_Gym', 'TRAINER_KANTO_ERIKA', 'ERIKA', 4, 'MEDALLA ARCOÍRIS',
    'ITEM_VICTREEBELITE', 'VICTREEBELITA',
    intro='ERIKA: Hola… Hace un tiempo precioso, ¿verdad?|Me había quedado dormida entre las flores…|¿El CAMPEÓN de HOENN? Qué honor.|Me dedico al arreglo floral y a los POKéMON de tipo planta. No pienso perder.',
    defeat='Oh… Me rindo.|Eres extraordinario. Toma la MEDALLA ARCOÍRIS.',
    badge_info='ERIKA: La MEDALLA ARCOÍRIS brilla con los siete colores de mi jardín.|Y acepta también esto, por favor.',
    stone_info='ERIKA: Es una VICTREEBELITA. VICTREEBEL megaevoluciona y su trampa se vuelve mortal.|Cuida bien de tus POKéMON de tipo planta.',
    post='ERIKA: Perder también tiene algo de bonito…|Me recuerda que las flores vuelven a brotar.',
)

MAPS = {
# ------------------------------------------------------------------ RUTA 7
'KantoRoute7': dict(src='Route7_Frlg', objects={}),
'KantoRoute7_EastEntrance': dict(
    src='Route7_EastEntrance_Frlg',
    objects={0: ('npc', 'Al este, CIUDAD AZAFRÁN. Al oeste, CIUDAD AZULONA.|Ya no hace falta pagar peaje con bebidas. ¡Pasa!')},
),
# ------------------------------------------------------------------ CIUDAD AZULONA
'KantoCeladonCity': dict(
    src='CeladonCity_Frlg',
    objects={
        1: ('npc', '¡Los grandes almacenes de AZULONA tienen de todo!|Lástima que solo estén abiertas las dos primeras plantas.'),
        2: ('npc', 'POLIWRATH: ¡Poli! ¡Poliii!'),
        3: ('npc', '¡Mi POLIWRATH y yo nadamos juntos en el estanque!'),
        4: ('npc', 'ERIKA, la líder del GIMNASIO, es muy elegante.|¡Pero se duerme en cualquier parte!'),
        5: ('npc', 'El CASINO lleva años cerrado.|Pero por las noches se ve entrar a gente vestida de negro… ¿Habrá vuelto el TEAM ROCKET?'),
        6: ('npc', 'De joven enseñaba movimientos a los POKéMON.|Hoy prefiero tomar el sol junto al estanque.'),
        8: ('npc', 'La RUTA 16 está cortada por obras.|Al este tienes la RUTA 7, que lleva a AZAFRÁN.'),
        9: ('cut', 'FLAG_TEMP_14'),
        10: ('cut', 'FLAG_TEMP_13'),
        11: ('npc', '¡He visto a un entrenador de HOENN con un POKéMON que megaevolucionaba!|¡Quiero uno igual!'),
        13: ('item', 'ITEM_MAX_ETHER'),
    },
    signs={
        0: 'TRUCOS DEL ENTRENADOR|Los POKéMON de tipo planta temen al fuego, al hielo, al veneno, al bicho y al volador.',
        3: 'CIUDAD AZULONA|La ciudad de los sueños del arcoíris.',
        5: 'TRUCOS DEL ENTRENADOR|Los objetos equipados pueden cambiar el rumbo de un combate.',
        6: 'GRANDES ALMACENES DE AZULONA|Plantas 1 y 2 abiertas.',
        7: 'GIMNASIO POKéMON de CIUDAD AZULONA|LÍDER: ERIKA|La princesa amante de la naturaleza.',
    },
),
'KantoCeladonCity_PokemonCenter_1F': dict(
    src='CeladonCity_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'Con BICICLETA se llega volando por la RUTA 17… pero ahora está cerrada.'),
        2: ('npc', 'Contra ERIKA, mis POKéMON de fuego lo pasan en grande.'),
        3: ('npc', 'He comprado MT en los grandes almacenes. ¡Mis POKéMON aprenden de todo!'),
    },
    **pc('KantoCeladonCity_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_CELADON_CITY'),
),
'KantoCeladonCity_DepartmentStore_1F': dict(
    src='CeladonCity_DepartmentStore_1F_Frlg',
    objects={0: ('npc', '¡Bienvenido a los GRANDES ALMACENES DE AZULONA!|Ahora mismo solo está abierta la segunda planta: objetos y MT.')},
    signs={0: '1.ª PLANTA: RECEPCIÓN|2.ª PLANTA: OBJETOS Y MT', 1: '1.ª PLANTA: RECEPCIÓN'},
),
'KantoCeladonCity_DepartmentStore_2F': dict(
    src='CeladonCity_DepartmentStore_2F_Frlg',
    objects={
        0: ('npc', '¡Las MT se pueden usar tantas veces como quieras!'),
        1: ('mart', ['ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE',
                     'ITEM_REVIVE', 'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        2: ('mart', ['ITEM_TM04', 'ITEM_TM08', 'ITEM_TM13', 'ITEM_TM17', 'ITEM_TM24', 'ITEM_TM26',
                     'ITEM_TM29', 'ITEM_TM30', 'ITEM_TM35', 'ITEM_TM36']),
        3: ('npc', '¡Le voy a enseñar RAYO HIELO a mi POKéMON de agua para ganar a ERIKA!'),
    },
),
'KantoCeladonCity_Gym': dict(
    src='CeladonCity_Gym_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_KAY', '¡El perfume de mis flores te dejará aturdido!', '¡Qué olor tan amargo a derrota!', 'ERIKA está al fondo, entre las flores.'),
        1: ('trainer', 'TRAINER_KANTO_BRIDGET', '¡Este GIMNASIO es solo para chicas! … Bueno, por un CAMPEÓN haremos una excepción.', '¡Ay, qué fuerte!', 'Ten cuidado con la MEGA-VICTREEBEL de ERIKA.'),
        2: ('trainer', 'TRAINER_KANTO_TINA', '¡Mis POKéMON planta son preciosos y peligrosos!', '¡Marchitos!', 'Usa POKéMON de fuego o de hielo. ¡Shh, no digas que te lo he dicho yo!'),
        4: ('trainer', 'TRAINER_KANTO_LORI', 'Riego mis plantas todos los días. ¡Están fortísimas!', '¡Me he quedado sin agua!', 'ERIKA nos enseña arreglo floral entre combate y combate.'),
        6: ('script', ERIKA_P),
        7: ('trainer', 'TRAINER_KANTO_MARY', '¡Soy la primera aprendiz de ERIKA! ¡No pasarás!', '¡Lo siento, maestra!', 'ERIKA es mucho más fuerte que yo, ya verás.'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD AZULONA|LÍDER: ERIKA', 1: 'GIMNASIO POKéMON de CIUDAD AZULONA|LÍDER: ERIKA'},
    extra_scripts=ERIKA_S,
    texts=ERIKA_T,
),
# ------------------------------------------------------------------ RUTA 8
'KantoRoute8_WestEntrance': dict(
    src='Route8_WestEntrance_Frlg',
    objects={0: ('npc', 'Al oeste, CIUDAD AZAFRÁN. Al este, PUEBLO LAVANDA.|¡Buen viaje!')},
),
'KantoRoute8': dict(
    src='Route8_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_JULIA', '¡Me encantan los POKéMON monos y fuertes!', '¡Mis monadas!', 'PUEBLO LAVANDA está al este.'),
        2: ('trainer', 'TRAINER_KANTO_GLENN', 'Estudio los POKéMON de KANTO. ¡Y tú eres un buen ejemplar de entrenador!', '¡Datos insuficientes!', 'Tengo que reescribir mi tesis.'),
        3: ('trainer', 'TRAINER_KANTO_PAIGE', '¡Las tres amigas siempre combatimos juntas! ¡Tú contra mí primero!', '¡Ay, me ha tocado a mí!', 'Mis amigas son más fuertes, ya verás.'),
        6: ('trainer', 'TRAINER_KANTO_MEGAN', '¡Vengo de AZULONA a buscar POKéMON raros!', '¡Me has ganado!', 'Por aquí hay VULPIX y GROWLITHE.'),
        13: ('trainer', 'TRAINER_KANTO_RICARDO', '¡Eh, tú! ¡Esta ruta es de los MOTEROS!', '¡Me he quedado sin gasolina!', 'Bah, puedes pasar.'),
        14: ('trainer', 'TRAINER_KANTO_JAREN', '¡Brum, brum! ¡Mis POKéMON son pura toxina!', '¡Pinchazo!', 'La próxima vez traigo la moto grande.'),
        9: ('cut', 'FLAG_TEMP_12'),
        10: ('cut', 'FLAG_TEMP_13'),
    },
),
# ------------------------------------------------------------------ PUEBLO LAVANDA
'KantoLavenderTown': dict(
    src='LavenderTown_Frlg',
    objects={
        0: ('npc', 'En la TORRE POKéMON descansan los POKéMON que ya no están con nosotros.|Hoy han subido unos tipos de negro, y el SEÑOR FUJI ha ido tras ellos…'),
        1: ('npc', 'La RUTA 12 baja hacia el sur hasta CIUDAD FUCSIA.|Antes un SNORLAX dormía en el puente, pero ya se ha ido.'),
        2: ('npc', 'Hay quien dice que en la TORRE se ven fantasmas…|¡Yo no me lo creo! … Bueno, un poco sí.'),
    },
    signs={
        0: 'TORRE POKéMON|Lugar de descanso de los POKéMON.',
        1: 'PUEBLO LAVANDA|El noble pueblo púrpura.',
        2: 'TORRE POKéMON|Descansen en paz.',
        3: 'CASA DEL VOLUNTARIADO POKéMON|Cerrada temporalmente.',
    },
),
'KantoLavenderTown_PokemonCenter_1F': dict(
    src='LavenderTown_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'El SEÑOR FUJI cuida de los POKéMON abandonados en la casa del voluntariado.'),
        2: ('npc', 'PUEBLO LAVANDA es pequeño, pero muy tranquilo.'),
        3: ('npc', '¡He cruzado el TÚNEL ROCA sin linterna! … Me he chocado con todas las paredes.'),
    },
    **pc('KantoLavenderTown_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_LAVENDER_TOWN'),
),
'KantoLavenderTown_Mart': dict(
    src='LavenderTown_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_DUSK_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_REVIVE', 'ITEM_FULL_HEAL', 'ITEM_MAX_REPEL', 'ITEM_ESCAPE_ROPE']),
        1: ('npc', 'Las DUSK BALL van genial en cuevas y de noche.'),
        2: ('npc', '¡Me he comprado una CUERDA HUIDA por si me pierdo en el TÚNEL ROCA!'),
        3: ('npc', 'Dicen que el SEÑOR FUJI sabe mucho sobre un POKéMON muy especial…'),
    },
),
# ------------------------------------------------------------------ RUTA 9
'KantoRoute9': dict(
    src='Route9_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_ALICIA', '¡Vengo de excursión al TÚNEL ROCA!', '¡Se acabó la excursión!', 'Lleva repelentes al túnel, hay muchos POKéMON.'),
        1: ('trainer', 'TRAINER_KANTO_JEREMY', '¡Las montañas me han hecho fuerte como una roca!', '¡Me he desmoronado!', 'El TÚNEL ROCA está al este.'),
        3: ('trainer', 'TRAINER_KANTO_CHRIS', '¡Acampo aquí todas las semanas! ¡Combate!', '¡Se me ha apagado la hoguera!', 'Desde aquí se ve el TÚNEL ROCA.'),
        5: ('trainer', 'TRAINER_KANTO_CONNER', '¡Mis bichos han crecido muchísimo!', '¡Mis bichos!', 'Tendré que buscar bichos todavía más grandes.'),
        6: ('trainer', 'TRAINER_KANTO_BRICE', '¡Eh, CAMPEÓN! ¿Te atreves con un montañero?', '¡Qué avalancha!', 'Sigue hacia el este y llegarás a la RUTA 10.'),
        7: ('trainer', 'TRAINER_KANTO_CAITLIN', '¡Mis POKéMON y yo hemos subido todas las montañas de KANTO!', '¡Qué bajón!', 'Aún me queda mucho por subir.'),
        9: ('cut', 'FLAG_TEMP_12'),
        10: ('item', 'ITEM_TM40'),
        11: ('item', 'ITEM_FULL_HEAL'),
    },
    signs={0: 'RUTA 9|CIUDAD CELESTE - TÚNEL ROCA'},
),
# ------------------------------------------------------------------ RUTA 10
'KantoRoute10': dict(
    src='Route10_Frlg',
    # Fase F: legendario del postgame (tools/legendarios/generar.py)
    extra_objects=[{'graphics_id': 'OBJ_EVENT_GFX_SPECIES(ZAPDOS)', 'x': 3, 'y': 44, 'elevation': 3, 'script': 'Leg_EventScript_Zapdos', 'flag': 'FLAG_HIDE_LEG_ZAPDOS'}],
    objects={
        0: ('trainer', 'TRAINER_KANTO_CAROL', '¡Por fin he salido del túnel! ¡Me apetece combatir!', '¡Vuelvo al túnel!', 'PUEBLO LAVANDA está al sur.'),
        1: ('trainer', 'TRAINER_KANTO_CLARK', '¡En el TÚNEL ROCA hay POKéMON durísimos!', '¡Qué dureza la tuya!', 'Tú no necesitas ayuda para cruzarlo.'),
        3: ('trainer', 'TRAINER_KANTO_TRENT', '¡Mis POKéMON roca son los más duros de KANTO!', '¡Pulverizados!', 'Necesito entrenar en el túnel.'),
        4: ('trainer', 'TRAINER_KANTO_MARK', '¡Colecciono POKéMON raros! ¡Mira, mira!', '¡Mis POKéMON raros!', 'Tus POKéMON son más raros que los míos.'),
        6: ('cut', 'FLAG_TEMP_12'),
        7: ('cut', 'FLAG_TEMP_13'),
        8: ('cut', 'FLAG_TEMP_14'),
        9: ('cut', 'FLAG_TEMP_15'),
    },
    signs={
        0: 'TÚNEL ROCA|Entrada sur.',
        1: 'CENTRAL DE ENERGÍA|Cerrada al público.',
        2: 'TÚNEL ROCA|Entrada norte.',
    },
),
'KantoRoute10_PokemonCenter_1F': dict(
    src='Route10_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'El TÚNEL ROCA es muy oscuro… pero desde hace poco han puesto luces.'),
        2: ('npc', 'La CENTRAL DE ENERGÍA lleva años abandonada.|Dicen que dentro vive un POKéMON legendario de tipo eléctrico…'),
        3: ('npc', '¡Descansa bien antes de entrar al túnel!'),
    },
    **pc('KantoRoute10_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_ROUTE10'),
),
# ------------------------------------------------------------------ TÚNEL ROCA (con luz: no hace falta DESTELLO)
'KantoRockTunnel_1F': dict(
    src='RockTunnel_1F_Frlg',
    requires_flash=False,
    objects={
        2: ('trainer', 'TRAINER_KANTO_LEAH', '¡Me he perdido! ¿Me ayudas? … ¡Primero combatimos!', '¡Sigo perdida!', 'Creo que la salida está por allí… o por allá.'),
        3: ('trainer', 'TRAINER_KANTO_LUCAS', '¡Este túnel es mi casa!', '¡Me has echado de casa!', 'Hay escaleras que bajan al sótano.'),
        4: ('trainer', 'TRAINER_KANTO_OLIVER', '¡Mis ONIX cavaron este túnel! … Es broma.', '¡Hundido!', 'Lo cavaron los STEELIX. Eso no es broma.'),
        6: ('trainer', 'TRAINER_KANTO_ASHTON', '¡Busco POKéMON fósiles por aquí!', '¡Me has dejado fosilizado!', 'Los fósiles se reviven en ISLA CANELA.'),
        8: ('item', 'ITEM_PEARL'),
        9: ('item', 'ITEM_ESCAPE_ROPE'),
    },
    signs={0: 'TÚNEL ROCA|RUTA 10 - PUEBLO LAVANDA'},
),
'KantoRockTunnel_B1F': dict(
    src='RockTunnel_B1F_Frlg',
    requires_flash=False,
    objects={
        1: ('trainer', 'TRAINER_KANTO_DUDLEY', '¡Aquí abajo no llega ni la luz! ¡Ni tú!', '¡Me has deslumbrado!', 'Sube por las escaleras para salir.'),
        3: ('trainer', 'TRAINER_KANTO_ALLEN', '¡Un solo POKéMON me basta para ganarte!', '¡No me bastaba!', 'Tendré que capturar más.'),
        5: ('trainer', 'TRAINER_KANTO_STEVE', '¡Mis POKéMON son de colección!', '¡Mi colección!', 'Algún día tendré todos los POKéMON.'),
        6: ('trainer', 'TRAINER_KANTO_MARTHA', '¡Uf, qué oscuro! ¡Un combate me animará!', '¡Qué desánimo!', 'Aquí abajo hay muchas rocas rompibles.'),
        9: ('item', 'ITEM_MAX_REVIVE'),
        10: ('item', 'ITEM_MAX_ETHER'),
    },
),
}

TRAINERS = [
    # Gimnasio de Azulona
    simple('TRAINER_KANTO_KAY', 'KAY', 'Lass', 'Lass', 66, ['Bellossom', 'Jumpluff', 'Sunflora'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_BRIDGET', 'BRIDGET', 'Beauty', 'Beauty', 66, ['Roserade', 'Vileplume', 'Lilligant'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_TINA', 'TINA', 'Aroma Lady', 'Aroma Lady', 67, ['Tangrowth', 'Leafeon', 'Whimsicott'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_LORI', 'LORI', 'Picnicker', 'Picnicker', 67, ['Exeggutor', 'Breloom', 'Shiftry'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_MARY', 'MARY', 'Aroma Lady', 'Aroma Lady', 68, ['Venusaur', 'Tsareena', 'Meganium'], gender='Female', music='Female'),
    party('TRAINER_KANTO_ERIKA', 'ERIKA', 'Leader', 'Leader Erika Frlg', [
        mon('Roserade', 67, 'Technician', 'Timid', 'Focus Sash', ['Leaf Storm', 'Sludge Bomb', 'Shadow Ball', 'Spikes']),
        mon('Tangrowth', 68, 'Regenerator', 'Relaxed', 'Rocky Helmet', ['Giga Drain', 'Knock Off', 'Sleep Powder', 'Earthquake']),
        mon('Bellossom', 68, 'Chlorophyll', 'Timid', 'Life Orb', ['Quiver Dance', 'Giga Drain', 'Moonblast', 'Sleep Powder']),
        mon('Vileplume', 69, 'Effect Spore', 'Calm', 'Black Sludge', ['Giga Drain', 'Sludge Bomb', 'Moonblast', 'Strength Sap']),
        mon('Leafeon', 69, 'Chlorophyll', 'Jolly', 'Choice Band', ['Leaf Blade', 'Knock Off', 'X-Scissor', 'Double-Edge']),
        mon('Victreebel', 71, 'Chlorophyll', 'Adamant', 'Victreebelite', ['Power Whip', 'Poison Jab', 'Sucker Punch', 'Swords Dance']),
    ], gender='Female', music='Female', items=['Full Restore', 'Full Restore'], extra='Mugshot: Green'),
    # Ruta 8
    simple('TRAINER_KANTO_JULIA', 'JULIA', 'Lass', 'Lass', 64, ['Clefable', 'Wigglytuff', 'Azumarill'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_GLENN', 'GLENN', 'Expert', 'Expert M', 64, ['Porygon-Z', 'Magnezone', 'Starmie'], music='Intense'),
    simple('TRAINER_KANTO_PAIGE', 'PAIGE', 'Lass', 'Lass', 64, ['Ninetales', 'Persian', 'Delcatty'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_MEGAN', 'MEGAN', 'Lass', 'Lass', 65, ['Arcanine', 'Ninetales', 'Raichu'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_RICARDO', 'RICARDO', 'Triathlete', 'Cycling Triathlete M', 65, ['Weezing', 'Muk', 'Skuntank']),
    simple('TRAINER_KANTO_JAREN', 'JAREN', 'Triathlete', 'Cycling Triathlete M', 65, ['Crobat', 'Toxicroak', 'Drapion']),
    # Ruta 9
    simple('TRAINER_KANTO_ALICIA', 'ALICIA', 'Picnicker', 'Picnicker', 61, ['Sunflora', 'Wigglytuff', 'Ninetales'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_JEREMY', 'JEREMY', 'Hiker', 'Hiker', 61, ['Golem', 'Onix', 'Rhydon'], music='Hiker'),
    simple('TRAINER_KANTO_CHRIS', 'CHRIS', 'Camper', 'Camper', 61, ['Sandslash', 'Arcanine', 'Primeape']),
    simple('TRAINER_KANTO_CONNER', 'CONNER', 'Bug Maniac', 'Bug Maniac', 62, ['Scyther', 'Venomoth', 'Beedrill'], music='Suspicious'),
    simple('TRAINER_KANTO_BRICE', 'BRICE', 'Hiker', 'Hiker', 62, ['Machamp', 'Golem', 'Steelix'], music='Hiker'),
    simple('TRAINER_KANTO_CAITLIN', 'CAITLIN', 'Picnicker', 'Picnicker', 62, ['Bellossom', 'Clefable', 'Rapidash'], gender='Female', music='Girl'),
    # Ruta 10
    simple('TRAINER_KANTO_CAROL', 'CAROL', 'Picnicker', 'Picnicker', 62, ['Vileplume', 'Jumpluff', 'Dodrio'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_CLARK', 'CLARK', 'Hiker', 'Hiker', 62, ['Golem', 'Graveler', 'Crustle'], music='Hiker'),
    simple('TRAINER_KANTO_TRENT', 'TRENT', 'Hiker', 'Hiker', 63, ['Rhyperior', 'Steelix', 'Gigalith'], music='Hiker'),
    simple('TRAINER_KANTO_MARK', 'MARK', 'Pokemaniac', 'Pokemaniac', 63, ['Kangaskhan', 'Lapras', 'Marowak'], music='Suspicious'),
    # Túnel Roca
    simple('TRAINER_KANTO_LEAH', 'LEAH', 'Picnicker', 'Picnicker', 62, ['Clefable', 'Victreebel', 'Togekiss'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_LUCAS', 'LUCAS', 'Hiker', 'Hiker', 62, ['Golem', 'Excadrill', 'Probopass'], music='Hiker'),
    simple('TRAINER_KANTO_OLIVER', 'OLIVER', 'Hiker', 'Hiker', 63, ['Steelix', 'Onix', 'Golem'], music='Hiker'),
    simple('TRAINER_KANTO_ASHTON', 'ASHTON', 'Pokemaniac', 'Pokemaniac', 63, ['Marowak', 'Slowbro', 'Kabutops'], music='Suspicious'),
    simple('TRAINER_KANTO_DUDLEY', 'DUDLEY', 'Hiker', 'Hiker', 63, ['Golem', 'Machamp', 'Rhydon'], music='Hiker'),
    simple('TRAINER_KANTO_ALLEN', 'ALLEN', 'Hiker', 'Hiker', 66, ['Rhyperior']),
    simple('TRAINER_KANTO_STEVE', 'STEVE', 'Pokemaniac', 'Pokemaniac', 63, ['Charizard', 'Marowak', 'Aerodactyl'], music='Suspicious'),
    simple('TRAINER_KANTO_MARTHA', 'MARTHA', 'Picnicker', 'Picnicker', 63, ['Venusaur', 'Vileplume', 'Lilligant'], gender='Female', music='Girl'),
]

WILD = [
    wild('MAP_KANTO_ROUTE7', 'gKantoRoute7',
         ['PIDGEOTTO', 'MEOWTH', 'PERSIAN', 'ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'VULPIX', 'GROWLITHE', 'PIDGEOT', 'ARCANINE', 'NINETALES'], 60),
    wild('MAP_KANTO_ROUTE8', 'gKantoRoute8',
         ['PIDGEOTTO', 'MEOWTH', 'PERSIAN', 'EKANS', 'ARBOK', 'VULPIX', 'GROWLITHE', 'ABRA', 'KADABRA', 'PIDGEOT', 'ARCANINE', 'NINETALES'], 60),
    wild('MAP_KANTO_ROUTE9', 'gKantoRoute9',
         ['RATICATE', 'SPEAROW', 'FEAROW', 'EKANS', 'ARBOK', 'NIDORINA', 'NIDORINO', 'SANDSLASH', 'RATICATE', 'NIDOQUEEN', 'NIDOKING', 'FEAROW'], 58),
    wild('MAP_KANTO_ROUTE10', 'gKantoRoute10',
         ['RATICATE', 'SPEAROW', 'FEAROW', 'EKANS', 'ARBOK', 'VOLTORB', 'ELECTRODE', 'MAGNETON', 'ELECTABUZZ', 'NIDOQUEEN', 'NIDOKING', 'MAGNEZONE'], 58),
    wild('MAP_KANTO_ROCK_TUNNEL_1F', 'gKantoRockTunnel_1F',
         ['ZUBAT', 'GOLBAT', 'GEODUDE', 'GRAVELER', 'MACHOKE', 'ONIX', 'GRAVELER', 'GOLBAT', 'MAROWAK', 'KANGASKHAN', 'STEELIX', 'CROBAT'], 58, rate=7),
    wild('MAP_KANTO_ROCK_TUNNEL_B1F', 'gKantoRockTunnel_B1F',
         ['ZUBAT', 'GOLBAT', 'GEODUDE', 'GRAVELER', 'MACHOKE', 'ONIX', 'GRAVELER', 'GOLBAT', 'MAROWAK', 'KANGASKHAN', 'STEELIX', 'CROBAT'], 59, rate=7),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_CELADON_CITY', 'map': 'MAP_KANTO_CELADON_CITY', 'x': 48, 'y': 12,
     'respawn_map': 'MAP_KANTO_CELADON_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_CELADON_CITY_POKEMON_CENTER_1F_NURSE'},
    {'id': 'HEAL_LOCATION_KANTO_LAVENDER_TOWN', 'map': 'MAP_KANTO_LAVENDER_TOWN', 'x': 6, 'y': 6,
     'respawn_map': 'MAP_KANTO_LAVENDER_TOWN_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_LAVENDER_TOWN_POKEMON_CENTER_1F_NURSE'},
    {'id': 'HEAL_LOCATION_KANTO_ROUTE10', 'map': 'MAP_KANTO_ROUTE10', 'x': 13, 'y': 21,
     'respawn_map': 'MAP_KANTO_ROUTE10_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_ROUTE10_POKEMON_CENTER_1F_NURSE'},
]
