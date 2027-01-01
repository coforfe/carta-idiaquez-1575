"""Apply transcripcion/decisiones_v2.tsv to cifra_v1.txt -> cifra_v2.txt, checking each v1 group. Use: python3 -I analisis/corregir.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
dec = [l.split('\t') for l in (R / 'transcripcion/decisiones_v2.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip()]
out = []
for l in (R / 'transcripcion/cifra_v1.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or '\t' not in l: out.append(l); continue
    k, c = l.split('\t'); g = c.split()
    for lin, pos, a, b, _ in dec:
        if lin != k: continue
        gs = [i for i, t in enumerate(g) if t != '|']; i = gs[int(pos) - 1]
        assert g[i] == a, (k, pos, g[i], a); g[i] = b
    out.append(k + '\t' + ' '.join(g))
txt = '\n'.join(out).replace('Hand copy v1, made', 'Hand copy v2 (v1 with the corrections of decisiones_v2.tsv, decided on the image by shape). v1 made') + '\n'
(R / 'transcripcion/cifra_v2.txt').write_text(txt, encoding='utf-8'); print(len(dec), 'corrections applied')
