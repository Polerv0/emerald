#!/usr/bin/env python3
"""Fase F: legendarios de otras generaciones en el postgame.

Genera data/scripts/legendarios.inc, src/data/legendarios.h y coloca los objetos
en los mapas de Hoenn (los de Kanto van en tools/kanto/kanto_zona*.py como
extra_objects, porque esos mapas los regenera tools/kanto/convert.py).

Reglas:
  - Aparecen al entrar por primera vez en el SALÓN DE LA FAMA (y no antes).
  - Si lo capturas, desaparece para siempre.
  - Si lo debilitas, vuelve la próxima vez que entres en el SALÓN DE LA FAMA.
  - Si huyes, se queda donde estaba.

Uso: python3 tools/legendarios/generar.py
"""
import json, os, struct

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
R = os.path.normpath(R)
NIVEL = 70

# (especie, mapa, x, y, kanto?)  El orden fija el bit en VAR_LEGENDARIOS_CAPTURADOS: no reordenar.
LEGENDARIOS = [
    ('LUGIA',     'SeafloorCavern_Room9',      22, 42, False),  # en tierra: la poza de Kyogre no se alcanza
    ('HO_OH',     'MtChimney',                 30,  9, False),
    ('GIRATINA',  'MtPyre_6F',                 11,  2, False),
    ('YVELTAL',   'MtPyre_Summit',             35,  5, False),
    ('RESHIRAM',  'FieryPath',                 21, 21, False),
    ('ZEKROM',    'NewMauville_Inside',        33,  6, False),
    ('KYUREM',    'ShoalCave_LowTideIceRoom',  10, 25, False),
    ('NECROZMA',  'MeteorFalls_B1F_2R',         4,  3, False),
    ('ZACIAN',    'PetalburgWoods',            38,  5, False),
    ('KORAIDON',  'Route111',                  28, 44, False),
    ('MOLTRES',   'KantoVictoryRoad_3F',       31, 10, True),
    ('ZAPDOS',    'KantoPowerPlant',             5, 11, True),
    ('ARTICUNO',  'KantoSeafoamIslands_B4F',     9,  2, True),
    ('MEWTWO',    'KantoCeruleanCave_B1F',       7, 12, True),
    ('HEATRAN',   'KantoMtEmber_Summit',         9,  6, True),
    ('PALKIA',    'KantoSixIsland_DottedHole_SapphireRoom', 7, 8, True),
]
PRIMER_FLAG = 0x3F

# Pistas de la INVESTIGADOR del Centro POKéMON de CIUDAD COLOSALIA (mismo orden que LEGENDARIOS)
PISTAS = {
    'LUGIA': 'En la CUEVA ABISMAL, en la sala donde dormía KYOGRE, ahora descansa el guardián de los mares: LUGIA. Necesitarás BUCEO para llegar.',
    'HO_OH': 'Unos excursionistas vieron un pájaro de siete colores posado en la cima del MONTE CENIZO. Dicen que es HO-OH.',
    'GIRATINA': 'En el último piso del interior del MONTE PÍRICO hay una sombra que no pertenece a este mundo. Es GIRATINA.',
    'YVELTAL': 'Sobre la cumbre del MONTE PÍRICO, al este de las tumbas, vuela en círculos un POKéMON oscuro: YVELTAL.',
    'RESHIRAM': 'En el PASO ARDIENTE, cerca del MONTE CENIZO, alguien ha visto unas llamas blancas. Sería RESHIRAM.',
    'ZEKROM': 'Los generadores de NUEVA MALVALONA han vuelto a encenderse solos. Dicen que dentro está ZEKROM.',
    'KYUREM': 'En la sala de hielo de la CUEVA CARDUMEN, con la marea baja, hace un frío extraño. Allí espera KYUREM.',
    'NECROZMA': 'En lo más profundo de la CASCADA METEORO brilla una luz que vino del espacio. Allí está NECROZMA.',
    'ZACIAN': 'En el BOSQUE PETALIA, en la zona del noreste, alguien vio un lobo con una espada. Era ZACIAN.',
    'KORAIDON': 'En el desierto de la RUTA 111 corre un POKéMON enorme entre la arena. Te harán falta las GAFAS AISLANTES. Es KORAIDON.',
    'MOLTRES': 'En KANTO, en el último piso de la CALLE VICTORIA, arde un ave de fuego: MOLTRES.',
    'ZAPDOS': 'En KANTO, dentro de la CENTRAL DE ENERGÍA abandonada de la RUTA 10, se ven rayos aunque no haya tormenta. Es ZAPDOS.',
    'ARTICUNO': 'En KANTO, en el fondo de las ISLAS ESPUMA, al sur de CIUDAD FUCSIA, el agua se congela sola. Allí vive ARTICUNO.',
    'HEATRAN': 'En las ISLAS SETE, en la cima del MONTE ASCUAS de ISLA PRIMA, la lava se mueve sola. Allí vive HEATRAN. Coge el SURCAMAR en el puerto de CIUDAD CARMÍN.',
    'PALKIA': 'En las ISLAS SETE, en lo más hondo de la CUEVA PUNTEADA del VALLE de las RUINAS de ISLA EXTA, el espacio se retuerce. Allí espera PALKIA.',
    'MEWTWO': 'Al norte de CIUDAD CELESTE hay una cueva a la que solo entran los CAMPEONES. Dentro espera MEWTWO, el POKéMON creado en la MANSIÓN de CANELA.',
}
INVESTIGADOR = ('EverGrandeCity_PokemonCenter_1F', 2, 3)

TEXTOS = {
    'Leg_Text_AntesDeLaLiga': ['Estudio a los POKéMON legendarios de otras regiones.',
                               'Dicen que algunos llegarán a HOENN y a KANTO cuando haya un nuevo CAMPEÓN. Vuelve a verme cuando lo seas.'],
    'Leg_Text_Saludo': ['¡Hola, CAMPEÓN! Desde que entraste en el SALÓN DE LA FAMA han aparecido POKéMON legendarios de otras regiones.',
                        'Aún te quedan {STR_VAR_1} por capturar. Te cuento lo que sé del siguiente.'],
    'Leg_Text_Vuelve': ['Ese lo debilitaste, así que ahora mismo no está. Volverá cuando ganes la LIGA otra vez.'],
    'Leg_Text_Todos': ['¡Increíble! Has capturado a todos los legendarios. Ya no me queda nada que enseñarte.',
                       'Gracias por ayudarme con mi investigación, CAMPEÓN.'],
}


def flag(esp):
    return f'FLAG_HIDE_LEG_{esp}'


def camel(esp):
    return ''.join(p.capitalize() for p in esp.split('_'))


def script(esp):
    return f'Leg_EventScript_{camel(esp)}'


def elevacion(mapa, x, y):
    m = json.load(open(f'{R}/data/maps/{mapa}/map.json'))
    lays = {l['id']: l for l in json.load(open(f'{R}/data/layouts/layouts.json'))['layouts'] if 'id' in l}
    L = lays[m['layout']]
    d = open(f'{R}/{L["blockdata_filepath"]}', 'rb').read()
    v = struct.unpack_from('<H', d, 2 * (y * L['width'] + x))[0]
    if (v >> 10) & 3:
        raise SystemExit(f'{mapa} ({x},{y}): la casilla no es transitable')
    return v >> 12


def objeto(esp, mapa, x, y):
    return {
        'graphics_id': f'OBJ_EVENT_GFX_SPECIES({esp})',
        'x': x, 'y': y, 'elevation': elevacion(mapa, x, y),
        'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
        'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
        'script': script(esp), 'flag': flag(esp),
    }


def escribir_flags():
    p = f'{R}/include/constants/flags.h'
    s = open(p).read()
    for i, (esp, *_r) in enumerate(LEGENDARIOS):
        n = PRIMER_FLAG + i
        nuevo = f'#define {flag(esp):<20} 0x{n:02X} // Fase F: legendario del postgame oculto'
        viejo = f'#define FLAG_UNUSED_0x{n:03X}    0x{n:02X} // Unused Flag'
        if nuevo in s:
            continue
        if viejo not in s:
            raise SystemExit(f'flags.h: no encuentro {viejo!r}')
        s = s.replace(viejo, nuevo)
    open(p, 'w').write(s)


def escribir_inc():
    import sys
    sys.path.insert(0, os.path.join(R, 'tools', 'poler'))
    sys.path.insert(0, os.path.join(R, 'tools', 'traduccion'))
    from generar_exhibicion import texto
    o = ['@ Generado por tools/legendarios/generar.py. No editar a mano.', '',
         '@ INVESTIGADOR de CIUDAD COLOSALIA: pista del primer legendario sin capturar',
         'Leg_EventScript_Investigador::', '\tlock', '\tfaceplayer',
         '\tgoto_if_unset FLAG_SYS_GAME_CLEAR, Leg_EventScript_AntesDeLaLiga',
         '\tspecial Legendarios_BuscarPista',
         '\tgoto_if_eq VAR_RESULT, 0xFFFF, Leg_EventScript_Todos',
         '\tmsgbox Leg_Text_Saludo, MSGBOX_DEFAULT']
    for i, (esp, *_r) in enumerate(LEGENDARIOS):
        o.append(f'\tcall_if_eq VAR_RESULT, {i}, Leg_EventScript_Pista{camel(esp)}')
    o += ['\tcall_if_eq VAR_0x8005, TRUE, Leg_EventScript_Vuelve', '\trelease', '\tend', '',
          'Leg_EventScript_AntesDeLaLiga::', '\tmsgbox Leg_Text_AntesDeLaLiga, MSGBOX_DEFAULT', '\trelease', '\tend', '',
          'Leg_EventScript_Todos::', '\tmsgbox Leg_Text_Todos, MSGBOX_DEFAULT', '\trelease', '\tend', '',
          'Leg_EventScript_Vuelve::', '\tmsgbox Leg_Text_Vuelve, MSGBOX_DEFAULT', '\treturn', '']
    for esp, *_r in LEGENDARIOS:
        o += [f'Leg_EventScript_Pista{camel(esp)}::', f'\tmsgbox Leg_Text_Pista{camel(esp)}, MSGBOX_DEFAULT', '\treturn', '']
    textos = [texto(k, v) for k, v in TEXTOS.items()]
    textos += [texto(f'Leg_Text_Pista{camel(esp)}', [PISTAS[esp]]) for esp, *_r in LEGENDARIOS]
    for i, (esp, *_r) in enumerate(LEGENDARIOS):
        o += [f'{script(esp)}::', '\tlock', '\tfaceplayer', '\twaitse',
              f'\tplaymoncry SPECIES_{esp}, CRY_MODE_ENCOUNTER', '\tdelay 40', '\twaitmoncry',
              f'\tseteventmon SPECIES_{esp}, {NIVEL}', f'\tsetvar VAR_0x8007, {i}',
              '\tgoto Leg_EventScript_Combate', '\tend', '']
    o += ['Leg_EventScript_Combate::',
          '\tspecial Legendarios_AntesDelCombate',
          '\tspecial BattleSetup_StartLegendaryBattle',
          '\tspecialvar VAR_RESULT, GetBattleOutcome',
          '\tspecial Legendarios_DespuesDelCombate',
          '\tgoto_if_eq VAR_RESULT, B_OUTCOME_RAN, Leg_EventScript_Huiste',
          '\tgoto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Leg_EventScript_Huiste',
          '\tfadescreenswapbuffers FADE_TO_BLACK',
          '\tremoveobject VAR_LAST_TALKED',
          '\tfadescreenswapbuffers FADE_FROM_BLACK',
          '\trelease', '\tend', '',
          '@ Has huido: se queda en su sitio',
          'Leg_EventScript_Huiste::',
          '\trelease', '\tend', '']
    open(f'{R}/data/scripts/legendarios.inc', 'w').write('\n'.join(o) + '\n' + '\n'.join(textos))


def escribir_h():
    o = ['// Generado por tools/legendarios/generar.py. No editar a mano.',
         'static const u16 sLegendariosFlags[] = {']
    o += [f'    {flag(esp)}, // {esp}' for esp, *_r in LEGENDARIOS]
    o += ['};', '']
    open(f'{R}/src/data/legendarios.h', 'w').write('\n'.join(o))


def colocar_hoenn():
    for esp, mapa, x, y, kanto in LEGENDARIOS:
        if kanto:
            continue
        p = f'{R}/data/maps/{mapa}/map.json'
        m = json.load(open(p))
        objs = [ob for ob in m['object_events'] if not str(ob.get('script', '')).startswith('Leg_EventScript_')]
        for ob in objs:
            if (ob['x'], ob['y']) == (x, y) and ob.get('flag', '0') == '0':
                raise SystemExit(f'{mapa} ({x},{y}): ya hay un objeto siempre visible')
        objs.append(objeto(esp, mapa, x, y))
        m['object_events'] = objs
        guardar(p, m)
    mapa, x, y = INVESTIGADOR
    p = f'{R}/data/maps/{mapa}/map.json'
    m = json.load(open(p))
    objs = [ob for ob in m['object_events'] if not str(ob.get('script', '')).startswith('Leg_EventScript_')]
    elevacion(mapa, x, y)
    objs.append({'graphics_id': 'OBJ_EVENT_GFX_SCIENTIST_2', 'x': x, 'y': y, 'elevation': 3,
                 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN', 'movement_range_x': 0, 'movement_range_y': 0,
                 'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                 'script': 'Leg_EventScript_Investigador', 'flag': '0'})
    m['object_events'] = objs
    guardar(p, m)


def guardar(p, m):
    if True:
        with open(p, 'w') as f:
            json.dump(m, f, indent=2, ensure_ascii=False)
            f.write('\n')


def kanto_extra():
    """Lo que hay que poner en extra_objects de los mapas de Kanto."""
    for esp, mapa, x, y, kanto in LEGENDARIOS:
        if kanto:
            ob = objeto(esp, mapa, x, y)
            print(f"{mapa}: {ob}")


if __name__ == '__main__':
    escribir_flags()
    escribir_inc()
    escribir_h()
    colocar_hoenn()
    kanto_extra()
    print('Generado data/scripts/legendarios.inc y src/data/legendarios.h')
