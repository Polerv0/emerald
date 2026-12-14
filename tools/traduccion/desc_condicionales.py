#!/usr/bin/env python3
"""Descripciones con ramas #if (o mezcla de español e inglés): sustituye el bloque
.description entero por el de GVX para la misma constante, si GVX tiene las mismas
directivas de preprocesador. Uso: desc_condicionales.py fichero.h PREFIJO"""
import re, sys
sys.path.insert(0, 'tools/traduccion')
from descripciones import es_ingles as _es_ingles1
_ES = re.compile(r"[áéíóúñ¡¿]|\b(de|el|la|que|se|su|un|una|es|al|del|y|en|los|las|con|por|para|tipo|sube|baja|ataque|rival|turnos?|si|le|lo|mucho|cura|veces|puede|permite|evita|inmune|invoca|copia|potencia|pasa|debilita|anula|reduce|aumenta|otorga|restaura|convierte|funciona|hermosa|ataques)\b", re.I)

def es_ingles(t):
    """Inglés si tiene palabras clave inglesas, o al menos dos palabras y ningún rastro de español."""
    t = re.sub(r'Pok[ée]', 'Poke', t)
    if re.search(r'[áéíóúñ¡¿]', t): return False
    return _es_ingles1(t) or (len(re.findall(r'[A-Za-z]{3,}', t)) >= 2 and not _ES.search(t))
GVX = '/home/user/goldervx/pokeemerald-gvx/'

def bloques(s, pref):
    out = {}
    for m in re.finditer(r'\[(%s\w+)\]\s*=\s*\{' % pref, s):
        i = s.find('.description = COMPOUND_STRING(', m.end())
        sig = re.compile(r'\n    \[%s\w+\]\s*=' % pref).search(s, m.end())
        if i < 0 or (sig and i > sig.start()): continue
        lines = s[i:].split('\n'); depth = 0; cerrado = False; n = 0
        for j, l in enumerate(lines):
            t = l.strip()
            if t.startswith('#if'): depth += 1
            elif t.startswith('#endif'): depth -= 1
            t = re.sub(r"\s*//.*$", "", t)
            if t.endswith("),") or t.endswith(")"): cerrado = True
            if cerrado and depth == 0 and (t.startswith('#endif') or t.endswith('),')):
                n = j; break
        txt = '\n'.join(lines[:n + 1])
        out[m.group(1)] = (i, i + len(txt), txt)
    return out

f, pref = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8').read()
g = bloques(open(GVX + f, encoding='utf-8').read(), pref)
o = bloques(s, pref)
dirs = lambda t: [l.strip() for l in t.split('\n') if l.strip().startswith('#')]
hecho, sin = [], []
for k, (a, b, t) in sorted(o.items(), key=lambda x: -x[1][0]):
    lits = re.findall(r'"((?:[^"\\]|\\.)*)"', t)
    if not any(es_ingles(x.replace('\\n', ' ')) for x in lits): continue
    if k in g and dirs(g[k][2]) == dirs(t) and not any(es_ingles(x.replace('\\n', ' ')) for x in re.findall(r'"((?:[^"\\]|\\.)*)"', g[k][2])):
        s = s[:a] + g[k][2] + s[b:]; hecho.append(k)
    else:
        sin.append(k)
open(f, 'w', encoding='utf-8').write(s)
print(len(hecho), 'sustituidas'); print('pendientes:', len(sin), sin)
