#!/usr/bin/env python3
"""Mensajes de combate que siguen en inglés porque la expansión cambió sus
marcadores ({B_DEF_NAME...} -> {B_SCR_NAME...}): se toma el texto de Esmeralda en
español (GVX) para la misma clave y se le ponen nuestros marcadores en orden.
Uso: combate_gvx.py RAIZ_GVX"""
import re, sys
NOMBRE = re.compile(r'\{B_(?:ATK|DEF|SCR|EFF|ACTIVE|OPPONENT_MON\d|PLAYER_MON\d|ATK_PARTNER|DEF_PARTNER)_NAME_WITH_PREFIX\d?\}|\{B_(?:ATK|DEF|SCR|EFF)_NAME\}')
INGLES = re.compile(r"\b(the|is|are|to|of|and|can't|don't|with|was|were|has|its|by|on|in|The|It|fainted|became|already|no longer|up|out)\b")

def textos(s):
    out = {}
    vars_ = {k: ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', v)) for k, v in re.findall(r'const u8 (\w+)\[\]\s*=\s*_\(((?:\s*"(?:[^"\\]|\\.)*")+)\s*\);', s)}
    out.update(vars_)
    for k, v in re.findall(r'\[(STRINGID_\w+)\]\s*=\s*COMPOUND_STRING\(((?:\s*"(?:[^"\\]|\\.)*")+)\s*\)', s):
        out[k] = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', v))
    for k, v in re.findall(r'\[(STRINGID_\w+)\]\s*=\s*(sText_\w+)', s):
        if v in vars_: out[k] = vars_[v]
    return out

def es_ingles(t):
    return bool(INGLES.search(re.sub(r'\{[^}]*\}', '', t))) and not re.search('[áéíóúñ¡¿]', t)

def main():
    g = textos(open(sys.argv[1] + '/src/battle_message.c', encoding='utf-8').read())
    import subprocess
    base = textos(subprocess.run(['git', '-C', sys.argv[1], 'show', '712e0877:src/battle_message.c'], capture_output=True, text=True).stdout)
    p = 'src/battle_message.c'; s = open(p, encoding='utf-8').read()
    hechos, pend = 0, []
    def adaptar(clave, ours):
        if clave not in g or es_ingles(g[clave]) or not re.search('[a-z]', g[clave]): return None
        es = g[clave]
        # marcadores por papel: inglés base (1.13) -> nuestro inglés, por posición
        if clave not in base: return None
        no, nb = NOMBRE.findall(ours), NOMBRE.findall(base[clave])
        if len(no) != len(nb) or len(set(nb)) != len(nb): return None
        mapa = dict(zip(nb, no))
        if any(x not in mapa for x in NOMBRE.findall(es)): return None
        es = NOMBRE.sub(lambda m: mapa[m.group(0)], es)
        otros_o = sorted(set(re.findall(r'\{[^}]*\}', ours)) - set(no))
        otros_e = sorted(set(re.findall(r'\{[^}]*\}', es)) - set(no))
        if otros_o != otros_e: return None
        # mismo final de caja que el nuestro
        fin = re.search(r'(\\p|\\n)*$', ours).group(0)
        es = re.sub(r'(\\p|\\n)*$', '', es) + fin
        return es
    def rep_compound(m):
        nonlocal hechos
        clave, cuerpo = m.group(1), m.group(2)
        ours = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', cuerpo))
        if not es_ingles(ours): return m.group(0)
        es = adaptar(clave, ours)
        if es is None: pend.append(clave); return m.group(0)
        hechos += 1
        return f'[{clave}] = COMPOUND_STRING("{es}")'
    s = re.sub(r'\[(STRINGID_\w+)\]\s*=\s*COMPOUND_STRING\(((?:\s*"(?:[^"\\]|\\.)*")+)\s*\)', rep_compound, s)
    def rep_var(m):
        nonlocal hechos
        pre, clave, cuerpo = m.group(1), m.group(2), m.group(3)
        ours = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', cuerpo))
        if not es_ingles(ours): return m.group(0)
        es = adaptar(clave, ours)
        if es is None: pend.append(clave); return m.group(0)
        hechos += 1
        return f'{pre}"{es}");'
    s = re.sub(r'((?:static )?const u8 (\w+)\[\]\s*=\s*_\()((?:\s*"(?:[^"\\]|\\.)*")+)\s*\);', rep_var, s)
    open(p, 'w', encoding='utf-8').write(s)
    print('adaptados', hechos, 'pendientes', len(pend))
    open('/tmp/claude-0/s/074333293198/scratchpad/bm_pend.txt', 'w').write('\n'.join(pend))
main()
