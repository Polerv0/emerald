#!/usr/bin/env python3
"""Reordena alfabéticamente el Chat fácil según los textos en español.

- Regenera src/data/easy_chat/easy_chat_words_by_letter.h (búsqueda por letra).
- Recalcula .alphabeticalOrder de cada grupo de palabras (modo por grupos).
- Reordena las listas de movimientos (move_1, move_2) por su nombre en español.
Orden español: sin distinguir tildes, la Ñ después de la N; los signos ¡ ¿ iniciales
no cuentan. Uso: python3 tools/traduccion/chat_facil_orden.py (desde la raíz).
"""
import re, glob, unicodedata

D = 'src/data/easy_chat/'

def clave(t):
    t = re.sub(r'\{[^}]*\}', '', t).upper().replace('POKé', 'POKE').replace('É', 'E')
    t = t.lstrip('¡¿\'"')
    out = []
    for ch in t:
        if ch == 'Ñ':
            out.append('N\x7f')
            continue
        d = unicodedata.normalize('NFD', ch)
        out.append(''.join(c for c in d if unicodedata.category(c) != 'Mn'))
    return ''.join(out)

def letra(t):
    k = clave(t)
    return k[0] if k and 'A' <= k[0] <= 'Z' else None

# --- textos ---
species = {}
for f in glob.glob('src/data/pokemon/species_info/*.h'):
    cur = None
    for l in open(f, encoding='utf-8'):
        m = re.match(r'    \[(SPECIES_\w+)\] =', l)
        if m: cur = m.group(1)
        m = re.search(r'\.speciesName\s*=\s*_\("([^"]*)"\)', l)
        if m and cur and cur not in species: species[cur] = m.group(1)
moves = {}
cur = None
for l in open('src/data/moves_info.h', encoding='utf-8'):
    m = re.match(r'\s*\[(MOVE_\w+)\]\s*=', l)
    if m: cur = m.group(1)
    m = re.search(r'\.name\s*=\s*(?:COMPOUND_STRING|_)\("([^"]*)"\)', l)
    if m and cur and cur not in moves: moves[cur] = m.group(1)

words = {}       # EC_WORD_X -> texto
groupfiles = {}  # fichero -> lista de (EC_WORD_X, texto) en orden de índice
for f in sorted(glob.glob(D + 'easy_chat_group_*.h')):
    s = open(f, encoding='utf-8').read()
    vars_ = dict(re.findall(r'const u8 (\w+)\[\] = _\("([^"]*)"\);', s))
    ents = re.findall(r'\[EC_INDEX\((EC_WORD_\w+)\)\]\s*=\s*\{\s*\.text\s*=\s*(?:COMPOUND_STRING\("([^"]*)"\)|(\w+))', s)
    if not ents: continue
    lst = []
    for w, lit, var in ents:
        t = lit if lit or not var else vars_[var]
        words[w] = t; lst.append((w, t))
    groupfiles[f] = lst

def texto(tok):
    m = re.match(r'EC_POKEMON(?:_NATIONAL)?\((\w+)\)', tok)
    if m:
        k = 'SPECIES_' + m.group(1)
        if k in species: return species[k]
        alt = sorted(x for x in species if x.startswith(k + '_'))
        if not alt: return m.group(1).replace('_', ' ').title()
        return species[alt[0]]
    m = re.match(r'EC_MOVE2?\((\w+)\)', tok)
    if m: return moves['MOVE_' + m.group(1)]
    return words[tok]

# --- 1. por letra ---
f = D + 'easy_chat_words_by_letter.h'
s = open(f, encoding='utf-8').read()
entradas = []  # (lista de tokens, doble)
for blk in re.findall(r'gEasyChatWordsByLetter_(?:Others|[A-Z])\[\] = \{(.*?)\};', s, re.S):
    toks = re.findall(r'DOUBLE_SPECIES_NAME|EC_\w+\(\w+\)|EC_WORD_\w+', blk)
    i = 0
    while i < len(toks):
        if toks[i] == 'DOUBLE_SPECIES_NAME':
            entradas.append(([toks[i+1], toks[i+2]], True)); i += 3
        else:
            entradas.append(([toks[i]], False)); i += 1
grupos = {L: [] for L in ['Others'] + [chr(c) for c in range(65, 91)]}
for toks, doble in entradas:
    t = texto(toks[0])
    grupos[letra(t) or 'Others'].append((clave(t), t, toks, doble))
def cuerpo(L):
    out = []
    for k, t, toks, doble in sorted(grupos[L], key=lambda x: (x[0], x[1])):
        if doble: out.append('    DOUBLE_SPECIES_NAME')
        out += ['    %s,' % x for x in toks]
    return '\n'.join(out)
for L in grupos:
    s = re.sub(r'(gEasyChatWordsByLetter_%s\[\] = \{\n).*?(\n\};)' % L,
               lambda m: m.group(1) + cuerpo(L) + m.group(2), s, flags=re.S)
open(f, 'w', encoding='utf-8').write(s)
print('por letra:', {L: len(v) for L, v in grupos.items()})

# --- 2. orden dentro de cada grupo ---
for f, lst in groupfiles.items():
    orden = [w for w, t in sorted(lst, key=lambda x: (clave(x[1]), x[1]))]
    s = open(f, encoding='utf-8').read()
    it = iter(orden)
    s, n = re.subn(r'(\.alphabeticalOrder\s*=\s*EC_INDEX\()EC_WORD_\w+(\))',
                   lambda m: m.group(1) + next(it) + m.group(2), s)
    assert n == len(lst), (f, n, len(lst))
    open(f, 'w', encoding='utf-8').write(s)

# --- 3. listas de movimientos ---
for f in [D + 'easy_chat_group_move_1.h', D + 'easy_chat_group_move_2.h']:
    s = open(f, encoding='utf-8').read()
    m = re.search(r'(\[\] = \{\n)(.*?)(\n\};)', s, re.S)
    ms = re.findall(r'MOVE_\w+', m.group(2))
    ms.sort(key=lambda x: (clave(moves[x]), moves[x]))
    s = s[:m.start(2)] + '\n'.join('    %s,' % x for x in ms) + s[m.end(2):]
    open(f, 'w', encoding='utf-8').write(s)
print('grupos:', len(groupfiles))
