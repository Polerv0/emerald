#!/usr/bin/env python3
"""Genera los mapas de Kanto (postgame) para Esmeralda a partir de los de RojoFuego.

Para cada mapa de tools/kanto/kanto_maps.py copia la definición de RojoFuego (layout, música,
posición de objetos, warps, conexiones...), la renombra (MAP_X -> MAP_KANTO_X) y sustituye
todos los scripts por scripts propios en español. Los warps y conexiones hacia mapas de Kanto
que aún no existen se eliminan (esas puertas quedan cerradas).

También:
  - asigna flags propios a los objetos recogibles (registro estable en flags_asignados.json)
  - añade los mapas a map_groups.json y sus scripts a data/event_scripts.s
  - escribe los entrenadores de Kanto en trainers.party/opponents.h (entre marcadores)
  - añade puntos de cura y Pokémon salvajes

Uso: python3 tools/kanto/convert.py   (es idempotente)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kanto_maps as K

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)

# ---------------------------------------------------------------- ancho de texto
def _load_widths():
    src = open(P('src/fonts.c')).read()
    i = src.index('gFontNormalLatinGlyphWidths[] = {')
    body = src[i:src.index('};', i)]
    W = [int(x, 0) for x in re.findall(r'\b(?:0x[0-9a-fA-F]+|\d+)\b', body.split('{', 1)[1])]
    cm = {}
    for line in open(P('charmap.txt'), encoding='utf-8'):
        m = re.match(r"^'(.)'\s*=\s*([0-9A-Fa-f]{2})\s*$", line.split('@')[0].strip())
        if m: cm[m.group(1)] = int(m.group(2), 16)
    return W, cm
_W, _CM = _load_widths()
MAXW = 208

def width(s):
    s = s.replace('{PLAYER}', 'W' * 7).replace('{STR_VAR_1}', 'W' * 10).replace('{STR_VAR_2}', 'W' * 10)
    s = re.sub(r'\{[A-Z_0-9]+\}', '', s)
    return sum(_W[_CM[c]] if c in _CM else 6 for c in s)

def wrap(text):
    """'Párrafo uno|Párrafo dos' -> líneas .string con \\n, \\l y \\p ajustadas a 208 px."""
    pages = []
    for para in text.split('|'):
        lines, cur = [], ''
        for word in para.split():
            cand = word if not cur else cur + ' ' + word
            if width(cand) <= MAXW: cur = cand
            else:
                if not cur: raise SystemExit(f'palabra demasiado larga: {word}')
                lines.append(cur); cur = word
        if cur: lines.append(cur)
        pages.append(lines)
    out = []
    for pi, lines in enumerate(pages):
        for li, l in enumerate(lines):
            last_line = li == len(lines) - 1
            if last_line:
                end = '$' if pi == len(pages) - 1 else '\\p'
            else:
                end = '\\n' if li == 0 else '\\l'
            out.append(f'\t.string "{l}{end}"')
    return '\n'.join(out)

# ---------------------------------------------------------------- utilidades
def upper_snake(name):
    s = re.sub(r'(?<=[a-z])(?=[A-Z])', '_', name)
    return s.replace('__', '_').upper()

def load(name):
    return json.load(open(P('data/maps', name, 'map.json')))

def dump(path, d):
    with open(path, 'w') as f:
        json.dump(d, f, indent=2); f.write('\n')

# ---------------------------------------------------------------- flags de objetos
FLAGREG = P('tools/kanto/flags_asignados.json')
def flag_registry():
    reg = json.load(open(FLAGREG)) if os.path.exists(FLAGREG) else {}
    return reg

def assign_flags(needed):
    """needed: lista de nombres FLAG_KANTO_... ; los asigna a flags libres (FLAG_UNUSED_0x...)."""
    reg = flag_registry()
    # Solo flags que flags.h marca como libres (FLAG_UNUSED_0x...), por este orden de zonas.
    # 0x2A0-0x2A7 quedan de reserva para las megapiedras (tools/megapiedras usa 0x264 + índice).
    libres = {int(v, 16) for v in re.findall(r'#define FLAG_UNUSED_0x([0-9A-F]{3})\s+(?:0x[0-9A-F]+|\(SYSTEM_FLAGS \+ 0x[0-9A-F]+\))\s*// Unused Flag',
                                               open(P('include/constants/flags.h')).read())}
    # 0x8E3-0x91E: flags de sistema libres (se guardan igual). 0x91F no: DAILY_FLAGS_START depende de su nombre.
    orden = list(range(0x4C0, 0x500)) + list(range(0x493, 0x4C0)) + list(range(0x2A8, 0x2BC)) + list(range(0x1DA, 0x1E4)) \
        + [0x2D9, 0x468, 0x470, 0x472, 0x479] + list(range(0x8E3, 0x91F))
    pool = [f'0x{v:03X}' for v in orden if v in libres]
    used = set(reg.values())
    for n in needed:
        if n in reg: continue
        free = [v for v in pool if v not in used]
        if not free: raise SystemExit('no quedan flags libres para objetos de Kanto')
        reg[n] = free[0]; used.add(free[0])
    dump(FLAGREG, reg)
    fl = open(P('include/constants/flags.h')).read()
    for n, v in reg.items():
        hexv = v[2:]
        old = re.compile(r'#define FLAG_UNUSED_0x%s(\s+)(0x%s|\(SYSTEM_FLAGS \+ 0x[0-9A-F]+\))(\s*)// Unused Flag' % (hexv, hexv))
        fl, cnt = old.subn(lambda m: f'#define {n}{m.group(1)}{m.group(2)}{m.group(3)}// Kanto (postgame)', fl)
        if cnt == 0 and not re.search(r'#define %s\s' % n, fl):
            raise SystemExit(f'no encuentro FLAG_UNUSED_0x{hexv} para {n}')
    open(P('include/constants/flags.h'), 'w').write(fl)
    return reg

# ---------------------------------------------------------------- flags de objetos ocultos
# Van en el bloque de flags extra (EXTRA_FLAGS_START, al final de SaveBlock1), porque los
# objetos ocultos necesitan flags >= FLAG_HIDDEN_ITEMS_START y ya no quedan libres.
OCULTOS = P('tools/kanto/flags_ocultos.json')
def assign_hidden_flags(needed):
    reg = json.load(open(OCULTOS)) if os.path.exists(OCULTOS) else {}
    for n in needed:
        if n not in reg:
            reg[n] = max(reg.values(), default=-1) + 1
    if reg and max(reg.values()) >= 256:
        raise SystemExit('no quedan flags extra para objetos ocultos (EXTRA_FLAGS_COUNT)')
    dump(OCULTOS, reg)
    defs = ''.join(f'#define {n:<60} (EXTRA_FLAGS_START + 0x{v:02X})\n' for n, v in sorted(reg.items(), key=lambda x: x[1]))
    fl = open(P('include/constants/flags.h')).read()
    a, b = '// KANTO_OCULTOS_INICIO\n', '// KANTO_OCULTOS_FIN\n'
    if a not in fl:
        fl = fl.replace('#define SPECIAL_FLAGS_START ', a + b + '\n#define SPECIAL_FLAGS_START ', 1)
    i, j = fl.index(a) + len(a), fl.index(b)
    open(P('include/constants/flags.h'), 'w').write(fl[:i] + defs + fl[j:])

# ---------------------------------------------------------------- conversión de un mapa
def convert(name, spec, rename):
    src = load(spec['src'])
    mid = rename[src['id']]
    U = upper_snake(name)
    out = {
        'id': mid, 'name': name, 'layout': spec.get('layout', src['layout']), 'music': spec.get('music', src['music']),
        'region': 'REGION_HOENN', 'region_map_section': src['region_map_section'],
        'requires_flash': spec.get('requires_flash', src.get('requires_flash', False)), 'weather': src.get('weather', 'WEATHER_NONE'),
        'map_type': src['map_type'], 'allow_cycling': src.get('allow_cycling', True),
        'allow_escaping': src.get('allow_escaping', False), 'allow_running': src.get('allow_running', True),
        'show_map_name': src.get('show_map_name', True), 'battle_scene': src.get('battle_scene', 'MAP_BATTLE_SCENE_NORMAL'),
    }
    conns = [dict(c, map=rename[c['map']]) for c in (src.get('connections') or []) if c['map'] in rename]
    conns += spec.get('extra_connections', [])
    out['connections'] = conns or None

    scripts, texts, data = [], [], []
    objs = []
    for i, o in enumerate(src['object_events']):
        act = spec.get('objects', {}).get(i)
        if act is None or 'graphics_id' not in o: continue
        kind = act[0]
        o = dict(o)
        o.pop('local_id', None)
        lab = f'{name}_EventScript_Obj{i}'
        txt = f'{name}_Text_Obj{i}'
        o['flag'] = '0'
        if kind == 'npc':
            scripts.append(f'{lab}::\n\tmsgbox {txt}, MSGBOX_NPC\n\tend\n')
            texts.append((txt, act[1]))
        elif kind == 'nurse':
            o = {'local_id': f'LOCALID_{U}_NURSE', **o}
            scripts.append(f'{lab}::\n\tsetvar VAR_0x800B, LOCALID_{U}_NURSE\n\tcall Common_EventScript_PkmnCenterNurse\n\twaitmessage\n\twaitbuttonpress\n\trelease\n\tend\n')
        elif kind == 'mart':
            items = ''.join(f'\t.2byte {it}\n' for it in act[1])
            scripts.append(f'{lab}::\n\tlock\n\tfaceplayer\n\tmessage gText_HowMayIServeYou\n\twaitmessage\n\tpokemart {name}_Pokemart{i}\n\tmsgbox gText_PleaseComeAgain, MSGBOX_DEFAULT\n\trelease\n\tend\n')
            data.append(f'\t.align 2\n{name}_Pokemart{i}:\n{items}\tpokemartlistend\n')
        elif kind == 'trainer':
            _, tid, intro, defeat, after = act
            o['trainer_type'] = 'TRAINER_TYPE_NORMAL'
            if o.get('trainer_sight_or_berry_tree_id', '0') in ('0', 0): o['trainer_sight_or_berry_tree_id'] = '3'
            scripts.append(f'{lab}::\n\ttrainerbattle_single {tid}, {txt}_Intro, {txt}_Defeat\n\tmsgbox {txt}_After, MSGBOX_AUTOCLOSE\n\tend\n')
            texts += [(txt + '_Intro', intro), (txt + '_Defeat', defeat), (txt + '_After', after)]
        elif kind == 'item':
            item = act[1]
            flag = f'FLAG_KANTO_ITEM_{U.replace("KANTO_", "")}_{item.replace("ITEM_", "")}'
            o['flag'] = flag; o['graphics_id'] = 'OBJ_EVENT_GFX_ITEM_BALL'
            scripts.append(f'{lab}::\n\tfinditem {item}\n\tend\n')
            spec.setdefault('_flags', []).append(flag)
        elif kind == 'cut':
            o['graphics_id'] = 'OBJ_EVENT_GFX_CUTTABLE_TREE'
            o['flag'] = act[1] if len(act) > 1 else '0'
            lab = 'EventScript_CutTree'
        elif kind == 'script':
            lab = act[1]
            if len(act) > 2 and act[2]: o = {'local_id': act[2], **o}
            if len(act) > 3:  # flag propio: el objeto desaparece cuando está activo
                o['flag'] = act[3]; spec.setdefault('_flags', []).append(act[3])
        else:
            raise SystemExit(f'{name}: acción desconocida {kind}')
        if 'gfx' in spec.get('objects_gfx', {}).get(i, {}): o['graphics_id'] = spec['objects_gfx'][i]['gfx']
        if o['graphics_id'].startswith('OBJ_EVENT_GFX_VAR_'):
            raise SystemExit(f'{name}: objeto {i} usa {o["graphics_id"]}; pon un sprite fijo en objects_gfx')
        o['script'] = lab
        objs.append(o)
    for j, e in enumerate(spec.get('extra_objects', [])):
        e = dict(e)
        if 'text' in e:
            lab = f'{name}_EventScript_Extra{j}'; txt = f'{name}_Text_Extra{j}'
            scripts.append(f'{lab}::\n\tmsgbox {txt}, MSGBOX_NPC\n\tend\n')
            texts.append((txt, e.pop('text'))); e['script'] = lab
        base = {'graphics_id': 'OBJ_EVENT_GFX_WORKER_M', 'elevation': 3, 'movement_type': 'MOVEMENT_TYPE_FACE_DOWN',
                'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
                'trainer_sight_or_berry_tree_id': '0', 'flag': '0'}
        base.update(e); objs.append(base)
    out['object_events'] = objs

    # warps: se conservan los que van a mapas incluidos; los índices se recalculan en una segunda pasada
    out['warp_events'] = [dict(w, _old=i) for i, w in enumerate(src['warp_events'])]
    coords = []
    for c in spec.get('coords', []):
        coords.append({'type': 'trigger', 'x': c['x'], 'y': c['y'], 'elevation': c.get('elevation', 3),
                       'var': 'VAR_TEMP_1', 'var_value': '0', 'script': c['script']})
    out['coord_events'] = coords
    bgs = []
    for i, b in enumerate(src.get('bg_events', [])):
        if b.get('type') == 'hidden_item' and i not in spec.get('hidden_skip', ()):
            flag = f'FLAG_KANTO_HIDDEN_{U.replace("KANTO_", "")}_{b["item"].replace("ITEM_", "")}'
            while flag in spec.get('_hidden', []): flag += '_B'
            spec.setdefault('_hidden', []).append(flag)
            bgs.append({'type': 'hidden_item', 'x': b['x'], 'y': b['y'], 'elevation': b.get('elevation', 3),
                        'item': b['item'], 'flag': flag, 'quantity': b.get('quantity', 1),
                        'underfoot': b.get('underfoot', False)})
            continue
        t = spec.get('signs', {}).get(i)
        if t is None or b.get('type') != 'sign': continue
        if isinstance(t, tuple) and t[0] == 'script':  # cartel con script propio (p. ej. panel de ascensor)
            bgs.append({'type': 'sign', 'x': b['x'], 'y': b['y'], 'elevation': b.get('elevation', 0),
                        'player_facing_dir': b.get('player_facing_dir', 'BG_EVENT_PLAYER_FACING_ANY'), 'script': t[1]})
            continue
        lab = f'{name}_EventScript_Sign{i}'; txt = f'{name}_Text_Sign{i}'
        scripts.append(f'{lab}::\n\tmsgbox {txt}, MSGBOX_SIGN\n\tend\n')
        texts.append((txt, t))
        bgs.append({'type': 'sign', 'x': b['x'], 'y': b['y'], 'elevation': b.get('elevation', 0),
                    'player_facing_dir': b.get('player_facing_dir', 'BG_EVENT_PLAYER_FACING_ANY'), 'script': lab})
    for s in spec.get('extra_signs', []):
        j = len(bgs); lab = f'{name}_EventScript_ExtraSign{j}'; txt = f'{name}_Text_ExtraSign{j}'
        scripts.append(f'{lab}::\n\tmsgbox {txt}, MSGBOX_SIGN\n\tend\n'); texts.append((txt, s['text']))
        bgs.append({'type': 'sign', 'x': s['x'], 'y': s['y'], 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': lab})
    out['bg_events'] = bgs

    ms = spec.get('map_scripts')
    head = f'@ {name}: generado por tools/kanto/convert.py a partir de {spec["src"]}. No editar a mano.\n'
    head += f'{name}_MapScripts::\n' + (ms if ms else '') + '\t.byte 0\n'
    body = '\n'.join(scripts) + '\n' + spec.get('extra_scripts', '') + '\n'
    body += '\n'.join(data) + '\n'
    for lab, t in texts + list(spec.get('texts', {}).items()):
        body += f'{lab}:\n{wrap(t)}\n\n'
    return out, head + '\n' + body

def main():
    rename = dict(K.EXISTING)
    for name, spec in K.MAPS.items():
        rename[load(spec['src'])['id']] = 'MAP_' + upper_snake(name)
    converted = {}
    for name, spec in K.MAPS.items():
        converted[name] = convert(name, spec, rename)
    # segunda pasada: warps
    kept = {}
    for name, (m, _) in converted.items():
        ws = [w for w in m['warp_events'] if w['dest_map'] in rename or w['dest_map'] == 'MAP_DYNAMIC']
        kept[m['id']] = {w['_old']: i for i, w in enumerate(ws)}
        m['warp_events'] = ws
    src_of = {('MAP_' + upper_snake(n)): load(s['src']) for n, s in K.MAPS.items()}
    for name, (m, _) in converted.items():
        for w in m['warp_events']:
            w.pop('_old')
            if w['dest_map'] == 'MAP_DYNAMIC': continue  # ascensores: destino fijado por script
            dest = rename[w['dest_map']]
            w['dest_map'] = dest
            old = int(w['dest_warp_id'])
            if dest in kept:
                if old not in kept[dest]:
                    raise SystemExit(f'{name}: el warp destino {old} de {dest} no existe')
                w['dest_warp_id'] = str(kept[dest][old])
    flags = []
    for name, spec in K.MAPS.items(): flags += spec.get('_flags', [])
    assign_flags(flags)
    ocultos = []
    for name, spec in K.MAPS.items(): ocultos += spec.get('_hidden', [])
    assign_hidden_flags(ocultos)
    for name, (m, inc) in converted.items():
        os.makedirs(P('data/maps', name), exist_ok=True)
        dump(P('data/maps', name, 'map.json'), m)
        open(P('data/maps', name, 'scripts.inc'), 'w').write(inc)
    # grupos de mapas
    g = json.load(open(P('data/maps/map_groups.json')))
    # WarpData.mapNum es s8: un grupo no puede pasar de 128 mapas, así que
    # los que no caben van a gMapGroup_KantoPostgame2, gMapGroup_KantoPostgame3...
    grupos = ['gMapGroup_KantoPostgame'] + [k for k in g['group_order'] if k.startswith('gMapGroup_KantoPostgame') and k != 'gMapGroup_KantoPostgame']
    for name in K.MAPS:
        if any(name in g[k] for k in grupos): continue
        destino = next((k for k in grupos if len(g[k]) < 128), None)
        if destino is None:
            destino = 'gMapGroup_KantoPostgame%d' % (len(grupos) + 1)
            g[destino] = []; g['group_order'].append(destino); grupos.append(destino)
        g[destino].append(name)
    dump(P('data/maps/map_groups.json'), g)
    # includes de scripts
    es = open(P('data/event_scripts.s')).read()
    anchor = '\t.include "data/maps/KantoOaksLab/scripts.inc"\n'
    for name in K.MAPS:
        inc = f'\t.include "data/maps/{name}/scripts.inc"\n'
        if inc not in es:
            es = es.replace(anchor, anchor + inc, 1); anchor = inc
        else:
            anchor = inc
    open(P('data/event_scripts.s'), 'w').write(es)
    # entrenadores, salvajes y puntos de cura
    write_trainers(); write_wild(); write_heal()
    print('mapas de Kanto generados:', ', '.join(K.MAPS))

def replace_between(path, begin, end, content, anchor_after=None, anchor_before=None):
    s = open(path, encoding='utf-8').read()
    block = f'{begin}\n{content}{end}\n'
    if begin in s:
        a = s.index(begin); b = s.index(end, a) + len(end) + 1
        s = s[:a] + block + s[b:]
    elif anchor_before:
        i = s.index(anchor_before); s = s[:i] + block + '\n' + s[i:]
    else:
        s = s.rstrip('\n') + '\n\n' + block
    open(path, 'w', encoding='utf-8').write(s)

def write_trainers():
    ids, party = '', ''
    first = 866
    # Ids ya usados fuera del bloque de Kanto (p. ej. la exhibición de POLER/ADRIAN): se saltan.
    op = open(P('include/constants/opponents.h')).read()
    a, b = op.index('// KANTO_ENTRENADORES_INICIO'), op.index('// KANTO_ENTRENADORES_FIN')
    fuera = op[:a] + op[b:]
    reservados = {int(n) for n in re.findall(r'#define TRAINER_\w+\s+(\d+)', fuera)}
    # Nombres oficiales en español (Rojo Fuego europeo, pokefirered rama pret_europe)
    nombres = json.load(open(os.path.join(os.path.dirname(__file__), 'nombres_es.json'), encoding='utf-8'))
    tid = first
    for const, text in K.TRAINERS:
        while tid in reservados: tid += 1
        if const in nombres:
            text = re.sub(r'^Name: .*$', 'Name: ' + nombres[const], text, count=1, flags=re.M)
        ids += f'#define {const:<36}{tid}\n'
        party += text.strip('\n') + '\n\n'
        tid += 1
    count = tid
    replace_between(P('include/constants/opponents.h'), '// KANTO_ENTRENADORES_INICIO (generado por tools/kanto/convert.py)',
                    '// KANTO_ENTRENADORES_FIN', ids, anchor_before='// NOTE: Because each Trainer uses a flag')
    op = open(P('include/constants/opponents.h')).read()
    # Cuenta también los entrenadores definidos después de Kanto (exhibición POLER/ADRIAN)
    count = max([count] + [int(n) + 1 for n in re.findall(r'#define TRAINER_\w+\s+(\d+)', op)])
    op = re.sub(r'#define TRAINERS_COUNT_EMERALD\s+\d+', f'#define TRAINERS_COUNT_EMERALD     {count}', op)
    open(P('include/constants/opponents.h'), 'w').write(op)
    replace_between(P('src/data/trainers.party'), '/* KANTO_ENTRENADORES_INICIO (generado por tools/kanto/convert.py) */',
                    '/* KANTO_ENTRENADORES_FIN */', party)

def write_wild():
    for path in ['src/data/wild_encounters.json', 'tools/hoenn_ampliado/wild_encounters.base.json']:
        d = json.load(open(P(path)))
        g = d['wild_encounter_groups'][0]
        names = {e['map'] for e in K.WILD}
        g['encounters'] = [e for e in g['encounters'] if e.get('map') not in names] + K.WILD
        dump(P(path), d)

def write_heal():
    d = json.load(open(P('src/data/heal_locations.json')))
    ids = {h['id'] for h in K.HEAL}
    d['heal_locations'] = [h for h in d['heal_locations'] if h['id'] not in ids] + K.HEAL
    dump(P('src/data/heal_locations.json'), d)

if __name__ == '__main__':
    main()
