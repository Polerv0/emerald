# Kanto (postgame), tanda 5: Rutas 12-15 y Ciudad Fucsia (Koga).
from kanto_maps import party, mon, simple, gym_leader
from kanto_zona3 import wild, pc

KOGA_P, KOGA_S, KOGA_T = gym_leader(
    'KantoFuchsiaCity_Gym', 'TRAINER_KANTO_KOGA', 'KOGA', 5, 'MEDALLA ALMA',
    'ITEM_GLIMMORANITE', 'GLIMMORANITA',
    intro='KOGA: ¡Fu, fu, fu! ¿Has encontrado el camino entre mis muros invisibles?|Un ninja nunca se deja ver… pero hoy haré una excepción por el CAMPEÓN de HOENN.|¡Contempla el arte del veneno y la confusión!',
    defeat='¡Mm! Has superado mis técnicas ninja.|Te has ganado la MEDALLA ALMA.',
    badge_info='KOGA: La MEDALLA ALMA es prueba de que tu espíritu no se envenena con facilidad.|Toma también esto. Lo encontré en una cueva de PALDEA durante mi entrenamiento.',
    stone_info='KOGA: Es una GLIMMORANITA. GLIMMORA megaevoluciona y su veneno cristalino lo atraviesa todo.|¡Fu, fu, fu! Te queda poco para la MESETA AÑIL.',
    post='KOGA: Mi hija JANINE algún día ocupará mi lugar.|Me gustaría que combatiera contigo.',
)

MAPS = {
# ------------------------------------------------------------------ RUTA 12
'KantoRoute12_NorthEntrance_1F': dict(
    src='Route12_NorthEntrance_1F_Frlg',
    objects={0: ('npc', 'Al norte, PUEBLO LAVANDA. Al sur, la RUTA 12 y el puente de los pescadores.')},
),
'KantoRoute12': dict(
    src='Route12_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_NED', '¡Pican, pican! ¡Ay, no, eres tú!', '¡Se me ha escapado!', 'En este puente se pesca de maravilla.'),
        2: ('trainer', 'TRAINER_KANTO_HANK', '¡Llevo aquí desde el amanecer!', '¡Ni un pez y encima pierdo!', 'Mañana vengo antes.'),
        5: ('trainer', 'TRAINER_KANTO_LUCA', '¡Yeah! ¡Mis POKéMON tienen mucho ritmo!', '¡Me he desafinado!', 'Necesito ensayar más.'),
        6: ('trainer', 'TRAINER_KANTO_JUSTIN', '¡Acampo junto al mar! ¡Combate!', '¡Ola de derrota!', 'Sigue al sur y llegarás a la RUTA 13.'),
        7: ('trainer', 'TRAINER_KANTO_ANDREW', '¡He pescado un GYARADOS enorme! ¿Quieres verlo?', '¡Qué mordisco!', 'Hay que tener paciencia para pescar… y para combatir.'),
        8: ('cut', 'FLAG_TEMP_12'),
        9: ('item', 'ITEM_PP_UP'),
        10: ('item', 'ITEM_IRON'),
        13: ('cut', 'FLAG_TEMP_13'),
    },
    signs={0: 'RUTA 12|Al norte, PUEBLO LAVANDA.', 1: 'ZONA DE PESCA|Pesca deportiva todo el año.'},
),
# ------------------------------------------------------------------ RUTA 13
'KantoRoute13': dict(
    src='Route13_Frlg',
    objects={
        1: ('trainer', 'TRAINER_KANTO_SEBASTIAN', '¡Mi guitarra y mis POKéMON hacen mucho ruido!', '¡Se me ha roto una cuerda!', 'Voy a componer una canción sobre ti.'),
        3: ('trainer', 'TRAINER_KANTO_SHEILA', '¡Mis POKéMON son tan bonitos como yo!', '¡Qué feo perder!', 'El laberinto de vallas confunde a todo el mundo.'),
        5: ('trainer', 'TRAINER_KANTO_VALERIE', '¡Estas vallas son un laberinto! ¡Combate para despejarme!', '¡Más perdida que antes!', 'Creo que la salida está al oeste.'),
        7: ('trainer', 'TRAINER_KANTO_ROBERT', '¡Rock and roll, CAMPEÓN!', '¡Fin del concierto!', 'Hasta la próxima gira.'),
        9: ('trainer', 'TRAINER_KANTO_JARED', '¡Los MOTEROS mandamos en esta costa!', '¡Me has adelantado!', 'Hay más MOTEROS en la RUTA 14.'),
        10: ('cut', 'FLAG_TEMP_12'),
    },
    signs={
        0: 'RUTA 13|Al norte, RUTA 12.',
        1: 'TRUCOS DEL ENTRENADOR|Mira bien el suelo: a veces hay objetos escondidos.',
        2: 'TRUCOS DEL ENTRENADOR|En un combate, cambiar de POKéMON a tiempo es media victoria.',
    },
),
# ------------------------------------------------------------------ RUTA 14
'KantoRoute14': dict(
    src='Route14_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_GERALD', '¡Brum! ¡Fuera de mi carretera!', '¡He derrapado!', 'Vale, vale, la carretera es de todos.'),
        2: ('trainer', 'TRAINER_KANTO_BECK', '¡Toco en una banda de rock! ¡Escucha esto!', '¡Abucheos!', 'Mis fans me van a abandonar.'),
        4: ('trainer', 'TRAINER_KANTO_ISAAC', '¡Mis POKéMON huelen a gasolina!', '¡Me he quedado tirado!', 'CIUDAD FUCSIA está al oeste por la RUTA 15.'),
        6: ('trainer', 'TRAINER_KANTO_MITCH', '¡Un solo más y me retiro! ¡Combate!', '¡Retirado!', 'Era broma, sigo tocando.'),
        9: ('trainer', 'TRAINER_KANTO_BENNY', '¡Llevo toda la vida en la carretera!', '¡Parada obligatoria!', 'Ten cuidado con KOGA, es un ninja de verdad.'),
        10: ('cut', 'FLAG_TEMP_12'),
        11: ('cut', 'FLAG_TEMP_13'),
        12: ('cut', 'FLAG_TEMP_14'),
    },
    signs={0: 'RUTA 14|Al oeste, CIUDAD FUCSIA.'},
),
# ------------------------------------------------------------------ RUTA 15
'KantoRoute15_WestEntrance_1F': dict(
    src='Route15_WestEntrance_1F_Frlg',
    objects={0: ('npc', 'Al oeste, CIUDAD FUCSIA. ¡Bienvenido!')},
),
'KantoRoute15': dict(
    src='Route15_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_YAZMIN', '¡Qué día tan bonito para un picnic y un combate!', '¡Se me ha volcado la cesta!', 'FUCSIA está muy cerca.'),
        2: ('trainer', 'TRAINER_KANTO_CHESTER', '¡Mi última canción se llama «Derrota»! ¡Para ti!', '¡Era para mí!', 'Me voy a dedicar al pop.'),
        4: ('trainer', 'TRAINER_KANTO_OLIVIA', '¡Vengo de la ZONA SAFARI! ¡Mira qué POKéMON!', '¡Mis POKéMON del SAFARI!', 'La ZONA SAFARI está cerrada por reformas.'),
        6: ('trainer', 'TRAINER_KANTO_ERNEST', '¡El último MOTERO de la costa! ¡Prepárate!', '¡Fin del trayecto!', 'Me voy a vender la moto.'),
        11: ('trainer', 'TRAINER_KANTO_RON', '¡Entreno el cuerpo y la mente junto al mar!', '¡Me falta entrenamiento!', 'Volveré a meditar en la playa.'),
        10: ('item', 'ITEM_TM18'),
    },
    signs={0: 'RUTA 15|Al oeste, CIUDAD FUCSIA.'},
),
# ------------------------------------------------------------------ CIUDAD FUCSIA
'KantoFuchsiaCity': dict(
    src='FuchsiaCity_Frlg',
    objects={
        0: ('npc', '¡En FUCSIA hay POKéMON de la ZONA SAFARI en exposición!'),
        1: ('npc', 'SLOWPOKE: … … ¿Slow?'),
        2: ('npc', 'VOLTORB: ¡Bzzz!'),
        3: ('npc', '¿Has visto al KANGASKHAN? ¡Lleva a su cría en la bolsa!'),
        4: ('npc', 'CHANSEY: ¡Chaaan-sey!'),
        5: ('npc', 'La ZONA SAFARI está cerrada por obras.|¡Quería capturar un TAUROS!'),
        6: ('npc', 'LAPRAS: ¡Laaa!'),
        7: ('npc', 'KOGA, el líder del GIMNASIO, es un ninja.|Su GIMNASIO tiene muros invisibles… ¡Yo siempre me choco!'),
        9: ('npc', 'KANGASKHAN: ¡Kangas!'),
        10: ('cut', 'FLAG_TEMP_12'),
        11: ('cut', 'FLAG_TEMP_13'),
        12: ('cut', 'FLAG_TEMP_14'),
        13: ('cut', 'FLAG_TEMP_15'),
        14: ('npc', 'Mis POKéMON bicho no tienen nada que hacer contra KOGA…'),
    },
    signs={
        0: 'CIUDAD FUCSIA|Un remanso de belleza rosa.',
        1: 'ZONA SAFARI|Cerrada por reformas.',
        2: 'GIMNASIO POKéMON de CIUDAD FUCSIA|LÍDER: KOGA|¡El maestro ninja del veneno!',
        4: 'VOLTORB|El POKéMON bola.',
        5: 'SLOWPOKE|El POKéMON atontado.',
        6: 'CHANSEY|El POKéMON huevo.',
        7: 'KANGASKHAN|El POKéMON padre.',
        9: 'LAPRAS|El POKéMON transporte.',
    },
),
'KantoFuchsiaCity_PokemonCenter_1F': dict(
    src='FuchsiaCity_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'Al sur de FUCSIA está el mar. Con SURF llegarías a ISLA CANELA.|Pero ahora el paso está cerrado.'),
        2: ('npc', 'Contra KOGA usa POKéMON de tipo tierra o psíquico.'),
        3: ('npc', '¡He venido en bici por la RUTA 18! … ¿Que está cerrada? Pues no me había dado cuenta.'),
    },
    **pc('KantoFuchsiaCity_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_FUCHSIA_CITY'),
),
'KantoFuchsiaCity_Mart': dict(
    src='FuchsiaCity_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_GREAT_BALL', 'ITEM_ULTRA_BALL', 'ITEM_SAFARI_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION',
                     'ITEM_FULL_RESTORE', 'ITEM_REVIVE', 'ITEM_FULL_HEAL', 'ITEM_ANTIDOTE', 'ITEM_MAX_REPEL']),
        1: ('npc', 'Contra KOGA, lleva muchos ANTÍDOTOS. ¡Créeme!'),
        2: ('npc', 'Las SAFARI BALL ya no sirven para nada… pero son muy bonitas.'),
    },
),
'KantoFuchsiaCity_Gym': dict(
    src='FuchsiaCity_Gym_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_KAYDEN', '¡Mis malabares hipnotizan a cualquiera!', '¡Se me han caído las bolas!', 'Hay paredes que no se ven. ¡Tantea bien!'),
        2: ('trainer', 'TRAINER_KANTO_KIRK', '¡Ja! ¡Te has chocado con un muro invisible!', '¡Me he chocado yo!', 'KOGA está en el centro.'),
        3: ('trainer', 'TRAINER_KANTO_EDGAR', '¡Mis POKéMON venenosos están bien domados!', '¡Se me han escapado!', 'Cuidado con el veneno de KOGA.'),
        4: ('trainer', 'TRAINER_KANTO_PHIL', '¡Domar POKéMON venenosos es un arte!', '¡Qué mordedura!', 'KOGA es el mejor domador de todos.'),
        5: ('trainer', 'TRAINER_KANTO_NATE', '¡Mírame bien… y piérdete!', '¡Me he perdido yo!', 'Los muros invisibles cambian tu forma de pensar.'),
        6: ('script', KOGA_P),
        7: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo veneno.|Hay muros invisibles por todas partes. ¡Tantea el camino!|Usa POKéMON de tipo tierra o psíquico. ¡Y ojo con la MEGA-GLIMMORA de KOGA: sus ataques de roca y veneno pegan durísimo!'),
    },
    signs={0: 'GIMNASIO POKéMON de CIUDAD FUCSIA|LÍDER: KOGA', 1: 'GIMNASIO POKéMON de CIUDAD FUCSIA|LÍDER: KOGA'},
    extra_scripts=KOGA_S,
    texts=KOGA_T,
),
}

TRAINERS = [
    # Ruta 12
    simple('TRAINER_KANTO_NED', 'NED', 'Fisherman', 'Fisherman', 63, ['Gyarados', 'Seaking', 'Kingler']),
    simple('TRAINER_KANTO_HANK', 'HANK', 'Fisherman', 'Fisherman', 63, ['Cloyster', 'Tentacruel', 'Starmie']),
    simple('TRAINER_KANTO_LUCA', 'LUCA', 'Rocker Frlg', 'Rocker Frlg', 63, ['Electabuzz', 'Toxtricity', 'Electrode']),
    simple('TRAINER_KANTO_JUSTIN', 'JUSTIN', 'Camper', 'Camper', 64, ['Arcanine', 'Nidoking', 'Sandslash']),
    simple('TRAINER_KANTO_ANDREW', 'ANDREW', 'Fisherman', 'Fisherman', 64, ['Gyarados', 'Lanturn', 'Dragonair']),
    # Ruta 13
    simple('TRAINER_KANTO_SEBASTIAN', 'SEBASTIAN', 'Rocker Frlg', 'Rocker Frlg', 64, ['Exploud', 'Magnezone', 'Electivire']),
    simple('TRAINER_KANTO_SHEILA', 'SHEILA', 'Beauty', 'Beauty', 64, ['Milotic', 'Ninetales', 'Persian'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_VALERIE', 'VALERIE', 'Picnicker', 'Picnicker', 64, ['Clefable', 'Dodrio', 'Bellossom'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_ROBERT', 'ROBERT', 'Rocker Frlg', 'Rocker Frlg', 65, ['Jolteon', 'Raichu', 'Rotom']),
    simple('TRAINER_KANTO_JARED', 'JARED', 'Biker Frlg', 'Biker Frlg', 65, ['Weezing', 'Muk', 'Scrafty']),
    # Ruta 14
    simple('TRAINER_KANTO_GERALD', 'GERALD', 'Biker Frlg', 'Biker Frlg', 65, ['Weezing', 'Crobat', 'Salazzle']),
    simple('TRAINER_KANTO_BECK', 'BECK', 'Rocker Frlg', 'Rocker Frlg', 65, ['Magnezone', 'Ampharos', 'Toxtricity']),
    simple('TRAINER_KANTO_ISAAC', 'ISAAC', 'Biker Frlg', 'Biker Frlg', 66, ['Muk', 'Houndoom', 'Drapion']),
    simple('TRAINER_KANTO_MITCH', 'MITCH', 'Rocker Frlg', 'Rocker Frlg', 66, ['Electivire', 'Lanturn', 'Electrode']),
    simple('TRAINER_KANTO_BENNY', 'BENNY', 'Biker Frlg', 'Biker Frlg', 66, ['Skuntank', 'Toxicroak', 'Weezing']),
    # Ruta 15
    simple('TRAINER_KANTO_YAZMIN', 'YAZMIN', 'Picnicker', 'Picnicker', 66, ['Bellossom', 'Togekiss', 'Ninetales'], gender='Female', music='Girl'),
    simple('TRAINER_KANTO_CHESTER', 'CHESTER', 'Rocker Frlg', 'Rocker Frlg', 66, ['Electivire', 'Magnezone', 'Exploud']),
    simple('TRAINER_KANTO_OLIVIA', 'OLIVIA', 'Beauty', 'Beauty', 67, ['Kangaskhan', 'Tauros', 'Chansey'], gender='Female', music='Female'),
    simple('TRAINER_KANTO_ERNEST', 'ERNEST', 'Biker Frlg', 'Biker Frlg', 67, ['Weezing', 'Muk', 'Crobat']),
    simple('TRAINER_KANTO_RON', 'RON', 'Black Belt', 'Black Belt', 67, ['Hitmonlee', 'Hitmonchan', 'Machamp']),
    # Gimnasio de Fucsia
    simple('TRAINER_KANTO_KAYDEN', 'KAYDEN', 'Juggler Frlg', 'Juggler Frlg', 69, ['Hypno', 'Mr. Mime', 'Bronzong']),
    simple('TRAINER_KANTO_KIRK', 'KIRK', 'Juggler Frlg', 'Juggler Frlg', 69, ['Electrode', 'Hypno', 'Alakazam']),
    simple('TRAINER_KANTO_EDGAR', 'EDGAR', 'Tamer Frlg', 'Tamer Frlg', 70, ['Arbok', 'Seviper', 'Nidoking']),
    simple('TRAINER_KANTO_PHIL', 'PHIL', 'Tamer Frlg', 'Tamer Frlg', 70, ['Arbok', 'Drapion', 'Nidoqueen']),
    simple('TRAINER_KANTO_NATE', 'NATE', 'Juggler Frlg', 'Juggler Frlg', 71, ['Hypno', 'Venomoth', 'Ariados']),
    party('TRAINER_KANTO_KOGA', 'KOGA', 'Leader', 'Leader Koga Frlg', [
        mon('Crobat', 70, 'Infiltrator', 'Jolly', 'Heavy-Duty Boots', ['Brave Bird', 'Cross Poison', 'U-turn', 'Roost']),
        mon('Toxicroak', 71, 'Dry Skin', 'Adamant', 'Life Orb', ['Gunk Shot', 'Drain Punch', 'Sucker Punch', 'Swords Dance']),
        mon('Weezing-Galar', 71, 'Neutralizing Gas', 'Bold', 'Black Sludge', ['Strange Steam', 'Sludge Bomb', 'Will-O-Wisp', 'Toxic Spikes']),
        mon('Drapion', 72, 'Sniper', 'Jolly', 'Scope Lens', ['Knock Off', 'Poison Jab', 'Earthquake', 'Night Slash']),
        mon('Muk-Alola', 72, 'Poison Touch', 'Adamant', 'Assault Vest', ['Knock Off', 'Poison Jab', 'Drain Punch', 'Shadow Sneak']),
        mon('Glimmora', 74, 'Toxic Debris', 'Modest', 'Glimmoranite', ['Power Gem', 'Sludge Wave', 'Earth Power', 'Stealth Rock']),
    ], items=['Full Restore', 'Full Restore'], extra='Mugshot: Purple'),
]

WILD = [
    wild('MAP_KANTO_ROUTE12', 'gKantoRoute12',
         ['ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'VENONAT', 'VENOMOTH', 'PIDGEOTTO', 'FARFETCHD', 'SNORLAX', 'PIDGEOT', 'VILEPLUME', 'VICTREEBEL'], 61),
    wild('MAP_KANTO_ROUTE13', 'gKantoRoute13',
         ['ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'VENONAT', 'VENOMOTH', 'PIDGEOTTO', 'FARFETCHD', 'DITTO', 'PIDGEOT', 'VILEPLUME', 'VICTREEBEL'], 61),
    wild('MAP_KANTO_ROUTE14', 'gKantoRoute14',
         ['ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'VENONAT', 'VENOMOTH', 'PIDGEOTTO', 'DITTO', 'PIDGEOT', 'TAUROS', 'VILEPLUME', 'VICTREEBEL'], 62),
    wild('MAP_KANTO_ROUTE15', 'gKantoRoute15',
         ['ODDISH', 'GLOOM', 'BELLSPROUT', 'WEEPINBELL', 'VENONAT', 'VENOMOTH', 'PIDGEOTTO', 'DITTO', 'PIDGEOT', 'KANGASKHAN', 'VILEPLUME', 'VICTREEBEL'], 62),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_FUCHSIA_CITY', 'map': 'MAP_KANTO_FUCHSIA_CITY', 'x': 25, 'y': 32,
     'respawn_map': 'MAP_KANTO_FUCHSIA_CITY_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_FUCHSIA_CITY_POKEMON_CENTER_1F_NURSE'},
]
