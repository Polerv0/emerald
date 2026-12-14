#!/usr/bin/env python3
"""Coloca las bolas de megapiedras y cristales Z definidas en placement.py.
Cada bola se pone junto a un objeto o PNJ que ya existe en el mapa (así es
seguro que se puede llegar), a la misma altura, en una casilla libre y de
suelo normal (no agua, ni saliente, ni hielo). Idempotente."""
import json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from placement import MEGA_STONES, Z_CRYSTALS

FIRST_FLAG = 0x264
ITEMS = list(MEGA_STONES.items()) + list(Z_CRYSTALS.items())
TAG = 'Mega/Z'  # marca en local_id para poder rehacer

def R(p): return os.path.join(ROOT, p)

# --- comportamientos de metatile permitidos ---
mb = open(R('include/constants/metatile_behaviors.h')).read()
mb_names = re.findall(r'^\s+(MB_[A-Z0-9_]+)', mb[mb.index('enum'):], re.M)
OK_MB = {mb_names.index(n) for n in ('MB_NORMAL', 'MB_TALL_GRASS', 'MB_SHORT_GRASS', 'MB_CAVE',
                                     'MB_INDOOR_ENCOUNTER', 'MB_SAND', 'MB_MOUNTAIN_TOP')}

headers = open(R('src/data/tilesets/headers.h')).read()
metatiles = open(R('src/data/tilesets/metatiles.h')).read()
def attrs_for(tileset):
    blk = headers[headers.index(f'{tileset} =') if f'{tileset} =' in headers else headers.index(tileset):]
    name = re.search(r'\.metatileAttributes = (\w+)', blk).group(1)
    path = re.search(re.escape(name) + r'\[\] = INCBIN_U16\("([^"]+)"', metatiles).group(1)
    d = open(R(path), 'rb').read()
    return struct.unpack(f'<{len(d)//2}H', d)

layouts = {l['id']: l for l in json.load(open(R('data/layouts/layouts.json')))['layouts'] if 'id' in l}

def grid(m):
    lay = layouts[m['layout']]
    w, h = lay['width'], lay['height']
    d = open(R(lay['blockdata_filepath']), 'rb').read()
    pa, sa = attrs_for(lay['primary_tileset']), attrs_for(lay['secondary_tileset'])
    def tile(x, y):
        if not (0 <= x < w and 0 <= y < h): return None
        v = struct.unpack_from('<H', d, 2 * (y * w + x))[0]
        mt = v & 0x3FF
        a = pa[mt] if mt < 512 else sa[mt - 512] if mt - 512 < len(sa) else 0
        return {'coll': (v >> 10) & 3, 'elev': v >> 12, 'mb': a & 0xFF}
    return tile

FAILS = []
by_map = {}
for i, (item, mapname) in enumerate(ITEMS):
    by_map.setdefault(mapname, []).append((item, FIRST_FLAG + i))

for mapname, items in by_map.items():
    p = R(f'data/maps/{mapname}/map.json')
    m = json.load(open(p))
    objs = [o for o in m['object_events'] if not str(o.get('local_id', '')).startswith('LOCALID_MEGAZ_')]
    tile = grid(m)
    occupied = set()
    for o in objs:
        rx, ry = o.get('movement_range_x', 0), o.get('movement_range_y', 0)
        for dx in range(-rx - 1, rx + 2):
            for dy in range(-ry - 1, ry + 2):
                occupied.add((o['x'] + dx, o['y'] + dy))
    for e in m.get('warp_events', []) + m.get('coord_events', []) + m.get('bg_events', []):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                occupied.add((e['x'] + dx, e['y'] + dy))
    anchors = sorted(objs, key=lambda o: (o.get('script') != 'Common_EventScript_FindItem',
                                         o.get('trainer_type') != 'TRAINER_TYPE_NONE'))
    for item, flag in items:
        best = None
        for a in anchors:
            t0 = tile(a['x'], a['y'])
            if not t0: continue
            elev = t0['elev']
            if elev in (0, 1, 15): continue
            for r in (2, 3, 4):
                for dx in range(-r, r + 1):
                    for dy in range(-r, r + 1):
                        x, y = a['x'] + dx, a['y'] + dy
                        t = tile(x, y)
                        if not t or t['coll'] or t['elev'] != elev or t['mb'] not in OK_MB or (x, y) in occupied:
                            continue
                        # debe poder llegarse andando desde el ancla (BFS local)
                        seen, st = {(a['x'], a['y'])}, [(a['x'], a['y'])]
                        ok = False
                        while st and not ok:
                            cx, cy = st.pop()
                            for nx, ny in ((cx+1, cy), (cx-1, cy), (cx, cy+1), (cx, cy-1)):
                                if (nx, ny) in seen or abs(nx - a['x']) > r + 1 or abs(ny - a['y']) > r + 1: continue
                                tt = tile(nx, ny)
                                if not tt or tt['coll'] or tt['elev'] != elev or tt['mb'] not in OK_MB: continue
                                if (nx, ny) == (x, y): ok = True; break
                                seen.add((nx, ny)); st.append((nx, ny))
                        if not ok: continue
                        walls = sum(1 for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1))
                                    if not tile(nx, ny) or tile(nx, ny)['coll'])
                        score = (walls, -abs(dx) - abs(dy), -((x * 31 + y * 17 + flag) % 7))
                        if best is None or score > best[0]:
                            best = (score, x, y, elev)
                if best: break
            if best: break
        if not best:
            FAILS.append(f'{mapname}: no encuentro sitio para {item}')
            continue
        _, x, y, elev = best
        occupied |= {(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
        objs.append({'local_id': f'LOCALID_MEGAZ_{item}', 'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL',
                     'x': x, 'y': y, 'elevation': elev, 'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND',
                     'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NONE',
                     'trainer_sight_or_berry_tree_id': f'ITEM_{item}', 'script': 'Common_EventScript_FindItem',
                     'flag': f'FLAG_ITEM_{item}'})
        print(f'{item:14} -> {mapname} ({x},{y})')
    m['object_events'] = objs
    with open(p, 'w') as f:
        json.dump(m, f, indent=2, ensure_ascii=False); f.write('\n')

if FAILS:
    sys.exit('\n'.join(FAILS))

# flags
fp = R('include/constants/flags.h')
s = open(fp).read()
for i, (item, _) in enumerate(ITEMS):
    v = FIRST_FLAG + i
    old = re.search(rf'#define (FLAG_UNUSED_0x{v:03X}|FLAG_ITEM_{item}) +0x{v:03X}[^\n]*', s)
    if not old:
        sys.exit(f'flag 0x{v:03X} no disponible')
    s = s.replace(old.group(0), f'#define FLAG_ITEM_{item:<28} 0x{v:03X} // Megapiedra/cristal Z (tools/megapiedras)')
open(fp, 'w').write(s)
print(len(ITEMS), 'objetos colocados')
