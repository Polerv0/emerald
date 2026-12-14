#!/usr/bin/env python3
"""Reescribe los equipos de tools/equipos/teams.py en src/data/trainers.party.
Guarda los bloques originales en originals.json (la primera vez) para que sea idempotente."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from teams import TEAMS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PARTY = os.path.join(ROOT, 'src/data/trainers.party')
ORIG = os.path.join(os.path.dirname(__file__), 'originals.json')

text = open(PARTY, encoding='utf-8').read()
hdr = re.compile(r'^=== (\S+) ===$', re.M)
heads = [(m.group(1), m.start()) for m in hdr.finditer(text)]
bounds = {name: (s, heads[i + 1][1] if i + 1 < len(heads) else len(text)) for i, (name, s) in enumerate(heads)}

if os.path.exists(ORIG):
    originals = json.load(open(ORIG, encoding='utf-8'))
else:
    originals = {t: text[slice(*bounds[t])] for t in TEAMS}
    json.dump(originals, open(ORIG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def build(tid, ai, mons, header=None):
    orig = originals[tid]
    head, _, body = orig.partition('\n\n')
    for k, v in (header or {}).items():
        head = re.sub(r'^%s: .*$' % re.escape(k), f'{k}: {v}', head, flags=re.M)
    if ai:
        head = re.sub(r'^AI: .*$', 'AI: ' + ai, head, flags=re.M)
    ivs = re.findall(r'^IVs: .*$', body, re.M)
    origcount = len(re.findall(r'^Level: ', body, re.M))
    assert origcount == len(mons), f'{tid}: {origcount} vs {len(mons)}'
    out = [head, '']
    for i, m in enumerate(mons):
        sp, lv, ab, nat, item, moves = m[:6]
        extra = m[6] if len(m) > 6 else {}
        lvorig = re.findall(r'^Level: (\d+)', body, re.M)[i]
        assert int(lvorig) == lv, f'{tid} #{i}: nivel {lv} != {lvorig}'
        out.append(sp + (f' @ {item}' if item else ''))
        out.append(f'Level: {lv}')
        out.append(f'Ability: {ab}')
        out.append(f'Nature: {nat}')
        if i < len(ivs):
            out.append(ivs[i])
        for k, v in extra.items():
            out.append(f'{k}: {v}')
        out += ['- ' + mv for mv in moves]
        out.append('')
    return '\n'.join(out) + '\n'

for tid in sorted(TEAMS, key=lambda t: -bounds[t][0]):
    s, e = bounds[tid]
    text = text[:s] + build(tid, *TEAMS[tid]) + text[e:]
open(PARTY, 'w', encoding='utf-8').write(text)
print('equipos reescritos:', len(TEAMS))
