#!/usr/bin/env python3
"""Pasa a nuestros .inc los textos oficiales en español de una base traducida de pokeemerald-expansion.

Uso: transferir_inc.py RUTA_REPO_TRADUCIDO COMMIT_BASE_INGLES [archivos...]

Para cada etiqueta de texto (Etiqueta: seguida de líneas .string) se sustituye nuestro bloque por el
traducido solo si nuestro bloque es idéntico al inglés original de upstream en COMMIT_BASE_INGLES
(así no se pisan textos que hayamos cambiado nosotros ni los que upstream haya reescrito después).
"""
import os, re, subprocess, sys, glob

LABEL = re.compile(r'^([A-Za-z0-9_]+)::?\s*(@.*)?$')
STR = re.compile(r'^\s*\.string\s+"')

def blocks(lines):
    """{etiqueta: (inicio, fin)} de los bloques de texto (líneas .string tras una etiqueta)."""
    out, i = {}, 0
    while i < len(lines):
        m = LABEL.match(lines[i].rstrip('\n'))
        if m:
            j = i + 1
            while j < len(lines) and STR.match(lines[j]):
                j += 1
            if j > i + 1:
                out[m.group(1)] = (i + 1, j)
            i = max(j, i + 1)
        else:
            i += 1
    return out

def norm(ls):
    return [l.strip() for l in ls]

def main():
    src, base = sys.argv[1], sys.argv[2]
    files = sys.argv[3:]
    tot_ok = tot_skip = 0
    skipped = []
    for f in files:
        theirs_p = os.path.join(src, f)
        if not os.path.exists(theirs_p):
            continue
        try:
            en = subprocess.run(['git', '-C', src, 'show', f'{base}:{f}'], capture_output=True, text=True, check=True).stdout.splitlines(True)
        except subprocess.CalledProcessError:
            continue
        ours = open(f, encoding='utf-8').read().splitlines(True)
        theirs = open(theirs_p, encoding='utf-8').read().splitlines(True)
        bo, bt, be = blocks(ours), blocks(theirs), blocks(en)
        repl = []
        for lab, (a, b) in bo.items():
            if lab not in bt or lab not in be:
                continue
            ta, tb = bt[lab]; ea, eb = be[lab]
            if norm(theirs[ta:tb]) == norm(en[ea:eb]):
                continue  # no traducido
            if norm(ours[a:b]) != norm(en[ea:eb]):
                tot_skip += 1; skipped.append(f'{f}:{lab}')
                continue
            repl.append((a, b, theirs[ta:tb]))
        for a, b, new in sorted(repl, reverse=True):
            ours[a:b] = new
        if repl:
            open(f, 'w', encoding='utf-8').write(''.join(ours))
        tot_ok += len(repl)
    print(f'bloques traducidos: {tot_ok}; omitidos (nuestro texto distinto del original): {tot_skip}')
    with open('/tmp/claude-0/s/074333293198/scratchpad/inc_omitidos.txt', 'w') as fh:
        fh.write('\n'.join(skipped))

if __name__ == '__main__':
    main()
