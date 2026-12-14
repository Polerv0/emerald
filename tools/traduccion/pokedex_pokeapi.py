#!/usr/bin/env python3
"""Traduce las entradas de Pokédex que siguen en inglés con los textos oficiales
en español de PokeAPI (data/v2/csv, idioma 7 = es).

Para cada entrada inglesa busca, entre las versiones de esa especie, el texto
inglés más parecido y usa el texto español de esa misma versión. Si no cabe en
4 líneas, prueba con las demás versiones (de la más reciente a la más antigua).

Uso: pokedex_pokeapi.py DIR_CSV_POKEAPI [--informe fichero]
"""
import csv, glob, re, sys, unicodedata

ES, EN = '7', '9'
MAX_LINEAS, ANCHO = 4, 40

def limpiar(t):
    t = t.replace('­', '').replace('\x0c', ' ').replace('\n', ' ')
    t = t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', t).strip()

def palabras(t):
    t = unicodedata.normalize('NFKD', t.lower())
    return set(re.findall(r'[a-z]+', t))

def envolver(t, ancho=ANCHO):
    lineas, actual = [], ''
    for p in t.split(' '):
        if not actual:
            actual = p
        elif len(actual) + 1 + len(p) <= ancho:
            actual += ' ' + p
        else:
            lineas.append(actual); actual = p
    if actual:
        lineas.append(actual)
    return lineas

def caracteres_charmap():
    ok = {' '}
    for l in open('charmap.txt', encoding='utf-8'):
        m = re.match(r"^'(.)'\s*=", l)
        if m: ok.add(m.group(1))
    return ok

CARACTERES_OK = caracteres_charmap()

def a_juego(t):
    # comillas rectas -> tipográficas, alternando apertura y cierre
    n = [0]
    def q(_):
        n[0] += 1; return '“' if n[0] % 2 else '”'
    return re.sub('"', q, t).replace("'", '’')

def main():
    d = sys.argv[1]
    especies = {}
    for r in csv.DictReader(open(f'{d}/pokemon_species.csv', encoding='utf-8')):
        especies[r['identifier'].replace('-', '_').upper()] = r['id']
    textos = {}
    for r in csv.DictReader(open(f'{d}/pokemon_species_flavor_text.csv', encoding='utf-8')):
        if r['language_id'] in (ES, EN):
            textos.setdefault(r['species_id'], {}).setdefault(r['version_id'], {})[r['language_id']] = limpiar(r['flavor_text'])

    raros = {'NIDORAN_F': 'NIDORAN_F', 'NIDORAN_M': 'NIDORAN_M', 'MR_MIME': 'MR_MIME', 'MIME_JR': 'MIME_JR',
             'FARFETCHD': 'FARFETCHD', 'SIRFETCHD': 'SIRFETCHD', 'TYPE_NULL': 'TYPE_NULL', 'HO_OH': 'HO_OH',
             'PORYGON_Z': 'PORYGON_Z', 'JANGMO_O': 'JANGMO_O', 'HAKAMO_O': 'HAKAMO_O', 'KOMMO_O': 'KOMMO_O',
             'MR_RIME': 'MR_RIME', 'FLABEBE': 'FLABEBE'}
    informe = []
    hechos = 0
    for f in sorted(glob.glob('src/data/pokemon/species_info/gen_*_families.h')):
        s = open(f, encoding='utf-8').read()
        out, pos = [], 0
        for m in re.finditer(r'\[(SPECIES_\w+)\]\s*=\s*\{', s):
            pass
        bloques = [(m.start(), m.group(1)) for m in re.finditer(r'\[(SPECIES_\w+)\]\s*=\s*\{', s)]
        def especie_en(i):
            act = None
            for st, sp in bloques:
                if st > i: break
                act = sp
            return act
        def natdex_en(i):
            # .natDexNum del bloque de especie que contiene la posición i
            ini = max([st for st, _ in bloques if st <= i], default=0)
            m = re.search(r'\.natDexNum\s*=\s*NATIONAL_DEX_(\w+)', s[ini:])
            return m.group(1) if m else None
        def rep(m):
            nonlocal hechos
            cuerpo = m.group(2)
            lineas = re.findall(r'"((?:[^"\\]|\\.)*)"', cuerpo)
            en = limpiar(' '.join(l.replace('\\n', ' ') for l in lineas))
            if not re.search(r"\b(the|its|it|and|of|to|is|The|It)\b", en):
                return m.group(0)
            nd = natdex_en(m.start())
            sp = especie_en(m.start())
            sid = especies.get(raros.get(nd, nd))
            if not sid or sid not in textos:
                informe.append(f'{sp}: sin especie en PokeAPI ({nd})'); return m.group(0)
            ws = palabras(en)
            cands = []
            for v, t in textos[sid].items():
                if EN in t and ES in t:
                    we = palabras(t[EN]); sim = len(ws & we) / max(1, len(ws | we))
                    cands.append((sim, int(v), t[ES]))
            if not cands:
                informe.append(f'{sp}: sin texto español'); return m.group(0)
            cands.sort(key=lambda c: (-c[0], -c[1]))
            mejor_sim = cands[0][0]
            if mejor_sim < 0.5:
                informe.append(f'{sp}: entrada propia sin texto oficial equivalente (sim {mejor_sim:.2f})'); return m.group(0)
            orden = [cands[0]] + sorted(cands[1:], key=lambda c: -c[1])
            elegido = None
            for sim, v, tes in orden:
                tes = a_juego(tes)
                if set(tes) - CARACTERES_OK:
                    continue
                ls = envolver(tes)
                if len(ls) <= MAX_LINEAS:
                    elegido = (sim, v, ls); break
            if not elegido:
                informe.append(f'{sp}: no cabe en {MAX_LINEAS} líneas'); return m.group(0)
            sim, v, ls = elegido
            if mejor_sim < 0.5:
                informe.append(f'{sp}: entrada propia sin equivalente (sim {mejor_sim:.2f}); se usa la de la especie (versión {v})')
            sang = re.search(r'\n(\s*)"', cuerpo).group(1)
            nuevo = '\n'.join(f'{sang}"{l}\\n"' if i < len(ls) - 1 else f'{sang}"{l}"' for i, l in enumerate(ls))
            hechos += 1
            return m.group(1) + '\n' + nuevo + ')'
        s2 = re.sub(r'(\.description = COMPOUND_STRING\()(\s*(?:"(?:[^"\\]|\\.)*"\s*)+)\)', rep, s)
        open(f, 'w', encoding='utf-8').write(s2)
    print('traducidas', hechos)
    if '--informe' in sys.argv:
        open(sys.argv[sys.argv.index('--informe') + 1], 'w').write('\n'.join(informe) + '\n')
    print('avisos', len(informe))

main()
