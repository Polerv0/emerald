#!/usr/bin/env python3
"""Datos para las partidas guardadas "completas":

  * objetos():  todos los objetos útiles del juego, por bolsillo y en orden de
                prioridad (lo que no cabe en la Mochila va al PC).
  * EQUIPO_ROTO: el equipo de 6 del jugador.
  * cajas():    420 Pokémon (14 cajas x 30) con sets competitivos generados
                a partir de los datos del propio juego: estadísticas base,
                movimientos que puede aprender (all_learnables.json) y los
                datos de cada movimiento (moves_info.h).

Uso suelto (para revisar los sets):  python3 tools/saves/competitivo.py
"""
import json, os, re

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

# ---------------------------------------------------------------- objetos
# Categorías (sortType) que no se dan: cartas, objetos para vender, reliquias,
# parches de colores, objetos de concurso, abonos y el "objeto vacío".
CATEGORIAS_FUERA = {'ITEM_TYPE_MAIL', 'ITEM_TYPE_SELLABLE', 'ITEM_TYPE_RELIC', 'ITEM_TYPE_SHARD',
                    'ITEM_TYPE_CONTEST_HELD_ITEM', 'ITEM_TYPE_GROWTH', 'ITEM_TYPE_UNCATEGORIZED'}
# Orden de prioridad dentro del bolsillo Objetos (lo último es lo que antes acaba en el PC)
ORDEN = ['HEALTH_RECOVERY', 'STATUS_RECOVERY', 'PP_RECOVERY', 'LEVEL_UP_ITEM', 'STAT_BOOST_DRINK',
         'NATURE_MINT', 'FIELD_USE', 'BATTLE_ITEM', 'HELD_ITEM', 'SPECIAL_HELD_ITEM', 'MEGA_STONE',
         'Z_CRYSTAL', 'TYPE_BOOST_HELD_ITEM', 'EV_BOOST_HELD_ITEM', 'EVOLUTION_STONE', 'EVOLUTION_ITEM',
         'PLATE', 'MEMORY', 'DRIVE', 'GEM', 'X_ITEM', 'TERA_SHARD', 'INCENSE', 'NECTAR',
         'STAT_BOOST_FEATHER', 'STAT_BOOST_MOCHI', 'FLUTE', 'AUX_ITEM', 'FOSSIL']
# Objetos clave: los 30 que caben en el bolsillo; el resto útil va al PC.
CLAVE_MOCHILA = ['MACH_BIKE', 'ACRO_BIKE', 'OLD_ROD', 'GOOD_ROD', 'SUPER_ROD', 'DOWSING_MACHINE',
                 'MEGA_RING', 'Z_POWER_RING', 'DYNAMAX_BAND', 'TERA_ORB', 'EXP_SHARE', 'ESCAPE_ROPE',
                 'SHINY_CHARM', 'OVAL_CHARM', 'CATCHING_CHARM', 'EXP_CHARM', 'ROTOM_CATALOG', 'GRACIDEA',
                 'REVEAL_GLASS', 'DNA_SPLICERS', 'ZYGARDE_CUBE', 'PRISON_BOTTLE', 'N_SOLARIZER',
                 'N_LUNARIZER', 'REINS_OF_UNITY', 'VS_SEEKER', 'WAILMER_PAIL', 'GO_GOGGLES',
                 'DEVON_SCOPE', 'COIN_CASE']
CLAVE_PC = ['POKEBLOCK_CASE', 'SOOT_SACK', 'POWDER_JAR', 'POKE_RADAR', 'POKE_FLUTE', 'TOWN_MAP',
            'EON_TICKET', 'MYSTIC_TICKET', 'AURORA_TICKET', 'OLD_SEA_MAP', 'CONTEST_PASS', 'SILPH_SCOPE',
            'SCROLL_OF_DARKNESS', 'SCROLL_OF_WATERS', 'GLIMMERING_CHARM']
# Fuera: objetos de la historia (cartas, piezas, llaves, pases...), que podrían
# saltarse o confundir escenas de Hoenn y Kanto.


def _items():
    t = open(f'{R}/src/data/items.h').read()
    trozos = re.split(r'\n    \[(ITEM_\w+)\]\s*=\s*\n?\s*\{', t)
    for i in range(1, len(trozos), 2):
        cuerpo = trozos[i + 1]
        bolsillo = re.search(r'\.pocket\s*=\s*(\w+)', cuerpo).group(1)
        tipo = re.search(r'\.sortType\s*=\s*(\w+)', cuerpo)
        yield trozos[i], bolsillo, tipo.group(1) if tipo else 'ITEM_TYPE_UNCATEGORIZED'


# 900 y no 999: así se pueden seguir recogiendo objetos sin que salga "MOCHILA llena"
CANTIDAD = 900
HUECOS_LIBRES = 40   # huecos que se dejan vacíos en el bolsillo Objetos


def objetos():
    """[(ITEM_X, cantidad, solo_pc)] en el orden en que se deben añadir."""
    todos = list(_items())
    tms = [n for n, b, _ in todos if b == 'POCKET_TM_HM']
    movs_tm = set(re.findall(r'F\((\w+)\)', open(f'{R}/include/constants/tms_hms.h').read()))
    lista = [(n, 1, False) for n in tms if re.match(r'ITEM_[TH]M_(\w+)$', n) and n[8:] in movs_tm]
    lista += [(n, CANTIDAD, False) for n, b, _ in todos if b == 'POCKET_POKE_BALLS']
    lista += [(n, CANTIDAD, False) for n, b, _ in todos if b == 'POCKET_BERRIES']
    lista += [(f'ITEM_{n}', 1, False) for n in CLAVE_MOCHILA]
    lista += [(f'ITEM_{n}', 1, True) for n in CLAVE_PC]
    objs = [(n, tipo) for n, b, tipo in todos if b == 'POCKET_ITEMS' and tipo not in CATEGORIAS_FUERA]
    objs.sort(key=lambda o: ORDEN.index(o[1][10:]) if o[1][10:] in ORDEN else len(ORDEN))
    lista += [(n, CANTIDAD, False) for n, _ in objs]
    return lista


# ---------------------------------------------------------------- equipo
# (especie, objeto, naturaleza, habilidad 0-2, movimientos)
EQUIPO_ROTO = [
    ('RAYQUAZA', 'LIFE_ORB', 'ADAMANT', 0, ['DRAGON_ASCENT', 'DRAGON_DANCE', 'EXTREME_SPEED', 'EARTHQUAKE']),
    ('CALYREX_SHADOW', 'LIFE_ORB', 'TIMID', 0, ['ASTRAL_BARRAGE', 'PSYSHOCK', 'NASTY_PLOT', 'PROTECT']),
    ('ZACIAN', 'RUSTED_SWORD', 'JOLLY', 0, ['IRON_HEAD', 'CLOSE_COMBAT', 'PLAY_ROUGH', 'SWORDS_DANCE']),
    ('KYOGRE', 'BLUE_ORB', 'MODEST', 0, ['ORIGIN_PULSE', 'THUNDER', 'ICE_BEAM', 'CALM_MIND']),
    ('GROUDON', 'RED_ORB', 'ADAMANT', 0, ['PRECIPICE_BLADES', 'FIRE_PUNCH', 'STONE_EDGE', 'SWORDS_DANCE']),
    ('MEWTWO', 'MEWTWONITE_Y', 'TIMID', 0, ['PSYSTRIKE', 'AURA_SPHERE', 'ICE_BEAM', 'FIRE_BLAST']),
]
EVS = {'fis': [4, 252, 0, 252, 0, 0], 'esp': [4, 0, 0, 252, 252, 0],      # PS, Ata, Def, Vel, AtE, DfE
       'fis_lento': [252, 252, 4, 0, 0, 0], 'esp_lento': [252, 0, 0, 0, 252, 4]}
EVS_EQUIPO = ['fis', 'esp', 'fis', 'esp', 'fis', 'esp']

# ---------------------------------------------------------------- cajas
NO_FORMAS = re.compile(r'_(MEGA|GMAX|PRIMAL|TOTEM|ULTRA|ETERNAMAX|BATTLE_BOND|ASH|BUSTED|ZEN|PIROUETTE|'
                       r'BLADE|SCHOOL|CORE|NOICE|HANGRY|GULPING|GORGING|HERO|CROWNED|COMPLETE|SUNSHINE|'
                       r'ACTIVE|TERASTAL|STELLAR|COSPLAY|ROCK_STAR|BELLE|POP_STAR|PH_D|LIBRE|CAP|'
                       r'PARTNER|STARTER|EAST|WORLD|STARTER|TERA|BATTLE|SPIKY|PRIMAL|RIDE|NOICE|'
                       r'BUSTED|DADA|LOW_KEY_GMAX|AMPED_GMAX|FAN|FROST|HEAT|MOW|WASH|ORIGIN)$')
NO_ESPECIES = {'NONE', 'EGG', 'SHEDINJA', 'DITTO', 'SMEARGLE', 'UNOWN', 'WOBBUFFET', 'WYNAUT', 'ARCEUS',
               'SILVALLY', 'COSMOEM', 'TYPE_NULL', 'ETERNATUS_ETERNAMAX'}
CHULAS = ['SPEED_BOOST', 'ADAPTABILITY', 'HUGE_POWER', 'PURE_POWER', 'PROTEAN', 'LIBERO', 'TOUGH_CLAWS',
          'SHEER_FORCE', 'TECHNICIAN', 'MOXIE', 'MAGIC_GUARD', 'MULTISCALE', 'DROUGHT', 'DRIZZLE',
          'SAND_STREAM', 'SNOW_WARNING', 'INTIMIDATE', 'REGENERATOR', 'MAGIC_BOUNCE', 'LEVITATE',
          'STRONG_JAW', 'IRON_FIST', 'GUTS', 'SKILL_LINK', 'TINTED_LENS', 'SERENE_GRACE', 'PRANKSTER',
          'BEAST_BOOST', 'SWIFT_SWIM', 'CHLOROPHYLL', 'SAND_RUSH', 'SLUSH_RUSH', 'UNBURDEN',
          'SOLAR_POWER', 'SHARPNESS', 'ROCK_HEAD', 'RECKLESS', 'MOLD_BREAKER', 'UNAWARE', 'THICK_FAT',
          'GORILLA_TACTICS', 'INTREPID_SWORD', 'DAUNTLESS_SHIELD', 'PROTOSYNTHESIS', 'QUARK_DRIVE']
SETUP_FIS = ['SHELL_SMASH', 'DRAGON_DANCE', 'SWORDS_DANCE', 'VICTORY_DANCE', 'SHIFT_GEAR', 'BULK_UP', 'COIL']
SETUP_ESP = ['SHELL_SMASH', 'QUIVER_DANCE', 'TAIL_GLOW', 'NASTY_PLOT', 'CALM_MIND']
MOVS_FUERA = {'MISTY_EXPLOSION', 'TERA_BLAST', 'TERA_STARSTORM', 'STRUGGLE'}
EFECTOS_FUERA = re.compile(r'TWO_TURN|SOLAR|SKY_ATTACK|RECHARGE|EXPLOSION|FOCUS_PUNCH|DREAM_EATER|SNORE|'
                           r'SYNCHRONOISE|LAST_RESORT|FUTURE_SIGHT|BELCH|SKY_DROP|UPROAR|FLING|NATURAL_GIFT|'
                           r'SPIT_UP|SHELL_TRAP|MIND_BLOWN|MAX_HP_50|ROLLOUT|FINAL_GAMBIT|STEEL_ROLLER|'
                           r'FIRST_TURN_ONLY|FAKE_OUT|METEOR_BEAM|GEOMANCY|DOOM_DESIRE|HYPERSPACE|'
                           r'POLTERGEIST|BURN_UP|DOUBLE_SHOCK|AURA_WHEEL|SUCKER_PUNCH|UPPER_HAND')


def _bloques(texto, prefijo):
    trozos = re.split(r'\n    \[(%s\w+)\]\s*=\s*\n?\s*\{' % prefijo, texto)
    return [(trozos[i], trozos[i + 1].split('\n    },')[0]) for i in range(1, len(trozos), 2)]


def _movimientos():
    m = {}
    for nombre, c in _bloques(open(f'{R}/src/data/moves_info.h').read(), 'MOVE_'):
        def g(campo, defecto=None):
            x = re.search(r'\n\s*\.%s\s*=\s*([^,\n]+)' % campo, c)
            return x.group(1).strip() if x else defecto
        pot = g('power', '0')
        acc = g('accuracy', '0')
        m[nombre[5:]] = {'pot': int(pot) if pot.isdigit() else 0, 'acc': int(acc) if acc.isdigit() else 0,
                         'tipo': g('type', 'TYPE_NONE'), 'cat': g('category', ''), 'efecto': g('effect', ''),
                         'prio': g('priority', '0'),
                         'malo': bool(re.search(r'MOVE_EFFECT_RECHARGE|twoTurnAttack|SEMI_INVULNERABLE|selfDestruct|faintsUser', c))}
    return m


def _especies():
    esp = {}
    for f in sorted(os.listdir(f'{R}/src/data/pokemon/species_info')):
        if not re.match(r'gen_\d+_families\.h', f):
            continue
        for nombre, c in _bloques(open(f'{R}/src/data/pokemon/species_info/{f}').read(), 'SPECIES_'):
            st = [re.search(r'\.base%s\s*=\s*(\d+)' % s, c) for s in ('HP', 'Attack', 'Defense', 'Speed', 'SpAttack', 'SpDefense')]
            if not all(st):
                continue
            tipos = re.search(r'\.types = MON_TYPES\((\w+)(?:,\s*(\w+))?\)', c)
            habs = re.search(r'\.abilities = \{([^}]*)\}', c)
            esp[nombre[8:]] = {
                'st': [int(s.group(1)) for s in st],
                'tipos': [t for t in tipos.groups() if t] if tipos else [],
                'habs': [h.strip()[8:] for h in habs.group(1).split(',')] if habs else [],
                'evoluciona': '.evolutions =' in c,
                'leyenda': bool(re.search(r'\.is(Restricted|Sub)Legendary = TRUE|\.isMythical = TRUE', c)),
                'forma_rara': bool(re.search(r'\.is(MegaEvolution|Gigantamax|PrimalReversion|Totem|UltraBurst|TeraForm) = TRUE', c)),
            }
    return esp


def _megas():
    t = open(f'{R}/src/data/pokemon/form_change_tables.h').read()
    return {base: item for base, item in re.findall(
        r'FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM,\s*SPECIES_(\w+?)_MEGA(?:_[XYZ])?,\s*ITEM_(\w+)\}', t)}


def _set(nombre, e, movs, aprende, megas):
    hp, at, de, ve, ae, dfe = e['st']
    fisico = at >= ae
    cat = 'DAMAGE_CATEGORY_PHYSICAL' if fisico else 'DAMAGE_CATEGORY_SPECIAL'
    candidatos = []
    for mv in aprende:
        d = movs.get(mv)
        if not d or d['malo'] or mv in MOVS_FUERA or d['cat'] != cat or d['pot'] < 50 or (d['acc'] and d['acc'] < 75) or EFECTOS_FUERA.search(d['efecto']):
            continue
        p = d['pot'] * (d['acc'] or 100) / 100 * (1.5 if d['tipo'] in e['tipos'] else 1)
        candidatos.append((p, mv, d['tipo']))
    candidatos.sort(reverse=True)
    elegidos, tipos_usados = [], set()
    for t in e['tipos']:                                     # mejor ataque de cada tipo propio
        for p, mv, tp in candidatos:
            if tp == t:
                elegidos.append(mv); tipos_usados.add(tp); break
    setup = next((s for s in (SETUP_FIS if fisico else SETUP_ESP) if s in aprende), None)
    huecos = 3 if setup else 4
    for p, mv, tp in candidatos:                              # cobertura: tipos distintos
        if len(elegidos) >= huecos:
            break
        if tp not in tipos_usados:
            elegidos.append(mv); tipos_usados.add(tp)
    for p, mv, tp in candidatos:                              # relleno si faltan
        if len(elegidos) >= huecos:
            break
        if mv not in elegidos:
            elegidos.append(mv)
    if setup:
        elegidos.append(setup)
    if 'PROTECT' in aprende:
        while len(elegidos) < 4:
            elegidos.append('PROTECT'); break
    lento = ve < 60
    clave = ('fis' if fisico else 'esp') + ('_lento' if lento else '')
    if lento:
        naturaleza = 'BRAVE' if fisico else 'QUIET'
    elif fisico:
        naturaleza = 'JOLLY' if ve >= 95 else 'ADAMANT'
    else:
        naturaleza = 'TIMID' if ve >= 95 else 'MODEST'
    if nombre in megas:
        objeto = megas[nombre]
    elif setup:
        objeto = 'LIFE_ORB'
    elif lento:
        objeto = 'LEFTOVERS' if hp + de + dfe >= 270 else ('CHOICE_BAND' if fisico else 'CHOICE_SPECS')
    elif ve >= 85:
        objeto = 'CHOICE_SCARF'
    else:
        objeto = 'CHOICE_BAND' if fisico else 'CHOICE_SPECS'
    habs = e['habs']
    hab = next((i for i in (2, 1, 0) if i < len(habs) and habs[i] in CHULAS), 0)
    return (nombre, objeto, naturaleza, hab, elegidos[:4], clave)


def cajas(n=420):
    movs, esp, megas = _movimientos(), _especies(), _megas()
    aprende = json.load(open(f'{R}/src/data/pokemon/all_learnables.json'))
    vistos, lista = set(), []
    for nombre, e in esp.items():
        if e['evoluciona'] or e['forma_rara'] or nombre in NO_ESPECIES or NO_FORMAS.search(nombre):
            continue
        firma = (tuple(e['st']), tuple(e['tipos']))
        if firma in vistos:                                   # formas solo de aspecto (Vivillon, Alcremie...)
            continue
        ap = aprende.get(nombre) or aprende.get(nombre.split('_')[0])
        if not ap:
            continue
        s = _set(nombre, e, movs, [m[5:] for m in ap], megas)
        if len([m for m in s[4] if m]) < 4:
            continue
        vistos.add(firma)
        lista.append((sum(e['st']) + (40 if s[1] in megas.values() else 0), s))
    lista.sort(key=lambda x: -x[0])
    return [s for _, s in lista[:n]]


if __name__ == '__main__':
    obj = objetos()
    print(len(obj), 'objetos;', sum(1 for o in obj if o[2]), 'solo PC')
    c = cajas()
    print(len(c), 'Pokémon en cajas')
    for s in c[:12] + c[200:206] + c[-6:]:
        print(s)
