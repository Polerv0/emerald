#!/usr/bin/env python3
"""Traduce las descripciones (.description) de movimientos, objetos o habilidades
que siguen en inglés.

1) Si Pokeemerald-GVX (Esmeralda en español) tiene la descripción en español de
   la misma constante, se usa tal cual (texto oficial de Esmeralda).
2) Si no, se toma el texto oficial en español de PokeAPI (idioma 7), probando
   las versiones en orden de preferencia y usando el primero que quepa en el
   cuadro (líneas x ancho).

Uso: descripciones.py {movimientos|objetos|habilidades} RAIZ_GVX DIR_CSV_POKEAPI [--informe f]
"""
import csv, re, sys, unicodedata

TIPOS = {
    #            fichero,              prefijo,    csv texto,                 columna id,  csv ids,          lineas, ancho
    'movimientos': ('src/data/moves_info.h', 'MOVE_', 'move_flavor_text', 'move_id', 'moves', 2, 29),
    'objetos': ('src/data/items.h', 'ITEM_', 'item_flavor_text', 'item_id', 'items', 3, 20),
    'habilidades': ('src/data/abilities.h', 'ABILITY_', 'ability_flavor_text', 'ability_id', 'abilities', 1, 28),
}
# Preferencia de versiones (version_group_id): 3.ª gen primero (hechos para este cuadro), luego 4.ª, 5.ª...
PREFERENCIA = [6, 5, 7, 12, 13, 8, 9, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 30, 31, 32]

INGLES = re.compile(r"\b(the|The|user|target|foe|its|It|and|of|to|with|that|may|is|Raises|Lowers|Boosts|Prevents|Restores|An?|Pokémon's|can|be|for|from|when)\b")

def es_ingles(t):
    return bool(INGLES.search(t)) and not re.search(r'[áéíóúñ¡¿]', t)

def caracteres_charmap():
    ok = {' '}
    for l in open('charmap.txt', encoding='utf-8'):
        m = re.match(r"^'(.)'\s*=", l)
        if m: ok.add(m.group(1))
    return ok
OK = caracteres_charmap()

def limpiar(t):
    t = t.replace('­', '').replace('\x0c', ' ').replace('\n', ' ')
    t = re.sub(r'\s+', ' ', t).strip()
    n = [0]
    def q(_):
        n[0] += 1; return '“' if n[0] % 2 else '”'
    t = re.sub('"', q, t).replace("'", '’').replace('«', '“').replace('»', '”')
    return t

def envolver(t, ancho):
    lineas, actual = [], ''
    for p in t.split(' '):
        if not actual: actual = p
        elif len(actual) + 1 + len(p) <= ancho: actual += ' ' + p
        else: lineas.append(actual); actual = p
    if actual: lineas.append(actual)
    return lineas

def bloques(s, prefijo):
    return list(re.finditer(r'\[(' + prefijo + r'\w+)\]\s*=\s*\{(.*?)\n    \},', s, re.S))

RE_DESC = re.compile(r'(\.description = COMPOUND_STRING\()(\s*(?:"(?:[^"\\]|\\.)*"\s*)+)\)')

def texto(cuerpo):
    return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', cuerpo))

def main():
    tipo, gvx, api = sys.argv[1], sys.argv[2], sys.argv[3]
    fich, pref, ftxt, col, fids, maxl, ancho = TIPOS[tipo]
    # GVX
    sg = open(f'{gvx}/{fich}', encoding='utf-8').read()
    gvx_es = {}
    for b in bloques(sg, pref):
        d = RE_DESC.search(b.group(2))
        if d:
            t = texto(d.group(2))
            if not es_ingles(t) and re.search(r'[a-z]', t):
                gvx_es[b.group(1)] = d.group(2)
    # PokeAPI
    ids = {r['identifier'].replace('-', '_').upper(): r['id'] for r in csv.DictReader(open(f'{api}/{fids}.csv', encoding='utf-8'))}
    api_es = {}
    for r in csv.DictReader(open(f'{api}/{ftxt}.csv', encoding='utf-8')):
        if r['language_id'] == '7':
            api_es.setdefault(r[col], {})[int(r['version_group_id'])] = limpiar(r['flavor_text'])
    s = open(fich, encoding='utf-8').read()
    informe, n_gvx, n_api = [], 0, 0
    out, pos = [], 0
    for b in bloques(s, pref):
        const = b.group(1)
        d = RE_DESC.search(b.group(2))
        if not d: continue
        actual = texto(d.group(2))
        if not es_ingles(actual): continue
        nuevo = None
        if const in gvx_es:
            nuevo = gvx_es[const]; n_gvx += 1
        else:
            iden = const[len(pref):]
            vs = api_es.get(ids.get(iden), {})
            orden = [v for v in PREFERENCIA if v in vs] + sorted(set(vs) - set(PREFERENCIA))
            for v in orden:
                t = vs[v]
                if set(t) - OK: continue
                ls = envolver(t, ancho)
                if len(ls) <= maxl and all(len(l) <= ancho for l in ls):
                    sang = re.search(r'\n(\s*)"', d.group(2))
                    if len(ls) == 1 and not sang:
                        nuevo = f'"{ls[0]}"'
                    else:
                        sg_ = sang.group(1) if sang else ' ' * 12
                        nuevo = '\n' + '\n'.join(f'{sg_}"{l}\\n"' if i < len(ls) - 1 else f'{sg_}"{l}"' for i, l in enumerate(ls))
                    n_api += 1
                    break
            if not nuevo:
                informe.append(f'{const}\t{actual}\t' + ' || '.join(f'{v}:{vs[v]}' for v in orden[:3]))
                continue
        ini = b.start(2) + d.start(2); fin = b.start(2) + d.end(2)
        out.append(s[pos:ini]); out.append(nuevo); pos = fin
    out.append(s[pos:])
    open(fich, 'w', encoding='utf-8').write(''.join(out))
    print(f'{tipo}: GVX {n_gvx}, PokeAPI {n_api}, pendientes {len(informe)}')
    if '--informe' in sys.argv:
        open(sys.argv[sys.argv.index('--informe') + 1], 'w', encoding='utf-8').write('\n'.join(informe) + '\n')

if __name__ == "__main__":
    main()
