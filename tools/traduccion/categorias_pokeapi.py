#!/usr/bin/env python3
"""Traduce las categorías de especie (categoryName) que siguen en inglés con el
"genus" oficial en español de PokeAPI (pokemon_species_names.csv, idioma 7).
Uso: categorias_pokeapi.py DIR_CSV_POKEAPI"""
import csv, glob, re, sys
d = sys.argv[1]
sp_id = {r['identifier'].replace('-', '_').upper(): r['id'] for r in csv.DictReader(open(f'{d}/pokemon_species.csv', encoding='utf-8'))}
en, es = {}, {}
for r in csv.DictReader(open(f'{d}/pokemon_species_names.csv', encoding='utf-8')):
    if r['local_language_id'] == '9': en[r['pokemon_species_id']] = re.sub(r'\s*Pokémon$', '', r['genus'])
    if r['local_language_id'] == '7': es[r['pokemon_species_id']] = re.sub(r'^Pokémon\s*', '', r['genus'])
por_en = {}
for k in en:
    if k in es: por_en.setdefault(en[k], set()).add(es[k])
largos, sin = [], []
n = 0
for f in sorted(glob.glob('src/data/pokemon/species_info/gen_*_families.h')):
    s = open(f, encoding='utf-8').read()
    ini = [m.start() for m in re.finditer(r'\[SPECIES_\w+\]\s*=\s*\{', s)]
    def rep(m):
        global n
        cat = m.group(1)
        i = max([x for x in ini if x <= m.start()], default=0)
        nd = re.search(r'\.natDexNum\s*=\s*NATIONAL_DEX_(\w+)', s[i:])
        sid = sp_id.get(nd.group(1)) if nd else None
        if sid and en.get(sid) == cat and sid in es:
            nuevo = es[sid]
        elif len(por_en.get(cat, ())) == 1:
            nuevo = next(iter(por_en[cat]))
        else:
            if cat in por_en or re.search(r'[a-z]', cat) and cat not in {v for vs in por_en.values() for v in vs}:
                sin.append(cat)
            return m.group(0)
        if len(nuevo) > 12:
            largos.append(nuevo); return m.group(0)
        n += 1
        return f'categoryName = _("{nuevo}")'
    s = re.sub(r'categoryName = _\("([^"]*)"\)', rep, s)
    open(f, 'w', encoding='utf-8').write(s)
print('traducidas', n)
print('demasiado largas (>12):', sorted(set(largos)))
print('sin equivalente:', sorted(set(sin)))
