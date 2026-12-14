# Kanto (postgame), tanda 6: Rutas 19-21 e Isla Canela (Blaine).
import os, re
from kanto_maps import party, mon, simple, gym_leader
from kanto_zona3 import wild, pc

BLAINE_P, BLAINE_S, BLAINE_T = gym_leader(
    'KantoCinnabarIsland_Gym', 'TRAINER_KANTO_BLAINE', 'BLAINE', 7, 'MEDALLA VOLCÁN',
    'ITEM_DELPHOXITE', 'DELPHOXITA',
    intro='BLAINE: ¡Uooooh! ¡El CAMPEÓN de HOENN en mi GIMNASIO!|Hoy no hay preguntas: las puertas están abiertas para ti.|¡Mis POKéMON de fuego te reducirán a cenizas! ¡Espero que hayas traído ANTIQUEMAR!',
    defeat='¡Me he quemado yo solo!|Te has ganado la MEDALLA VOLCÁN.',
    badge_info='BLAINE: ¡La MEDALLA VOLCÁN arde como tu espíritu de combate!|Y toma esto. Me lo trajo un amigo científico de KALOS.',
    stone_info='BLAINE: ¡Es una DELPHOXITA! DELPHOX megaevoluciona y sus llamas psíquicas no tienen rival.|Ya solo te queda un GIMNASIO: el de CIUDAD VERDE.',
    post='BLAINE: ¡Uooh! Hacía años que no sentía un combate tan ardiente.|Vuelve cuando quieras… ¡y trae la respuesta a mi próxima adivinanza!',
)

# Abre las seis puertas del concurso de preguntas (metatiles copiados de RojoFuego).
_frlg = open(os.path.join(os.path.dirname(__file__), '../../data/maps/CinnabarIsland_Gym_Frlg/scripts.inc')).read()
_doors = ''
for n in range(1, 7):
    body = _frlg.split(f'CinnabarIsland_Gym_EventScript_OpenDoor{n}::\n')[1].split('\treturn')[0]
    _doors += ''.join(l + '\n' for l in body.splitlines() if 'setmetatile' in l)
CINNABAR_GYM_SCRIPTS = 'KantoCinnabarIsland_Gym_OnLoad:\n' + _doors + '\tend\n'

MAPS = {
# ------------------------------------------------------------------ RUTA 19
'KantoRoute19': dict(
    src='Route19_Frlg',
    objects={
        2: ('trainer', 'TRAINER_KANTO_TONY', '¡Nado hasta ISLA CANELA todos los días!', '¡Me he quedado sin aire!', 'Sigue hacia el sur y luego al oeste.'),
        4: ('trainer', 'TRAINER_KANTO_DOUGLAS', '¡El mar es mi gimnasio!', '¡Glub, glub!', 'Mis POKéMON nadan mejor que yo.'),
        6: ('trainer', 'TRAINER_KANTO_AXLE', '¡Cuidado con las corrientes!', '¡Me arrastra la corriente!', 'ISLA CANELA está al oeste.'),
        8: ('trainer', 'TRAINER_KANTO_CONNIE', '¡Las nadadoras somos las más rápidas!', '¡Qué ola de derrota!', 'Hay unas ISLAS ESPUMA en la RUTA 20, pero están cerradas.'),
    },
    signs={0: 'RUTA 19|CIUDAD FUCSIA - ISLA CANELA'},
),
# ------------------------------------------------------------------ RUTA 20
'KantoRoute20': dict(
    src='Route20_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_MELISSA', '¡Ya casi llegas a ISLA CANELA!', '¡Me hundo!', 'En ISLA CANELA hay un volcán.'),
        4: ('trainer', 'TRAINER_KANTO_DEAN', '¡Mis POKéMON de agua son imbatibles en el mar!', '¡Hundidos!', 'Pues sí que eran batibles.'),
        6: ('trainer', 'TRAINER_KANTO_BARRY', '¡Llevo tres horas nadando! ¡Combate!', '¡Ya no puedo más!', 'Me voy a flotar un rato.'),
        9: ('trainer', 'TRAINER_KANTO_TIFFANY', '¡Las ISLAS ESPUMA están heladas por dentro!', '¡Brrr!', 'Dicen que allí vive un pájaro legendario de hielo.'),
    },
    signs={0: 'ISLAS ESPUMA|Cerradas por desprendimientos.', 1: 'ISLAS ESPUMA|Cerradas por desprendimientos.'},
),
# ------------------------------------------------------------------ RUTA 21
'KantoRoute21_North': dict(
    src='Route21_North_Frlg',
    objects={
        0: ('trainer', 'TRAINER_KANTO_RONALD', '¡Desde PUEBLO PALETA se pesca de maravilla!', '¡Se me ha roto el sedal!', 'Al sur está ISLA CANELA.'),
        2: ('trainer', 'TRAINER_KANTO_SPENCER', '¡Nado de PALETA a CANELA sin parar!', '¡Necesito parar!', 'Me quedan muchas brazadas.'),
        3: ('trainer', 'TRAINER_KANTO_LIL', '¡El agua está buenísima! ¡Y mis POKéMON, también!', '¡Ay, qué fría!', 'Los entrenadores de HOENN nadáis muy bien.'),
    },
),
'KantoRoute21_South': dict(
    src='Route21_South_Frlg',
    objects={
        1: ('trainer', 'TRAINER_KANTO_NOLAN', '¡Pesco junto a ISLA CANELA desde hace treinta años!', '¡Treinta años para esto!', 'Los peces de aquí pican mucho.'),
        2: ('trainer', 'TRAINER_KANTO_JACK', '¡Soy el mejor nadador de la RUTA 21!', '¡Ya no lo soy!', 'Sigue al norte para llegar a PUEBLO PALETA.'),
        4: ('trainer', 'TRAINER_KANTO_ROLAND', '¡Combatamos en el agua!', '¡Me he quedado sin fuerzas!', 'ISLA CANELA está justo al sur.'),
    },
),
# ------------------------------------------------------------------ ISLA CANELA
'KantoCinnabarIsland': dict(
    src='CinnabarIsland_Frlg',
    objects={
        0: ('npc', 'ISLA CANELA tiene un volcán. ¡Por eso BLAINE adora el fuego!'),
        1: ('npc', 'La vieja MANSIÓN POKéMON está en ruinas.|Dicen que allí se creó un POKéMON muy peligroso…'),
    },
    signs={
        0: 'ISLA CANELA|La isla del fuego ardiente.',
        1: 'LABORATORIO POKéMON|Cerrado por obras.',
        2: 'GIMNASIO POKéMON de ISLA CANELA|LÍDER: BLAINE|¡El ardiente maestro de las adivinanzas!',
        3: 'LABORATORIO POKéMON|Cerrado por obras.',
    },
),
'KantoCinnabarIsland_PokemonCenter_1F': dict(
    src='CinnabarIsland_PokemonCenter_1F_Frlg',
    objects={
        0: ('nurse',),
        1: ('npc', 'Contra BLAINE, los POKéMON de agua, tierra y roca son la mejor opción.'),
        2: ('npc', 'En el LABORATORIO de aquí revivían fósiles.|Ahora lo están reformando.'),
        3: ('npc', '¡He llegado nadando desde PUEBLO PALETA!'),
    },
    **pc('KantoCinnabarIsland_PokemonCenter_1F', 'HEAL_LOCATION_KANTO_CINNABAR_ISLAND'),
),
'KantoCinnabarIsland_Mart': dict(
    src='CinnabarIsland_Mart_Frlg',
    objects={
        0: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_DIVE_BALL', 'ITEM_HYPER_POTION', 'ITEM_MAX_POTION', 'ITEM_FULL_RESTORE',
                     'ITEM_REVIVE', 'ITEM_FULL_HEAL', 'ITEM_BURN_HEAL', 'ITEM_MAX_REPEL']),
        1: ('npc', 'Contra BLAINE, compra ANTIQUEMAR. ¡Muchos!'),
        2: ('npc', 'Las DIVE BALL funcionan de maravilla con los POKéMON del mar.'),
    },
),
'KantoCinnabarIsland_Gym': dict(
    src='CinnabarIsland_Gym_Frlg',
    map_scripts='\tmap_script MAP_SCRIPT_ON_LOAD, KantoCinnabarIsland_Gym_OnLoad\n',
    objects={
        0: ('trainer', 'TRAINER_KANTO_QUINN', '¡Hoy no hay preguntas, pero sí combate!', '¡Me he quemado!', 'BLAINE está al fondo a la izquierda.'),
        2: ('trainer', 'TRAINER_KANTO_AVERY', 'Estudio la combustión de los POKéMON de fuego.', '¡Experimento fallido!', 'Mis cálculos decían que ganaba yo.'),
        3: ('trainer', 'TRAINER_KANTO_RAMON', '¡Un solo POKéMON, pero arde como diez!', '¡Apagado!', 'BLAINE tiene POKéMON todavía más calientes.'),
        4: ('trainer', 'TRAINER_KANTO_DEREK', '¡El fuego lo purifica todo!', '¡Me has apagado!', 'Contra BLAINE, lleva agua. Mucha agua.'),
        6: ('trainer', 'TRAINER_KANTO_ZAC', '¡Soy el último antes de BLAINE!', '¡Ya no soy nada!', 'Adelante, BLAINE te espera.'),
        7: ('script', BLAINE_P),
        8: ('npc', '¡Hola, aspirante! Este GIMNASIO es de tipo fuego.|Normalmente hay que acertar preguntas, pero hoy BLAINE ha abierto todas las puertas.|Usa POKéMON de agua, tierra o roca. ¡Y cuidado con su MEGA-DELPHOX, que levita y es inmune a tierra!'),
    },
    signs={0: 'GIMNASIO POKéMON de ISLA CANELA|LÍDER: BLAINE', 1: 'GIMNASIO POKéMON de ISLA CANELA|LÍDER: BLAINE',
           14: 'Es una foto de BLAINE de joven, junto a un científico… ¿El SEÑOR FUJI?'},
    extra_scripts=CINNABAR_GYM_SCRIPTS + BLAINE_S,
    texts=BLAINE_T,
),
}

TRAINERS = [
    # Ruta 19
    simple('TRAINER_KANTO_TONY', 'TONY', 'Swimmer M', 'Swimmer M', 68, ['Starmie', 'Kingdra', 'Cloyster'], music='Swimmer'),
    simple('TRAINER_KANTO_DOUGLAS', 'DOUGLAS', 'Swimmer M', 'Swimmer M', 68, ['Golduck', 'Poliwrath', 'Seaking'], music='Swimmer'),
    simple('TRAINER_KANTO_AXLE', 'AXLE', 'Swimmer M', 'Swimmer M', 68, ['Tentacruel', 'Kingler', 'Dewgong'], music='Swimmer'),
    simple('TRAINER_KANTO_CONNIE', 'CONNIE', 'Swimmer F', 'Swimmer F', 69, ['Milotic', 'Vaporeon', 'Lapras'], gender='Female', music='Swimmer'),
    # Ruta 20
    simple('TRAINER_KANTO_MELISSA', 'MELISSA', 'Swimmer F', 'Swimmer F', 69, ['Seaking', 'Starmie', 'Azumarill'], gender='Female', music='Swimmer'),
    simple('TRAINER_KANTO_DEAN', 'DEAN', 'Swimmer M', 'Swimmer M', 69, ['Gyarados', 'Kingdra', 'Tentacruel'], music='Swimmer'),
    simple('TRAINER_KANTO_BARRY', 'BARRY', 'Swimmer M', 'Swimmer M', 70, ['Cloyster', 'Slowbro', 'Walrein'], music='Swimmer'),
    simple('TRAINER_KANTO_TIFFANY', 'TIFFANY', 'Swimmer F', 'Swimmer F', 70, ['Dewgong', 'Lapras', 'Cloyster'], gender='Female', music='Swimmer'),
    # Ruta 21
    simple('TRAINER_KANTO_RONALD', 'RONALD', 'Fisherman', 'Fisherman', 70, ['Gyarados', 'Seaking', 'Octillery']),
    simple('TRAINER_KANTO_SPENCER', 'SPENCER', 'Swimmer M', 'Swimmer M', 70, ['Tentacruel', 'Golduck', 'Floatzel'], music='Swimmer'),
    simple('TRAINER_KANTO_LIL', 'LIL', 'Swimmer F', 'Swimmer F', 70, ['Starmie', 'Vaporeon', 'Primarina'], gender='Female', music='Swimmer'),
    simple('TRAINER_KANTO_NOLAN', 'NOLAN', 'Fisherman', 'Fisherman', 70, ['Kingler', 'Gyarados', 'Whiscash']),
    simple('TRAINER_KANTO_JACK', 'JACK', 'Swimmer M', 'Swimmer M', 70, ['Poliwrath', 'Kingdra', 'Gyarados'], music='Swimmer'),
    simple('TRAINER_KANTO_ROLAND', 'ROLAND', 'Swimmer M', 'Swimmer M', 71, ['Cloyster', 'Tentacruel', 'Swampert'], music='Swimmer'),
    # Gimnasio de Canela
    simple('TRAINER_KANTO_QUINN', 'QUINN', 'Burglar Frlg', 'Burglar Frlg', 72, ['Arcanine', 'Ninetales', 'Houndoom']),
    simple('TRAINER_KANTO_AVERY', 'AVERY', 'Super Nerd Frlg', 'Super Nerd Frlg', 72, ['Magmar', 'Rapidash', 'Camerupt']),
    simple('TRAINER_KANTO_RAMON', 'RAMON', 'Burglar Frlg', 'Burglar Frlg', 75, ['Charizard']),
    simple('TRAINER_KANTO_DEREK', 'DEREK', 'Super Nerd Frlg', 'Super Nerd Frlg', 73, ['Rapidash', 'Torkoal', 'Flareon']),
    simple('TRAINER_KANTO_ZAC', 'ZAC', 'Super Nerd Frlg', 'Super Nerd Frlg', 73, ['Magmortar', 'Arcanine', 'Typhlosion']),
    party('TRAINER_KANTO_BLAINE', 'BLAINE', 'Leader', 'Leader Blaine Frlg', [
        mon('Ninetales', 74, 'Drought', 'Timid', 'Heat Rock', ['Flamethrower', 'Solar Beam', 'Nasty Plot', 'Extrasensory']),
        mon('Arcanine', 75, 'Intimidate', 'Adamant', 'Choice Band', ['Flare Blitz', 'Extreme Speed', 'Close Combat', 'Wild Charge']),
        mon('Magmortar', 75, 'Flame Body', 'Modest', 'Life Orb', ['Fire Blast', 'Thunderbolt', 'Focus Blast', 'Psychic']),
        mon('Houndoom', 76, 'Flash Fire', 'Timid', 'Focus Sash', ['Dark Pulse', 'Flamethrower', 'Nasty Plot', 'Sludge Bomb']),
        mon('Volcarona', 76, 'Flame Body', 'Timid', 'Heavy-Duty Boots', ['Quiver Dance', 'Fiery Dance', 'Bug Buzz', 'Giga Drain']),
        mon('Delphox', 78, 'Magician', 'Timid', 'Delphoxite', ['Mystical Fire', 'Psyshock', 'Focus Blast', 'Nasty Plot']),
    ], items=['Full Restore', 'Full Restore'], extra='Mugshot: Pink'),
]

def surf(map_, label, species, base):
    off = [(0, 4), (2, 6), (4, 8), (4, 8), (6, 10)]
    return {'map': map_, 'base_label': label, 'water_mons': {'encounter_rate': 4, 'mons': [
        {'min_level': base + a, 'max_level': base + b, 'species': 'SPECIES_' + s} for (a, b), s in zip(off, species)]}}

SEA = ['TENTACRUEL', 'TENTACOOL', 'LAPRAS', 'STARMIE', 'DEWGONG']
WILD = [
    surf('MAP_KANTO_ROUTE19', 'gKantoRoute19', SEA, 62),
    surf('MAP_KANTO_ROUTE20', 'gKantoRoute20', SEA, 63),
    surf('MAP_KANTO_ROUTE21_NORTH', 'gKantoRoute21_North', SEA, 63),
    dict(wild('MAP_KANTO_ROUTE21_SOUTH', 'gKantoRoute21_South',
              ['PIDGEOTTO', 'RATICATE', 'TANGELA', 'TANGROWTH', 'PIDGEOT', 'RATICATE', 'TANGELA', 'PIDGEOT', 'MR_MIME', 'TANGROWTH', 'CHANSEY', 'KANGASKHAN'], 63),
         **surf('MAP_KANTO_ROUTE21_SOUTH', 'gKantoRoute21_South', SEA, 63)),
]

HEAL = [
    {'id': 'HEAL_LOCATION_KANTO_CINNABAR_ISLAND', 'map': 'MAP_KANTO_CINNABAR_ISLAND', 'x': 14, 'y': 12,
     'respawn_map': 'MAP_KANTO_CINNABAR_ISLAND_POKEMON_CENTER_1F', 'respawn_npc': 'LOCALID_KANTO_CINNABAR_ISLAND_POKEMON_CENTER_1F_NURSE'},
]
