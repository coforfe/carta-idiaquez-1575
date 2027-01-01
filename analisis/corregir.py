"""Apply transcripcion/decisiones_vN.tsv to the previous copy -> cifra_vN.txt, checking each old group.
Use: python3 -I analisis/corregir.py . [v2|v3]   (v2: v1 -> v2; v3: v2 -> v3)"""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); VER = sys.argv[2] if len(sys.argv) > 2 else 'v2'; ANT = 'v' + str(int(VER[1:]) - 1)
dec = [l.split('\t') for l in (R / f'transcripcion/decisiones_{VER}.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip()]
out = []
for l in (R / f'transcripcion/cifra_{ANT}.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or '\t' not in l: out.append(l); continue
    k, c = l.split('\t'); g = c.split()
    for lin, pos, a, b, _ in dec:
        if lin != k: continue
        gs = [i for i, t in enumerate(g) if t != '|']; i = gs[int(pos) - 1]
        assert g[i] == a, (k, pos, g[i], a); g[i] = b
    out.append(k + '\t' + ' '.join(g))
txt = '\n'.join(out) + '\n'
if VER == 'v2':
    txt = txt.replace('Hand copy v1, made', 'Hand copy v2 (v1 with the corrections of decisiones_v2.tsv, decided on the image by shape). v1 made')
else:
    txt = f'# Copy {VER}: {ANT} with the corrections of decisiones_{VER}.tsv (decided on the image by shape).\n' + txt
(R / f'transcripcion/cifra_{VER}.txt').write_text(txt, encoding='utf-8'); print(len(dec), 'corrections applied')
