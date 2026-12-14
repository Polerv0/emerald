#!/usr/bin/env python3
"""Pasa a nuestros .c/.h los textos oficiales en español de una base traducida de pokeemerald-expansion.

Uso: transferir_c.py RUTA_REPO_TRADUCIDO COMMIT_BASE_INGLES archivo...

Cada grupo de literales adyacentes ("a" "b") recibe una clave: (designador [X] = , campo .x = ,
variable declarada, n.º de aparición). Se sustituye nuestro grupo por el traducido solo si tiene la
misma clave y nuestro texto es idéntico al inglés original de upstream en COMMIT_BASE_INGLES.
"""
import os, re, subprocess, sys
from collections import defaultdict

JAPONES = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
DESIG = re.compile(r'\[\s*([A-Za-z_][A-Za-z0-9_]*)\s*\]\s*=')
FIELD = re.compile(r'\.([A-Za-z_][A-Za-z0-9_]*)\s*=')
DECL = re.compile(r'(?<![.\w])([A-Za-z_][A-Za-z0-9_]*)\s*(\[[^\]]*\]\s*)*=(?!=)')

def scan(text):
    """Lista de grupos: (clave, inicio, fin, contenido)."""
    i, n = 0, len(text)
    lits = []  # (start, end, content)
    while i < n:
        c = text[i]
        if text.startswith('//', i):
            j = text.find('\n', i); i = n if j < 0 else j
        elif text.startswith('/*', i):
            j = text.find('*/', i + 2); i = n if j < 0 else j + 2
        elif c == "'":
            j = i + 1
            while j < n and text[j] != "'":
                j += 2 if text[j] == '\\' else 1
            i = j + 1
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == '\\' else 1
            lits.append((i, j + 1, text[i + 1:j])); i = j + 1
        elif c == '#' and (i == 0 or text[i - 1] == '\n'):
            # directivas: saltar línea (con continuaciones) salvo #include (sus comillas no son texto)
            j = i
            while True:
                k = text.find('\n', j)
                if k < 0: k = n; break
                if text[k - 1] == '\\': j = k + 1; continue
                break
            i = k
        else:
            i += 1
    # agrupar literales adyacentes
    groups = []
    for s, e, c in lits:
        if groups:
            gs, ge, gc = groups[-1]
            between = text[ge:s]
            between = re.sub(r'//[^\n]*|/\*.*?\*/', '', between, flags=re.S)
            if between.strip() == '':
                groups[-1] = (gs, e, gc + [c]); continue
        groups.append((s, e, [c]))
    # claves
    out, seen = [], defaultdict(int)
    for s, e, cs in groups:
        before = text[max(0, s - 6000):s]
        d = list(DESIG.finditer(before)); f = list(FIELD.finditer(before)); v = list(DECL.finditer(before))
        pd = d[-1].start() if d else -1; pf = f[-1].start() if f else -1; pv = v[-1].start() if v else -1
        dk = d[-1].group(1) if d else ''
        fk = f[-1].group(1) if f and pf > pd else ''
        vk = v[-1].group(1) if v else ''
        if pv > pd and pv > pf:  # la declaración es lo más reciente
            dk, fk = '', ''
        key = (vk if not dk else '', dk, fk)
        idx = seen[key]; seen[key] += 1
        out.append((key + (idx,), s, e, ''.join(cs)))
    return out

def main():
    src, base, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    total = skipped = 0
    log = []
    for f in files:
        tp = os.path.join(src, f)
        if not os.path.exists(tp) or not os.path.exists(f):
            log.append(f'SIN ARCHIVO {f}'); continue
        try:
            en = subprocess.run(['git', '-C', src, 'show', f'{base}:{f}'], capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError:
            continue
        ours = open(f, encoding='utf-8').read()
        theirs = open(tp, encoding='utf-8').read()
        T = {k: (s, e, c) for k, s, e, c in scan(theirs)}
        E = {k: c for k, s, e, c in scan(en)}
        repl = []
        for k, s, e, c in scan(ours):
            if k not in T or k not in E:
                continue
            ts, te, tc = T[k]
            if tc == E[k]:
                continue
            if c != E[k]:
                skipped += 1; log.append(f'{f} {k}: nuestro={c[:50]!r} original={E[k][:50]!r}')
                continue
            if JAPONES.search(tc) or k[0] == 'BuildDateTime':
                continue
            repl.append((s, e, theirs[ts:te]))
        for s, e, new in sorted(repl, reverse=True):
            ours = ours[:s] + new + ours[e:]
        if repl:
            open(f, 'w', encoding='utf-8').write(ours)
        total += len(repl)
        print(f'{len(repl):5d} {f}')
    print(f'TOTAL traducidos: {total}; omitidos: {skipped}')
    open('/tmp/claude-0/s/074333293198/scratchpad/c_omitidos.txt', 'w').write('\n'.join(log))

if __name__ == '__main__':
    main()
