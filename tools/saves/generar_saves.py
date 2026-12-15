#!/usr/bin/env python3
"""Genera partidas guardadas (.sav) justo delante de cada gimnasio y Liga de Hoenn y de Kanto.

Para cada punto de la historia:
  1. Reúne el estado: los eventos de historia completados (se aplican las mismas
     setflag/clearflag/setvar que hacen los scripts originales de esos eventos),
     ajustes a mano, medallas, equipo, objetos y posición.
  2. Compila una ROM temporal cuya "Nueva partida" carga ese estado y aparece
     delante de la puerta del gimnasio (src/new_game.c y src/main_menu.c se
     restauran siempre al terminar).
  3. Arranca la ROM en el emulador, guarda desde el menú y copia el .sav.

Las partidas sirven para la ROM normal (misma estructura de guardado).
Uso: python3 tools/saves/generar_saves.py [indices...]   (sin argumentos: todas)
Necesita el arnés del emulador: EMU_RUN=/ruta/al/run (ver README de la carpeta).
"""
import os, re, shutil, subprocess, sys

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
EMU_RUN = os.environ.get('EMU_RUN', '/tmp/claude-0/s/074333293198/scratchpad/emu/run')
SALIDA = os.path.join(R, 'entrega', 'saves')
TMP = os.environ.get('TMPDIR_SAVES', '/tmp/claude-0/s/074333293198/scratchpad/saves')

sys.path.insert(0, os.path.join(R, 'tools', 'megapiedras'))
from placement import MEGA_STONES, Z_CRYSTALS  # noqa: E402
sys.path.insert(0, os.path.join(R, 'tools', 'saves'))
import competitivo  # noqa: E402
MEGA_Z_FLAG0 = 0x264
MEGA_Z = list(MEGA_STONES.items()) + list(Z_CRYSTALS.items())

# --------------------------------------------------------------------------
# Eventos de historia por tramo: (mapa, etiqueta del script).  Se aplican en orden.
# --------------------------------------------------------------------------
TRAMOS = [
    # 1: hasta Ciudad Férrica
    [('LittlerootTown', 'StepOffTruckMale'), ('LittlerootTown', 'GoInsideWithMom'),
     ('LittlerootTown_MaysHouse_1F', 'YoureNewNeighbor'), ('LittlerootTown_MaysHouse_2F', 'MeetMay'),
     ('Route101', 'BirchsBag'), ('Route101', 'HideMayInBedroom'),
     ('LittlerootTown_ProfessorBirchsLab', 'AgreeToSeeRival'),
     ('Route103', 'RivalEnd'), ('LittlerootTown', 'MoveRivalFromOldale'),
     ('LittlerootTown_ProfessorBirchsLab', 'GivePokedex'), ('LittlerootTown_ProfessorBirchsLab', 'ReceivePokedex'),
     ('LittlerootTown', 'SetReceivedRunningShoes'), ('LittlerootTown', 'GiveRunningShoes'),
     ('PetalburgCity_Gym', 'BeginWallyTutorial'), ('PetalburgCity', 'WallyTutorial'),
     ('PetalburgCity_Gym', 'ReturnFromWallyTutorial'),
     ('PetalburgWoods', 'RemoveDevonResearcher')],
    # 2: hasta Pueblo Azuliza
    [('RustboroCity_Gym', 'RoxanneDefeated'), ('RustboroCity_Gym', 'GiveRockTomb'), ('RustboroCity_Gym', 'RegisterRoxanne'),
     ('RustboroCity', 'StolenGoodsScene'), ('RustboroCity', 'EmployeeAskToGetGoods'),
     ('Route116', 'BrineyTrigger'), ('RusturfTunnel', 'AquaGruntBackUp'), ('RusturfTunnel', 'Grunt'),
     ('RustboroCity', 'ReturnGoods'), ('RustboroCity_DevonCorp_3F', 'MeetPresident'),
     ('RustboroCity', 'ScientistAddMatchCall'), ('RustboroCity', 'MatchCallTutorial'),
     ('RustboroCity', 'MayEncounter'), ('RustboroCity', 'BattleMayTreecko'),
     ('Route104_MrBrineysHouse', 'SailingIntro'), ('Route104_MrBrineysHouse', 'SailToDewford'),
     ('Route104', 'SailToDewfordDadCalls'), ('Route104', 'ArriveInDewford')],
    # 3: hasta Ciudad Malvalona
    [('DewfordTown_Gym', 'BrawlyDefeated'), ('DewfordTown_Gym', 'GiveBulkUp'),
     ('GraniteCave_StevensRoom', 'Steven'), ('DewfordTown', 'SailToSlateport'),
     ('SlateportCity', 'EnterSlateport'), ('SlateportCity_OceanicMuseum_1F', 'FamiliarGruntExited'),
     ('SlateportCity_OceanicMuseum_2F', 'CaptStern'),
     ('Route110', 'RivalExit'), ('MauvilleCity', 'DefeatedWally'),
     ('MauvilleCity_BikeShop', 'YesFar'), ('MauvilleCity_House1', 'RockSmashDude')],
    # 4: hasta Pueblo Lavacalda
    [('MauvilleCity_Gym', 'WattsonDefeated'), ('MauvilleCity_Gym', 'GiveShockWave'),
     ('RusturfTunnel', 'ClearTunnelScene'),
     ('MeteorFalls_1F_1R', 'MagmaStealsMeteoriteScene'),
     ('MtChimney', 'Archie'), ('MtChimney', 'Maxie'), ('MtChimney', 'MeteoriteMachine')],
    # 5: hasta Ciudad Petalia
    [('LavaridgeTown_Gym_1F', 'FlanneryDefeated'), ('LavaridgeTown_Gym_1F', 'GiveOverheat'),
     ('LavaridgeTown', 'MayGiveGoGoggles'), ('LavaridgeTown', 'RivalExit')],
    # 6: hasta Ciudad Arborada
    [('PetalburgCity_Gym', 'NormanBattle'), ('PetalburgCity_Gym', 'GiveFacade'),
     ('PetalburgCity_Gym', 'WallysDadArrives'), ('PetalburgCity_WallysHouse', 'GiveHMSurf'),
     ('Route118', 'StevenTrigger'),
     ('Route119_WeatherInstitute_2F', 'ShellyDefeated'), ('Route119', 'MoveInstituteWorkersDownstairs'),
     ('Route119', 'GiveFlyHM'), ('Route119', 'RivalExitScottArrive'),
     ('Route120', 'StevenGiveDeconScope'), ('FortreeCity', 'UseDevonScope')],
    # 7: hasta Ciudad Algaria
    [('FortreeCity_Gym', 'WinonaDefeated'), ('FortreeCity_Gym', 'GiveAerialAce'),
     ('Route121', 'AquaGruntsMoveOut'),
     ('LilycoveCity', 'DefeatedMay'), ('LilycoveCity', 'RivalFlyAway'),
     ('MtPyre_Summit', 'TeamAquaExits'),
     ('SlateportCity', 'CaptStern'), ('SlateportCity_Harbor', 'AquaEscapeScene'),
     ('AquaHideout_B2F', 'SubmarineEscape'),
     ('MossdeepCity', 'VisitedMossdeep')],
    # 8: hasta Arrecípolis
    [('MossdeepCity_Gym', 'TateAndLizaDefeated'), ('MossdeepCity_Gym', 'GiveCalmMind'),
     ('MossdeepCity_SpaceCenter_1F', 'Grunt2'), ('MossdeepCity_SpaceCenter_2F', 'BattleThreeMagmaGrunts'),
     ('MossdeepCity_SpaceCenter_2F', 'DefeatedMaxieTabitha'), ('MossdeepCity_StevensHouse', 'StevenGivesDive'),
     ('SeafloorCavern_Entrance', 'Grunt'), ('SeafloorCavern_Room9', 'ArchieAwakenKyogre'),
     ('Route128', 'KyogreAwakenedScene'), ('SootopolisCity', 'LegendariesSceneFromDive'),
     ('CaveOfOrigin_B1F', 'AtSkyPillar'), ('SkyPillar_Outside', 'WallaceScene'),
     ('SkyPillar_Top', 'AwakenRayquaza'), ('SootopolisCity', 'RayquazaSceneFromDive'),
     ('SootopolisCity', 'MaxieArchieLeave'), ('SootopolisCity', 'GiveWaterfall'),
     ('SootopolisCity', 'WallaceMoveFromGym')],
    # 9: hasta la Liga
    [('SootopolisCity_Gym_1F', 'JuanDefeated'), ('SootopolisCity_Gym_1F', 'GiveWaterPulse'),
     ('VictoryRoad_1F', 'WallyEntranceBattle'), ('EverGrandeCity', 'SetVisitedEverGrande')],
]

# Variables ajustadas a mano tras cada tramo (pisan lo que dejen los eventos)
VARS = [
    {'VAR_LITTLEROOT_INTRO_STATE': 7, 'VAR_LITTLEROOT_TOWN_STATE': 4, 'VAR_LITTLEROOT_HOUSES_STATE_BRENDAN': 2,
     'VAR_LITTLEROOT_RIVAL_STATE': 4, 'VAR_BIRCH_LAB_STATE': 5, 'VAR_ROUTE101_STATE': 3, 'VAR_OLDALE_TOWN_STATE': 1,
     'VAR_OLDALE_RIVAL_STATE': 2, 'VAR_PETALBURG_CITY_STATE': 3, 'VAR_PETALBURG_GYM_STATE': 2,
     'VAR_PETALBURG_WOODS_STATE': 1, 'VAR_STARTER_MON': 2, 'VAR_POLER_STATE': 0},
    {'VAR_RUSTBORO_CITY_STATE': 8, 'VAR_ROUTE104_STATE': 2, 'VAR_RUSTURF_TUNNEL_STATE': 3, 'VAR_ROUTE116_STATE': 2,
     'VAR_BRINEY_HOUSE_STATE': 1, 'VAR_BRINEY_LOCATION': 2, 'VAR_BOARD_BRINEY_BOAT_STATE': 0,
     'VAR_DEVON_CORP_3F_STATE': 1, 'VAR_PETALBURG_GYM_STATE': 3, 'VAR_POLER_STATE': 2},
    {'VAR_BRINEY_LOCATION': 3, 'VAR_ROUTE110_STATE': 1, 'VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE': 1,
     'VAR_PETALBURG_GYM_STATE': 4, 'VAR_POLER_STATE': 4},
    {'VAR_METEOR_FALLS_STATE': 1, 'VAR_SLATEPORT_OUTSIDE_MUSEUM_STATE': 3, 'VAR_PETALBURG_GYM_STATE': 5,
     'VAR_POLER_STATE': 6},
    {'VAR_LAVARIDGE_TOWN_STATE': 2, 'VAR_PETALBURG_GYM_STATE': 6, 'VAR_POLER_STATE': 8},
    {'VAR_PETALBURG_GYM_STATE': 7, 'VAR_PETALBURG_CITY_STATE': 5, 'VAR_ROUTE118_STATE': 1, 'VAR_ROUTE119_STATE': 1,
     'VAR_WEATHER_INSTITUTE_STATE': 2, 'VAR_POLER_STATE': 10},
    {'VAR_ROUTE121_STATE': 1, 'VAR_MT_PYRE_STATE': 1, 'VAR_SLATEPORT_CITY_STATE': 2, 'VAR_SLATEPORT_HARBOR_STATE': 2,
     'VAR_POLER_STATE': 12},
    {'VAR_MOSSDEEP_CITY_STATE': 3, 'VAR_MOSSDEEP_SPACE_CENTER_STATE': 3, 'VAR_MOSSDEEP_SPACE_CENTER_STAIR_GUARD_STATE': 2,
     'VAR_STEVENS_HOUSE_STATE': 2, 'VAR_SEAFLOOR_CAVERN_STATE': 1, 'VAR_ROUTE128_STATE': 2,
     'VAR_SOOTOPOLIS_CITY_STATE': 5, 'VAR_SKY_PILLAR_STATE': 2, 'VAR_MT_PYRE_STATE': 2,
     'VAR_SOOTOPOLIS_WALLACE_STATE': 1, 'VAR_POLER_STATE': 14},
    {'VAR_SOOTOPOLIS_CITY_STATE': 6, 'VAR_POLER_STATE': 18},
]

# Flags extra por tramo (+ activar, - desactivar)
FLAGS = [
    ['+FLAG_VISITED_LITTLEROOT_TOWN', '+FLAG_VISITED_OLDALE_TOWN', '+FLAG_VISITED_PETALBURG_CITY',
     '+FLAG_VISITED_RUSTBORO_CITY', '+FLAG_RECEIVED_POTION_OLDALE', '+FLAG_RIVAL_LEFT_FOR_ROUTE103',
     '+FLAG_MET_RIVAL_MOM', '+FLAG_HIDE_LITTLEROOT_TOWN_MAYS_HOUSE_TRUCK', '+FLAG_HIDE_POLER'],
    ['+FLAG_VISITED_DEWFORD_TOWN', '+FLAG_MR_BRINEY_SAILING_INTRO', '+FLAG_LANDMARK_MR_BRINEY_HOUSE'],
    ['+FLAG_VISITED_SLATEPORT_CITY', '+FLAG_VISITED_MAUVILLE_CITY', '+FLAG_RECEIVED_HM_FLASH',
     '-FLAG_HIDE_ROUTE_109_MR_BRINEY', '-FLAG_HIDE_ROUTE_109_MR_BRINEY_BOAT', '+FLAG_HIDE_MR_BRINEY_BOAT_DEWFORD_TOWN',
     '+FLAG_HIDE_MR_BRINEY_DEWFORD_TOWN'],
    ['+FLAG_VISITED_VERDANTURF_TOWN', '+FLAG_VISITED_FALLARBOR_TOWN', '+FLAG_VISITED_LAVARIDGE_TOWN',
     '+FLAG_MET_PROF_COZMO'],
    [],
    ['+FLAG_VISITED_FORTREE_CITY', '+FLAG_RECEIVED_GOOD_ROD'],
    ['+FLAG_VISITED_LILYCOVE_CITY', '+FLAG_VISITED_MOSSDEEP_CITY', '+FLAG_RECEIVED_RED_OR_BLUE_ORB'],
    ['+FLAG_VISITED_SOOTOPOLIS_CITY', '+FLAG_VISITED_PACIFIDLOG_TOWN', '+FLAG_DEFEATED_RAYQUAZA'],
    ['+FLAG_VISITED_EVER_GRANDE_CITY', '+FLAG_LANDMARK_POKEMON_LEAGUE', '+B_FLAG_TERA_ORB_CHARGED'],
]

# Entrenadores de historia ya vencidos por tramo
ENTRENADORES = [
    ['TRAINER_MAY_ROUTE_103_TREECKO', 'TRAINER_GRUNT_PETALBURG_WOODS'],
    ['TRAINER_ROXANNE_1', 'TRAINER_GRUNT_RUSTURF_TUNNEL', 'TRAINER_MAY_RUSTBORO_TREECKO', 'TRAINER_POLER_RUSTBORO'],
    ['TRAINER_BRAWLY_1', 'TRAINER_GRUNT_MUSEUM_1', 'TRAINER_GRUNT_MUSEUM_2', 'TRAINER_MAY_ROUTE_110_TREECKO',
     'TRAINER_WALLY_MAUVILLE', 'TRAINER_POLER_DEWFORD'],
    ['TRAINER_WATTSON_1', 'TRAINER_GRUNT_MT_CHIMNEY_1', 'TRAINER_GRUNT_MT_CHIMNEY_2', 'TRAINER_TABITHA_MT_CHIMNEY',
     'TRAINER_MAXIE_MT_CHIMNEY', 'TRAINER_POLER_MAUVILLE'],
    ['TRAINER_FLANNERY_1', 'TRAINER_POLER_LAVARIDGE'],
    ['TRAINER_NORMAN_1', 'TRAINER_GRUNT_WEATHER_INST_1', 'TRAINER_GRUNT_WEATHER_INST_2', 'TRAINER_GRUNT_WEATHER_INST_3',
     'TRAINER_GRUNT_WEATHER_INST_4', 'TRAINER_GRUNT_WEATHER_INST_5', 'TRAINER_SHELLY_WEATHER_INSTITUTE',
     'TRAINER_MAY_ROUTE_119_TREECKO', 'TRAINER_POLER_PETALBURG'],
    ['TRAINER_WINONA_1', 'TRAINER_MAY_LILYCOVE_TREECKO', 'TRAINER_GRUNT_MT_PYRE_1', 'TRAINER_GRUNT_MT_PYRE_2',
     'TRAINER_GRUNT_MT_PYRE_3', 'TRAINER_GRUNT_MT_PYRE_4', 'TRAINER_GRUNT_AQUA_HIDEOUT_1', 'TRAINER_GRUNT_AQUA_HIDEOUT_2',
     'TRAINER_GRUNT_AQUA_HIDEOUT_3', 'TRAINER_GRUNT_AQUA_HIDEOUT_4', 'TRAINER_GRUNT_AQUA_HIDEOUT_5',
     'TRAINER_GRUNT_AQUA_HIDEOUT_6', 'TRAINER_GRUNT_AQUA_HIDEOUT_7', 'TRAINER_GRUNT_AQUA_HIDEOUT_8',
     'TRAINER_MATT', 'TRAINER_POLER_FORTREE'],
    ['TRAINER_TATE_AND_LIZA_1', 'TRAINER_GRUNT_SPACE_CENTER_1', 'TRAINER_GRUNT_SPACE_CENTER_2',
     'TRAINER_GRUNT_SPACE_CENTER_3', 'TRAINER_GRUNT_SPACE_CENTER_4', 'TRAINER_GRUNT_SPACE_CENTER_5',
     'TRAINER_GRUNT_SPACE_CENTER_6', 'TRAINER_GRUNT_SPACE_CENTER_7', 'TRAINER_MAXIE_MOSSDEEP', 'TRAINER_TABITHA_MOSSDEEP',
     'TRAINER_GRUNT_SEAFLOOR_CAVERN_1', 'TRAINER_GRUNT_SEAFLOOR_CAVERN_2', 'TRAINER_GRUNT_SEAFLOOR_CAVERN_3',
     'TRAINER_GRUNT_SEAFLOOR_CAVERN_4', 'TRAINER_GRUNT_SEAFLOOR_CAVERN_5', 'TRAINER_SHELLY_SEAFLOOR_CAVERN',
     'TRAINER_ARCHIE', 'TRAINER_POLER_MOSSDEEP'],
    ['TRAINER_JUAN_1', 'TRAINER_WALLY_VR_1', 'TRAINER_POLER_SOOTOPOLIS', 'TRAINER_POLER_VICTORY_ROAD'],
]

# Mapas recorridos en cada tramo (para las megapiedras y cristales Z del camino)
MAPAS = [
    ['Route101', 'Route102', 'Route103', 'Route104', 'PetalburgWoods'],
    ['Route116'],
    ['GraniteCave_1F', 'GraniteCave_B1F', 'GraniteCave_B2F', 'Route110'],
    ['Route111', 'Route112', 'Route113', 'Route114', 'MeteorFalls_1F_1R', 'JaggedPass', 'RusturfTunnel', 'Route117'],
    ['FieryPath'],
    ['Route118', 'Route119', 'Route120', 'Route115'],
    ['Route121', 'Route123', 'LilycoveCity', 'MtPyre_Exterior', 'MtPyre_1F', 'MtPyre_3F', 'MtPyre_4F',
     'MtPyre_Summit', 'MossdeepCity'],
    [],
    ['VictoryRoad_1F', 'VictoryRoad_B1F', 'VictoryRoad_B2F', 'MeteorFalls_1F_2R'],
]

# Objetos que se reciben en cada tramo (objeto, cantidad); los negativos se quitan
OBJETOS = [
    [('ITEM_POTION', 6), ('ITEM_POKE_BALL', 10), ('ITEM_ANTIDOTE', 2), ('ITEM_PARALYZE_HEAL', 2),
     ('ITEM_HM_CUT', 1), ('ITEM_MIRACLE_SEED', 1)],
    [('ITEM_TM_ROCK_TOMB', 1), ('ITEM_LETTER', 1), ('ITEM_DEVON_PARTS', 1), ('ITEM_SUPER_POTION', 4),
     ('ITEM_GREAT_BALL', 5), ('ITEM_HM_STRENGTH', 0)],
    [('ITEM_LETTER', -1), ('ITEM_DEVON_PARTS', -1), ('ITEM_TM_BULK_UP', 1), ('ITEM_HM_FLASH', 1),
     ('ITEM_HM_ROCK_SMASH', 1), ('ITEM_MACH_BIKE', 1), ('ITEM_EXP_SHARE', 0), ('ITEM_OLD_ROD', 1),
     ('ITEM_REPEL', 3), ('ITEM_ESCAPE_ROPE', 1)],
    [('ITEM_TM_SHOCK_WAVE', 1), ('ITEM_HM_STRENGTH', 1), ('ITEM_METEORITE', 1), ('ITEM_SUPER_POTION', 4),
     ('ITEM_REVIVE', 2), ('ITEM_GREAT_BALL', 5)],
    [('ITEM_TM_OVERHEAT', 1), ('ITEM_GO_GOGGLES', 1), ('ITEM_Z_POWER_RING', 1), ('ITEM_FIRIUM_Z', 1)],
    [('ITEM_TM_FACADE', 1), ('ITEM_HM_SURF', 1), ('ITEM_HM_FLY', 1), ('ITEM_DEVON_SCOPE', 1),
     ('ITEM_MEGA_RING', 1), ('ITEM_SWAMPERTITE', 1), ('ITEM_GOOD_ROD', 1), ('ITEM_HYPER_POTION', 4),
     ('ITEM_ULTRA_BALL', 5), ('ITEM_REVIVE', 2)],
    [('ITEM_TM_AERIAL_ACE', 1), ('ITEM_MASTER_BALL', 1), ('ITEM_MAGMA_EMBLEM', 1), ('ITEM_FULL_HEAL', 3),
     ('ITEM_SUPER_REPEL', 3)],
    [('ITEM_TM_CALM_MIND', 1), ('ITEM_HM_DIVE', 1), ('ITEM_HM_WATERFALL', 1), ('ITEM_HYPER_POTION', 4),
     ('ITEM_ULTRA_BALL', 10), ('ITEM_MAX_REVIVE', 1)],
    [('ITEM_TM_WATER_PULSE', 1), ('ITEM_TERA_ORB', 1), ('ITEM_FULL_RESTORE', 5), ('ITEM_MAX_REVIVE', 3),
     ('ITEM_MAX_POTION', 3), ('ITEM_MAX_REPEL', 3)],
]

# Equipo de cada partida (especie, nivel, [movimientos de MO que sustituyen los últimos huecos])
# Los que pasan de 6 van a la caja del PC.
EQUIPOS = [
    [('MARSHTOMP', 16, []), ('SHROOMISH', 14, []), ('TAILLOW', 13, []), ('RALTS', 13, []), ('LOTAD', 12, []),
     ('ZIGZAGOON', 12, [])],
    [('MARSHTOMP', 20, []), ('KIRLIA', 20, []), ('TAILLOW', 19, []), ('SHROOMISH', 18, []), ('LOMBRE', 19, []),
     ('ZIGZAGOON', 17, ['CUT'])],
    [('MARSHTOMP', 25, []), ('KIRLIA', 24, ['FLASH']), ('SWELLOW', 24, []), ('BRELOOM', 23, []), ('LOMBRE', 22, []),
     ('LINOONE', 22, ['CUT', 'ROCK_SMASH'])],
    [('MARSHTOMP', 30, []), ('KIRLIA', 29, ['FLASH']), ('SWELLOW', 28, []), ('BRELOOM', 28, []), ('LOMBRE', 27, []),
     ('LINOONE', 27, ['CUT', 'ROCK_SMASH', 'STRENGTH'])],
    [('MARSHTOMP', 33, []), ('GARDEVOIR', 32, ['FLASH']), ('SWELLOW', 31, []), ('BRELOOM', 31, []),
     ('LUDICOLO', 30, []), ('LINOONE', 30, ['CUT', 'ROCK_SMASH', 'STRENGTH'])],
    [('MARSHTOMP', 35, ['SURF']), ('GARDEVOIR', 35, []), ('SWELLOW', 34, ['FLY']), ('BRELOOM', 34, []),
     ('LUDICOLO', 33, []), ('LINOONE', 33, ['CUT', 'ROCK_SMASH', 'STRENGTH'])],
    [('SWAMPERT', 43, ['SURF', 'STRENGTH']), ('GARDEVOIR', 42, []), ('SWELLOW', 41, ['FLY']),
     ('BRELOOM', 41, ['CUT', 'ROCK_SMASH']), ('LUDICOLO', 40, []), ('ABSOL', 40, []),
     ('LINOONE', 34, ['CUT', 'ROCK_SMASH', 'STRENGTH', 'FLASH'])],
    [('SWAMPERT', 48, ['SURF', 'DIVE', 'STRENGTH']), ('GARDEVOIR', 47, []), ('SWELLOW', 46, ['FLY']),
     ('BRELOOM', 46, ['CUT', 'ROCK_SMASH']), ('LUDICOLO', 45, ['WATERFALL']), ('ABSOL', 46, []),
     ('LINOONE', 34, ['CUT', 'ROCK_SMASH', 'STRENGTH', 'FLASH'])],
    [('SWAMPERT', 56, ['SURF', 'WATERFALL']), ('GARDEVOIR', 54, []), ('SALAMENCE', 54, ['FLY']),
     ('BRELOOM', 53, ['CUT', 'ROCK_SMASH', 'STRENGTH']), ('MANECTRIC', 53, []), ('ABSOL', 53, []),
     ('SWELLOW', 48, ['FLY']), ('LUDICOLO', 47, ['DIVE']), ('LINOONE', 34, ['CUT', 'ROCK_SMASH', 'STRENGTH', 'FLASH'])],
]

# Destino: (carpeta, mapa, x, y, punto de curación, dinero)
DESTINOS = [
    ('01_Gimnasio_Ciudad_Ferrica_Petra', 'MAP_RUSTBORO_CITY', 27, 20, 'HEAL_LOCATION_RUSTBORO_CITY', 3000),
    ('02_Gimnasio_Pueblo_Azuliza_Marcial', 'MAP_DEWFORD_TOWN', 8, 18, 'HEAL_LOCATION_DEWFORD_TOWN', 6000),
    ('03_Gimnasio_Ciudad_Malvalona_Erico', 'MAP_MAUVILLE_CITY', 8, 6, 'HEAL_LOCATION_MAUVILLE_CITY', 10000),
    ('04_Gimnasio_Pueblo_Lavacalda_Candela', 'MAP_LAVARIDGE_TOWN', 5, 16, 'HEAL_LOCATION_LAVARIDGE_TOWN', 15000),
    ('05_Gimnasio_Ciudad_Petalia_Norman', 'MAP_PETALBURG_CITY', 15, 9, 'HEAL_LOCATION_PETALBURG_CITY', 20000),
    ('06_Gimnasio_Ciudad_Arborada_Alana', 'MAP_FORTREE_CITY', 22, 12, 'HEAL_LOCATION_FORTREE_CITY', 26000),
    ('07_Gimnasio_Ciudad_Algaria_Vito_y_Leti', 'MAP_MOSSDEEP_CITY', 38, 10, 'HEAL_LOCATION_MOSSDEEP_CITY', 35000),
    ('08_Gimnasio_Arrecipolis_Galan', 'MAP_SOOTOPOLIS_CITY', 31, 33, 'HEAL_LOCATION_SOOTOPOLIS_CITY', 45000),
    ('09_Liga_Pokemon', 'MAP_EVER_GRANDE_CITY', 18, 6, 'HEAL_LOCATION_EVER_GRANDE_CITY', 60000),
]
MEDALLAS = ['FLAG_BADGE0%d_GET' % i for i in range(1, 9)]

# --------------------------------------------------------------------------
# Kanto (postgame): partidas 10-18, tras ganar la Liga de HOENN.
# (carpeta, mapa, x, y, punto de curación, dinero, nivel del Pokémon principal)
# Líderes por orden de medalla: (entrenador, megapiedra que regalan)
# --------------------------------------------------------------------------
KANTO_DESTINOS = [
    ('10_Kanto_Gimnasio_Ciudad_Plateada_Brock', 'MAP_KANTO_PEWTER_CITY', 15, 17, 'HEAL_LOCATION_KANTO_PEWTER_CITY', 80000, 62),
    ('11_Kanto_Gimnasio_Ciudad_Celeste_Misty', 'MAP_KANTO_CERULEAN_CITY', 31, 22, 'HEAL_LOCATION_KANTO_CERULEAN_CITY', 90000, 65),
    ('12_Kanto_Gimnasio_Ciudad_Carmin_Teniente_Surge', 'MAP_KANTO_VERMILION_CITY', 14, 26, 'HEAL_LOCATION_KANTO_VERMILION_CITY', 100000, 67),
    ('13_Kanto_Gimnasio_Ciudad_Azulona_Erika', 'MAP_KANTO_CELADON_CITY', 11, 31, 'HEAL_LOCATION_KANTO_CELADON_CITY', 110000, 70),
    ('14_Kanto_Gimnasio_Ciudad_Fucsia_Koga', 'MAP_KANTO_FUCHSIA_CITY', 9, 33, 'HEAL_LOCATION_KANTO_FUCHSIA_CITY', 120000, 73),
    ('15_Kanto_Gimnasio_Ciudad_Azafran_Sabrina', 'MAP_KANTO_SAFFRON_CITY', 46, 13, 'HEAL_LOCATION_KANTO_SAFFRON_CITY', 130000, 75),
    ('16_Kanto_Gimnasio_Isla_Canela_Blaine', 'MAP_KANTO_CINNABAR_ISLAND', 20, 5, 'HEAL_LOCATION_KANTO_CINNABAR_ISLAND', 140000, 77),
    ('17_Kanto_Gimnasio_Ciudad_Verde_Giovanni', 'MAP_KANTO_VIRIDIAN_CITY', 36, 11, 'HEAL_LOCATION_KANTO_VIRIDIAN_CITY', 150000, 79),
    ('18_Kanto_Liga_Meseta_Anil', 'MAP_KANTO_INDIGO_PLATEAU_EXTERIOR', 11, 7, 'HEAL_LOCATION_KANTO_INDIGO_PLATEAU', 170000, 83),
    # 19: las ocho medallas de Kanto, junto al marinero del SURCAMAR (ISLAS SETE y TORRE DESAFÍO)
    ('19_Islas_Sete_Puerto_Carmin', 'MAP_KANTO_VERMILION_CITY', 24, 31, 'HEAL_LOCATION_KANTO_VERMILION_CITY', 200000, 85),
]
KANTO_LIDERES = [('BROCK', 'AERODACTYLITE'), ('MISTY', 'SLOWBRONITE'), ('LT_SURGE', 'EELEKTROSSITE'),
                 ('ERIKA', 'VICTREEBELITE'), ('KOGA', 'GLIMMORANITE'), ('SABRINA', 'MEOWSTICITE'),
                 ('BLAINE', 'DELPHOXITE'), ('GIOVANNI', 'KANGASKHANITE')]
DESTINOS += [d[:6] for d in KANTO_DESTINOS]


def salon_de_la_fama():
    """Lo que hace el SALÓN DE LA FAMA de HOENN (setflag/clearflag/setvar directos y las funciones C)."""
    c, dentro = [], False
    for l in open(f'{R}/data/scripts/hall_of_fame.inc').read().split('\n'):
        m = re.match(r'^(\w+):{1,2}', l)
        if m:
            dentro = m.group(1) in ('EverGrandeCity_HallOfFame_EventScript_SetGameClearFlags',
                                    'EverGrandeCity_HallOfFame_EventScript_ResetDefeatedEventLegendaries',
                                    'EverGrandeCity_HallOfFame_EventScript_ResetEliteFour')
            continue
        o = dentro and re.match(r'\s*(setvar|setflag|clearflag)\s+(\w+)(?:,\s*(\w+))?', l)
        if o:
            c.append({'setflag': f'FlagSet({o.group(2)});', 'clearflag': f'FlagClear({o.group(2)});'}.get(
                o.group(1), f'VarSet({o.group(2)}, {o.group(3)});'))
    c += ['FlagSet(FLAG_SYS_GAME_CLEAR);', 'Legendarios_TrasLaLiga();', 'FlagSet(FLAG_VISITED_KANTO);']
    return c


def codigo_kanto(n):
    """Partida 10-19: Hoenn completo (estado de la 9 + Salón de la Fama) y las medallas de Kanto anteriores."""
    k = min(n - 10, len(KANTO_LIDERES))  # medallas de Kanto ya ganadas (la 19 tiene las ocho)
    nivel = KANTO_DESTINOS[n - 10][6]
    base = codigo(9, equipo=False)
    c = base + salon_de_la_fama()
    for i in range(k):
        lider, piedra = KANTO_LIDERES[i]
        c.append(f'FlagSet(FLAG_KANTO_BADGE0{i + 1}_GET); FlagSet(FLAG_KANTO_RECEIVED_{piedra}); '
                 f'AddBagItem(ITEM_{piedra}, 1); FlagSet(TRAINER_FLAG(TRAINER_KANTO_{lider}));')
    c.append(f'AddBagItem(ITEM_FULL_RESTORE, {5 + 2 * k}); AddBagItem(ITEM_MAX_REVIVE, {3 + k}); AddBagItem(ITEM_ULTRA_BALL, 20);')
    # mismo equipo que en la Liga de HOENN, subido de nivel
    sube = nivel - EQUIPOS[8][0][1]
    c += dar_equipo([(sp, lv + sube, mos) for sp, lv, mos in EQUIPOS[8]])
    return c


def operaciones(mapa, etiqueta):
    """setflag/clearflag/setvar del script <mapa>_EventScript_<etiqueta> (hasta la siguiente etiqueta)."""
    texto = open(f'{R}/data/maps/{mapa}/scripts.inc').read().split('\n')
    dentro, ops = False, []
    for l in texto:
        m = re.match(r'^(\w+):{1,2}', l)
        if m:
            dentro = m.group(1) == f'{mapa}_EventScript_{etiqueta}'
            continue
        if not dentro:
            continue
        o = re.match(r'\s*(setvar|setflag|clearflag)\s+(\w+)(?:,\s*(\w+))?', l)
        if not o or re.search(r'TEMP|0x80|VAR_RESULT|FLAG_HIDE_MAP_NAME_POPUP|FLAG_DONT_TRANSITION_MUSIC|SAFE_FOLLOWER',
                              o.group(2)):
            continue
        if o.group(1) == 'setflag':
            ops.append(f'FlagSet({o.group(2)});')
        elif o.group(1) == 'clearflag':
            ops.append(f'FlagClear({o.group(2)});')
        else:
            ops.append(f'VarSet({o.group(2)}, {o.group(3)});')
    if not ops:
        raise SystemExit(f'sin operaciones: {mapa} {etiqueta}')
    return ops


def codigo(n, equipo=True):
    """Código C que deja la partida en el estado previo al gimnasio n (1..9; 10-18 son de Kanto)."""
    if n >= 10:
        return codigo_kanto(n)
    c = []
    for t in range(n):
        for mapa, et in TRAMOS[t]:
            c.append(f'/* {mapa} {et} */ ' + ' '.join(operaciones(mapa, et)))
        for v, x in VARS[t].items():
            c.append(f'VarSet({v}, {x});')
        for f in FLAGS[t]:
            c.append(('FlagSet' if f[0] == '+' else 'FlagClear') + f'({f[1:]});')
        for e in ENTRENADORES[t]:
            c.append(f'FlagSet(TRAINER_FLAGS_START + {e});')
    for i in range(n - 1):
        c.append(f'FlagSet({MEDALLAS[i]});')
    c.append(f'VarSet(VAR_POLER_PLAYER_WINS, {min(n - 1, 8) + (1 if n == 9 else 0)});')
    c.append('VarSet(VAR_POLER_RIVAL_WINS, 0);')
    # objetos
    total = {}
    for t in range(n):
        for it, q in OBJETOS[t]:
            total[it] = total.get(it, 0) + q
    for it, q in total.items():
        if q > 0:
            c.append(f'AddBagItem({it}, {q});')
    mapas = {m for t in range(n) for m in MAPAS[t]}
    for i, (it, mapa) in enumerate(MEGA_Z):
        if mapa in mapas:
            c.append(f'FlagSet({MEGA_Z_FLAG0 + i:#x}); AddBagItem(ITEM_{it}, 1);')
    if equipo:
        c += dar_equipo(EQUIPOS[n - 1])
    return c


def dar_equipo(eq):
    c = []
    for i, (sp, lv, mos) in enumerate(eq):
        c.append(f'ScriptGiveMon(SPECIES_{sp}, {lv}, ITEM_NONE);')
        if mos and i < 6:
            for k, mv in enumerate(mos):
                hueco = 4 - len(mos) + k
                c.append(f'{{ u16 m = MOVE_{mv}; u8 pp = GetMovePP(m); SetMonData(&gPlayerParty[{i}], MON_DATA_MOVE1 + {hueco}, &m); '
                         f'SetMonData(&gPlayerParty[{i}], MON_DATA_PP1 + {hueco}, &pp); }}')
        elif mos:
            c.append(f'/* {sp} va al PC con {",".join(mos)} */')
    return c


def preludio_completo():
    """Tablas y función C que dejan la partida "completa": todos los objetos útiles,
    el equipo roto en el equipo y las 14 cajas llenas de sets competitivos. El equipo
    de la historia (con las MO) se guarda al final de la caja 14 ("CAMPO")."""
    def fila(s):
        sp, it, nat, hab, movs, ev = s
        evs = competitivo.EVS[ev]
        m = ', '.join(f'MOVE_{x}' for x in (movs + ['NONE'] * 4)[:4])
        return (f'    {{SPECIES_{sp}, ITEM_{it}, NATURE_{nat}, {hab}, {{{m}}}, '
                f'{{{", ".join(map(str, evs))}}}}},')
    equipo = [s + (competitivo.EVS_EQUIPO[i],) for i, s in enumerate(competitivo.EQUIPO_ROTO)]
    cajas = competitivo.cajas()
    objs = competitivo.objetos()
    return f'''
#include "pokedex.h"
#include "string_util.h"
struct SetGuardado {{ u16 sp, it; u8 nat, hab; u16 mv[4]; u8 ev[6]; }};
static const struct SetGuardado sEquipoRoto[] = {{
{chr(10).join(fila(s) for s in equipo)}
}};
static const struct SetGuardado sCajas[] = {{
{chr(10).join(fila(s) for s in cajas)}
}};
static const u16 sObjetos[][3] = {{
{chr(10).join(f'    {{{o}, {q}, {int(pc)}}},' for o, q, pc in objs)}
}};
static const u8 sNombreCaja[] = _("EQUIPO ");
static const u8 sNombreCaja2[] = _("EQUIPO");
static const u8 sNombreCampo[] = _("CAMPO");

static void CrearSet(struct Pokemon *mon, const struct SetGuardado *s)
{{
    struct PokemonTemplate t = {{0}};
    u32 i;
    t.species = s->sp; t.level = 100; t.heldItem = s->it; t.nature = s->nat;
    t.abilityNum = s->hab; t.doNotUseDefaultAbility = TRUE;
    t.gender = MON_GENDER_RANDOM; t.origin = GIFTMON_ORIGIN;
    for (i = 0; i < NUM_STATS; i++) {{ t.ivs[i] = MAX_PER_STAT_IVS; t.evs[i] = s->ev[i]; }}
    for (i = 0; i < MAX_MON_MOVES; i++) t.moves[i] = s->mv[i];
    CreateMonFromTemplate(mon, &t);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(s->sp), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(s->sp), FLAG_SET_CAUGHT);
}}

static u32 HuecosUsadosObjetos(void)
{{
    u32 i, n = 0;
    for (i = 0; i < gBagPockets[POCKET_ITEMS].capacity; i++)
        if (GetBagItemId(POCKET_ITEMS, i) != ITEM_NONE)
            n++;
    return n;
}}

static void Saves_LlenarTodo(void)
{{
    static struct BoxPokemon guardados[12];
    struct Pokemon mon;
    u32 n = 0, i, b, s, k = 0;

    for (i = 0; i < ARRAY_COUNT(sObjetos); i++)
    {{
        u16 it = sObjetos[i][0], q = sObjetos[i][1], ya;
        if (sObjetos[i][2]) {{ AddPCItem(it, q); continue; }}
        ya = CountTotalItemQuantityInBag(it);
        if (ya >= q) continue;
        if (GetItemPocket(it) == POCKET_ITEMS && !ya && HuecosUsadosObjetos() >= BAG_ITEMS_EXT_COUNT - {competitivo.HUECOS_LIBRES})
            AddPCItem(it, q);
        else if (!AddBagItem(it, q - ya))
            AddPCItem(it, q - ya);
    }}
    for (i = 0; i < gPlayerPartyCount && n < ARRAY_COUNT(guardados); i++)
        guardados[n++] = gPlayerParty[i].box;
    for (i = 0; i < IN_BOX_COUNT && n < ARRAY_COUNT(guardados); i++)
        if (GetBoxMonData(&gPokemonStoragePtr->boxes[0][i], MON_DATA_SPECIES))
            guardados[n++] = gPokemonStoragePtr->boxes[0][i];
    ZeroPlayerPartyMons();
    for (b = 0; b < TOTAL_BOXES_COUNT; b++)
    {{
        u8 *nombre = gPokemonStoragePtr->boxNames[b];
        if (b == TOTAL_BOXES_COUNT - 1 && n)
            StringCopy(nombre, sNombreCampo);
        else
            ConvertIntToDecimalStringN(StringCopy(nombre, b < 9 ? sNombreCaja : sNombreCaja2), b + 1, STR_CONV_MODE_LEFT_ALIGN, 2);
        for (s = 0; s < IN_BOX_COUNT; s++)
        {{
            if (b == TOTAL_BOXES_COUNT - 1 && s >= IN_BOX_COUNT - n)
                gPokemonStoragePtr->boxes[b][s] = guardados[s - (IN_BOX_COUNT - n)];
            else if (k < ARRAY_COUNT(sCajas))
            {{
                CrearSet(&mon, &sCajas[k++]);
                gPokemonStoragePtr->boxes[b][s] = mon.box;
            }}
        }}
    }}
    for (i = 0; i < ARRAY_COUNT(sEquipoRoto); i++)
        CrearSet(&gPlayerParty[i], &sEquipoRoto[i]);
    gPlayerPartyCount = ARRAY_COUNT(sEquipoRoto);
}}
'''


def construir(n, salida_gba):
    carpeta, mapa, x, y, cura, dinero = DESTINOS[n - 1]
    mm_p, ng_p = f'{R}/src/main_menu.c', f'{R}/src/new_game.c'
    mm, ng = open(mm_p).read(), open(ng_p).read()
    try:
        open(mm_p, 'w').write(mm.replace('            gTasks[taskId].func = Task_NewGameBirchSpeech_Init;',
                                         '            SetMainCallback2(CB2_NewGame); DestroyTask(taskId); return;', 1))
        cuerpo = '\n        '.join(codigo(n))
        extra = f'''
    {{
        FlagSet(FLAG_SYS_POKEMON_GET); FlagSet(FLAG_SYS_POKEDEX_GET); FlagSet(FLAG_SYS_B_DASH);
        {'FlagSet(FLAG_SYS_POKENAV_GET); FlagSet(FLAG_RECEIVED_POKENAV);' if n >= 2 else ''}
        {cuerpo}
        Saves_LlenarTodo();
        SetMoney(&gSaveBlock1Ptr->money, {dinero});
        SetLastHealLocationWarp({cura});
        gSaveBlock2Ptr->playerGender = MALE;
    }}
'''
        ng2 = ng.replace('SetWarpDestination(MAP_GROUP(MAP_INSIDE_OF_TRUCK), MAP_NUM(MAP_INSIDE_OF_TRUCK), WARP_ID_NONE, -1, -1);',
                         f'SetWarpDestination(MAP_GROUP({mapa}), MAP_NUM({mapa}), WARP_ID_NONE, {x}, {y});', 1)
        # el estado se aplica tras ResetAllMapFlags (que pone las banderas iniciales de los PNJ)
        ng2 = ng2.replace('        RunScriptImmediately(EventScript_ResetAllMapFlags);\n',
                          '        RunScriptImmediately(EventScript_ResetAllMapFlags);\n' + extra, 1)
        ng2 = ng2.replace('optionsTextSpeed = OPTIONS_TEXT_SPEED_MID;',
                          'optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST; gSaveBlock2Ptr->playerName[0] = 0xBC; '
                          'gSaveBlock2Ptr->playerName[1] = 0xCC; gSaveBlock2Ptr->playerName[2] = 0xCF; '
                          'gSaveBlock2Ptr->playerName[3] = 0xC8; gSaveBlock2Ptr->playerName[4] = 0xC9; '
                          'gSaveBlock2Ptr->playerName[5] = EOS;', 1)
        ng2 = ng2.replace('#include "global.h"\n', '#include "global.h"\n#include "script_pokemon_util.h"\n'
                          '#include "constants/heal_locations.h"\n#include "constants/opponents.h"\n#include "move.h"\n#include "legendarios.h"\n', 1)
        ng2 = ng2.replace('void NewGameInitData(void)', preludio_completo() + '\nvoid NewGameInitData(void)', 1)
        assert mapa in ng2 and 'ScriptGiveMon' in ng2 and '0xBC' in ng2
        open(ng_p, 'w').write(ng2)
        log = f'{TMP}/build_{n}.log'
        r = subprocess.run(f'make -j8 > {log} 2>&1', shell=True, cwd=R)
        if r.returncode:
            print(open(log).read()[-3000:])
            raise SystemExit(f'fallo al compilar la partida {n}')
        shutil.copy(f'{R}/pokeemerald.gba', salida_gba)
    finally:
        open(mm_p, 'w').write(mm)
        open(ng_p, 'w').write(ng)


def guardar(n, rom, sav):
    """Arranca, empieza la partida preparada y guarda desde el menú START."""
    if os.path.exists(sav):
        os.remove(sav)
    abajo = 5 if n >= 2 else 4      # Pokédex, Pokémon, Mochila, [Pokénav], nombre, Guardar
    guion = ['400 -', '300 START*', '120 -', '60 A*', '1600 -', f'shot c{n}_antes.png',
             '8 START', '40 -'] + ['6 DOWN', '14 -'] * abajo + \
            [f'shot c{n}_menu.png', '8 A', '120 -', '8 A', '400 -', f'shot c{n}_guardado.png', '60 -']
    g = f'{TMP}/guion_{n}.txt'
    open(g, 'w').write('\n'.join(guion) + '\n')
    subprocess.run([EMU_RUN, rom, g], env=dict(os.environ, SAVE=sav), check=True, stdout=subprocess.DEVNULL, cwd=TMP)
    # mGBA añade 16 bytes de reloj al final: se deja el tamaño estándar de 128 KiB
    with open(sav, 'r+b') as f:
        f.truncate(131072)




def main():
    os.makedirs(TMP, exist_ok=True)
    cuales = [int(a) for a in sys.argv[1:]] or list(range(1, len(DESTINOS) + 1))
    for n in cuales:
        carpeta = DESTINOS[n - 1][0]
        rom = f'{TMP}/partida_{n}.gba'
        construir(n, rom)
        sav = f'{TMP}/partida_{n}.sav'
        guardar(n, rom, sav)
        d = os.path.join(SALIDA, carpeta)
        os.makedirs(d, exist_ok=True)
        shutil.copy(sav, os.path.join(d, 'pokeemerald.sav'))
        print('hecha', carpeta, os.path.getsize(sav))
    # deja la ROM normal compilada
    subprocess.run('touch src/new_game.c src/main_menu.c && make -j8 > /dev/null 2>&1', shell=True, cwd=R)


if __name__ == '__main__':
    main()
