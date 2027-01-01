"""Apply Cyphersolver's zuniga1575 key.tsv, unchanged, to the copy. Exact labels only; `?` is dropped for the lookup.
Use: python3 -I analisis/aplicar.py . v1   -> resultados/salida_literal_v1.txt"""
import sys, re
from pathlib import Path
R = Path(sys.argv[1]).resolve(); VER = sys.argv[2] if len(sys.argv) > 2 else 'v1'
def clave(path=R / 'datos/ajenos/zuniga1575/cs_key.tsv'):
    K = {}
    for r in path.read_text(encoding='utf-8').splitlines()[1:]:
        s, v, st = r.split('\t')
        K[s] = '' if st == 'null' else (None if st in ('unread', 'conjecture') else v.replace(' ', ''))
    return K
def lineas(path=None):
    path = path or R / f'transcripcion/cifra_{VER}.txt'
    out = []
    for l in path.read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip(): continue
        k, c = l.split('\t')
        if c.startswith('{'): continue
        out.append((k, [t for t in c.split() if t != '|']))
    return out
def dec(t, K):
    return K.get(t.rstrip('?'))
if __name__ == '__main__':
    K = clave(); res = []
    n = con = 0
    for k, g in lineas():
        vals = [dec(t, K) for t in g]; n += len(g); con += sum(v is not None for v in vals)
        w = [max(len(a), len(b if b is not None else '?'), 1) for a, b in zip(g, [v if v is not None else '?' for v in vals])]
        res.append(f"{k:3} " + ' '.join(a.ljust(x) for a, x in zip(g, w)))
        res.append('    ' + ' '.join(((v if v else '·') if v is not None else '?').ljust(x) for v, x in zip(vals, w)))
    cab = f"# Output of Cyphersolver's zuniga1575 key.tsv (commit 9576ca9), unchanged, on copy {VER}. ? = label not in the key; · = null.\n# {con} of {n} groups have a value ({100*con/n:.1f} %).\n"
    (R / f'resultados/salida_literal_{VER}.txt').write_text(cab + '\n'.join(res) + '\n', encoding='utf-8')
    print(cab)
