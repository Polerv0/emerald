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
    ('LUGIA',     'SeafloorCavern_Room9',      17, 38, False),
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
    ('ZAPDOS',    'KantoRoute10',               3, 44, True),
]
PRIMER_FLAG = 0x3F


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
    o = ['@ Generado por tools/legendarios/generar.py. No editar a mano.', '']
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
    open(f'{R}/data/scripts/legendarios.inc', 'w').write('\n'.join(o))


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
