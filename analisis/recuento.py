"""Word count (resultados/protocolo.md). Use: python3 -I analisis/recuento.py . v2
(a) strict: every group in Cyphersolver's key.tsv as published, none doubtful, letters = the word.
(b) also with the published rule of the key (zuniga1575/NOTES.md: the sign gives the consonant, the mark the vowel; a stroke across adds r,
    a stroke below adds l; two dots make a null), three values of the Paris table (i, go, o.) and 1x = V.m., proposed from lines 01-18."""
import sys, re, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'analisis'))
import aplicar
R = aplicar.R; VER = aplicar.VER
REGLA = {'h': 'y', 'f': 'v', 'b': 'qu', "n'": 'ba', 'n.': 'bi', 'n_.': 'bli', "n-'": 'bra', 'n_': 'bl', "19'": 'rra', '19b': 'rro', '19+': 'rre',
         "7'": 'fa', '7+': 'fe', 'hs': 'yu', '4.': 'li', 'a-': 'pr', '20+': 'sse', '20': 'ss', '6': 'g', 'v': 's', 'vs': 'us', 'vb': 'os',
         'v-:': '', '8b:': '', '8+:': '', 'd:': '', 'o-:': ''}
TABLA = {'i': 'zi', 'go': 'qual', 'o.': 'is'}     # tabla_1575.py of the Paris project (FIJOS)
NUEVO = {'1x': 'vm'}                               # proposed from lines 01, 11, 18; reserve: 19, 22, 24, P1, P2
def norma(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('ç', 'z').replace('ñ', 'nn')) if c.isalpha() and c.isascii())
    t = t.replace('v', 'u').replace('y', 'i').replace('h', '').replace('ss', 's')
    return re.sub(r'm(?=[bp])', 'n', t)
K = aplicar.clave(); KB = dict(K); KB.update({k: v for k, v in {**REGLA, **TABLA, **NUEVO}.items() if K.get(k) is None})
PAL = R / f'transcripcion/palabras_{VER}.tsv' if (R / f'transcripcion/palabras_{VER}.tsv').exists() else R / 'transcripcion/palabras.tsv'
uds = [l.split('\t') for l in PAL.read_text(encoding='utf-8').splitlines() if l and not l.startswith('# ')]
copia = [t for _, g in aplicar.lineas() for t in g]
seq = [t for g, _ in uds for t in g.split()]
assert seq == copia, next((i, a, b) for i, (a, b) in enumerate(zip(seq, copia)) if a != b)
def clase(g, w, Kx):
    ts = g.split(); vs = [aplicar.dec(t, Kx) for t in ts]
    if w == '?': return 'not read'
    if any(v is None for v in vs): return 'hole'
    if norma(''.join(vs)) != norma(w): return 'does not match'
    if any(t.endswith('?') for t in ts): return 'doubtful copy'
    return 'sure'
pal = [(g, w) for g, w in uds if w != '-']
res = {}; filas = []
for nombre, Kx in (('a', K), ('b', KB)):
    c = {}
    for g, w in pal:
        k = clase(g, w, Kx); c[k] = c.get(k, 0) + 1
        if nombre == 'b': filas.append(f"{g}\t{w}\t{clase(g, w, K)}\t{k}\t{''.join((aplicar.dec(t, Kx) or '?') for t in g.split())}")
    res[nombre] = c
N = len(pal)
out = [f"# Word count, copy {VER}. {N} words ({sum(1 for _, w in pal if w == '?')} not read)."]
for n, t in (('a', 'strict, key as published'), ('b', 'with the key\'s rule, three values of the Paris table and 1x = V.m.')):
    c = res[n]; s = c.get('sure', 0)
    out.append(f"({n}) {t}: sure {s} ({100*s/N:.1f} %); " + '; '.join(f"{k} {v}" for k, v in sorted(c.items()) if k != 'sure'))
(R / f'resultados/recuento_{VER}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
(R / f'resultados/palabras_{VER}.tsv').write_text('groups\tword\tclass (a)\tclass (b)\tletters (b)\n' + '\n'.join(filas) + '\n', encoding='utf-8')
print('\n'.join(out))
