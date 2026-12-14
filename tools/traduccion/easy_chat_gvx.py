#!/usr/bin/env python3
"""Palabras del Chat fácil: copia el texto oficial español de GVX emparejando
por constante EC_WORD_* (en la versión española cada casilla tiene su propia
palabra, no siempre una traducción literal de la inglesa)."""
import re, glob, os
G = '/home/user/goldervx/pokeemerald-gvx/src/data/easy_chat/'
es = {}
for f in glob.glob(G + '*.h'):
    s = open(f, encoding='utf-8').read()
    lab = dict(re.findall(r'const u8 (gEasyChatWord_\w+)\[\] = _\("((?:[^"\\]|\\.)*)"\)', s))
    for ec, ref in re.findall(r'\[EC_INDEX\((EC_WORD_\w+)\)\]\s*=\s*\{\s*\.text = (\w+)', s):
        if ref in lab: es[ec] = lab[ref]
    for ec, txt in re.findall(r'\[EC_INDEX\((EC_WORD_\w+)\)\]\s*=\s*\{\s*\.text = COMPOUND_STRING\("((?:[^"\\]|\\.)*)"\)', s):
        es[ec] = txt
total = 0
for f in sorted(glob.glob('src/data/easy_chat/easy_chat_group_*.h')):
    s = open(f, encoding='utf-8').read(); n = 0
    def rep(m):
        global n
        ec = m.group(1)
        if ec in es and es[ec] != m.group(3):
            n += 1; return m.group(0).replace(m.group(2), 'COMPOUND_STRING("%s")' % es[ec])
        return m.group(0)
    s2 = re.sub(r'\[EC_INDEX\((EC_WORD_\w+)\)\]\s*=\s*\{\s*\.text = (COMPOUND_STRING\("((?:[^"\\]|\\.)*)"\))', rep, s)
    if n: open(f, 'w', encoding='utf-8').write(s2); print(f, n); total += n
print('total', total, 'diccionario', len(es))
