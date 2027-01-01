"""Test 1 of resultados/protocolo.md. Use: python3 -I analisis/prueba_control.py . v1"""
import sys, re, math, random, unicodedata
from pathlib import Path
from collections import Counter
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'analisis'))
import aplicar
R = aplicar.R; VER = aplicar.VER
D = Path('/Volumes/Extreme SSD')
ENTRENO = [D / 'CartaOviedo1571/lectura_carta_1571_oviedo.md', D / 'CartaRoma1573/lectura_carta_roma_1573.md',
           D / 'CartaGandia1575/lectura_carta_gandia_1575.md', D / 'CartaOlivares1585/resultados/lectura_v2.md']
def norma(t):
    t = t.lower().replace('ç', 'c')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if c.isalpha() and c.isascii())
    return t.replace('v', 'u').replace('y', 'i').replace('h', '')
def modelo():
    txt = '#' + '#'.join(norma(w) for f in ENTRENO for w in f.read_text(encoding='utf-8').split()) + '#'
    tri = Counter(txt[i:i+3] for i in range(len(txt) - 2)); bi = Counter(txt[i:i+2] for i in range(len(txt) - 1))
    V = len(set(txt))
    return lambda a, b, c: math.log((tri[a+b+c] + 1) / (bi[a+b] + V)), sum(len(norma(w)) for f in ENTRENO for w in f.read_text(encoding='utf-8').split())
LP, NENT = modelo()
def m2(grupos, K):
    s = '##' + norma(''.join((aplicar.dec(t, K) or '') for t in grupos))
    if len(s) < 3: return -99
    return sum(LP(s[i], s[i+1], s[i+2]) for i in range(len(s) - 2)) / (len(s) - 2)
def m1(grupos, K): return sum(aplicar.dec(t, K) is not None for t in grupos) / len(grupos)
if __name__ == '__main__':
    K = aplicar.clave(); G = [t for _, g in aplicar.lineas() for t in g]
    real = m2(G, K); cob = m1(G, K)
    rnd = random.Random(1575); etiq = list(K); vals = [K[e] for e in etiq]; baraj = []
    for _ in range(200):
        v = vals[:]; rnd.shuffle(v); baraj.append(m2(G, dict(zip(etiq, v))))
    Gs = G[:]; random.Random(1575).shuffle(Gs); orden = m2(Gs, K)
    pos_lin = []
    for l in (R / 'datos/ajenos/zuniga1575/cs_transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or '\t' not in l: continue
        pos_lin += l.split('\t')[1].split()
    pos = m2(pos_lin, K)
    baraj.sort(); med = baraj[100]; mx = baraj[-1]
    pasa = real > mx and real > orden and cob >= 0.5
    out = f"""# Test 1 (resultados/protocolo.md), copy {VER}
Model: letter trigrams, add-one, trained on {NENT} letters of {len(ENTRENO)} readings ({', '.join(next(p for p in f.parts if p.startswith('Carta')) for f in ENTRENO)}).
M1, share of groups with a value in the key: {cob:.3f} ({sum(aplicar.dec(t,K) is not None for t in G)} of {len(G)})
M2, real key: {real:.3f}
M2, 200 shuffled keys (seed 1575): median {med:.3f}, max {mx:.3f}
M2, real key on the copy with the groups in shuffled order: {orden:.3f}
M2, positive control (the key on Zúñiga's letter of 2 Oct 1575): {pos:.3f}
Result: {'PASSES' if pasa else 'DOES NOT PASS'} (needs M2 > {mx:.3f} and > {orden:.3f}, and M1 >= 0.5)
"""
    (R / f'resultados/prueba_control_{VER}.txt').write_text(out, encoding='utf-8'); print(out)
