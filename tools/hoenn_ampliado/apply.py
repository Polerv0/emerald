#!/usr/bin/env python3
"""Aplica tools/hoenn_ampliado/additions.py sobre src/data/wild_encounters.json.
Idempotente: parte siempre de la copia original guardada en wild_encounters.base.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, HERE)
from additions import ADDITIONS

BASE = os.path.join(HERE, 'wild_encounters.base.json')
OUT = os.path.join(ROOT, 'src/data/wild_encounters.json')
if not os.path.exists(BASE):
    import shutil; shutil.copy(OUT, BASE)
data = json.load(open(BASE))
group = data['wild_encounter_groups'][0]
rates = {f['type']: f['encounter_rates'] for f in group['fields']}
fish_groups = [f for f in group['fields'] if f['type'] == 'fishing_mons'][0]['groups']

species_h = open(os.path.join(ROOT, 'include/constants/species.h')).read()
known = set(re.findall(r'\bSPECIES_([A-Z0-9_]+)\b', species_h))

def place(mons, slot_ids, slot_rates, additions, where, max_rate=5):
    for raw in additions:
        rare = raw.startswith('!')
        sp = 'SPECIES_' + raw.lstrip('!')
        if raw.lstrip('!') not in known:
            sys.exit(f'{where}: especie desconocida {sp}')
        if any(m['species'] == sp for m in mons):
            continue
        # huecos reemplazables: su especie aparece en otro hueco de la tabla
        cands = [i for i in slot_ids if slot_rates[i] <= max_rate
                 and sum(1 for m in mons if m['species'] == mons[i]['species']) > 1
                 and not mons[i].get('_new')]
        if not cands:
            print(f'  AVISO {where}: sin hueco libre para {sp}', file=sys.stderr)
            continue
        cands.sort(key=lambda i: (slot_rates[i], -i), reverse=not rare)
        i = cands[0]
        mons[i] = {'min_level': mons[i]['min_level'], 'max_level': mons[i]['max_level'],
                   'species': sp, '_new': True}

done = set()
for e in group['encounters']:
    key = e['map'][4:]
    if key not in ADDITIONS:
        continue
    done.add(key)
    before = {t: {m['species'] for m in e[t]['mons']} for t in e if t.endswith('_mons')}
    add = ADDITIONS[key]
    if 'land' in add and 'land_mons' in e:
        place(e['land_mons']['mons'], range(len(rates['land_mons'])), rates['land_mons'], add['land'], key + '/land')
    if 'water' in add and 'water_mons' in e:
        place(e['water_mons']['mons'], range(len(rates['water_mons'])), rates['water_mons'], add['water'], key + '/water')
    if 'rock' in add and 'rock_smash_mons' in e:
        place(e['rock_smash_mons']['mons'], range(len(rates['rock_smash_mons'])), rates['rock_smash_mons'], add['rock'], key + '/rock')
    if 'fishing_mons' in e:
        for rod in ('old_rod', 'good_rod', 'super_rod'):
            if rod in add:
                ids = fish_groups[rod]
                top = max(rates['fishing_mons'][i] for i in ids)
                place(e['fishing_mons']['mons'], ids, rates['fishing_mons'], add[rod], f'{key}/{rod}', max_rate=top - 1)
    for t, sps in before.items():
        after = {m['species'] for m in e[t]['mons']}
        lost = sps - after
        if lost:
            sys.exit(f'ERROR {key}/{t}: se perderían {lost}')
    for t in before:
        for m in e[t]['mons']:
            m.pop('_new', None)

missing = set(ADDITIONS) - done
if missing:
    sys.exit(f'Mapas sin tabla de encuentros: {sorted(missing)}')
with open(OUT, 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write('\n')
print('wild_encounters.json actualizado')
