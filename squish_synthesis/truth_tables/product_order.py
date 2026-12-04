"""Hypothesis: Edison/Luis built S-group truth tables with a different ordered product (factor order, V vs V^-1,
E vs E^-1, C vs C^-1).  Identity-ish input layouts; count elements whose decoded angles diagonalize g_alt(idx)."""
import sys, json, itertools as it
import numpy as np
G = sys.argv[5]; sys.argv = sys.argv[:5]
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", ""))
inv = lambda M: M.conj().T
luis_ang = ANG[G][False]
pos = 0; LS = {}
for nm in ORDER:
    m = plas[nm][1]; LS[nm] = [parse(p) for p, _ in luis_ang[pos:pos+m]]; pos += m
F = {'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2]}[G]
def enc(i, msb, rev):
    b = []
    for f, k in enumerate(F):
        w = 1 if k == 2 else 2; bb = [(i[f] >> j) & 1 for j in range(w)]; b += bb[::-1] if msb[f] else bb
    return b[::-1] if rev else b
allidx = list(it.product(*[range(k) for k in F]))
results = []
gens = lambda c, e, v: {'w': lambda p: w**p*np.eye(3), 'C': lambda q: mp(c, q), 'E': lambda r: mp(e, r), 'V': lambda s: mp(v, s), 'X': lambda t: mp(Xm, t)}
for src in ('edison', 'luis'):
    best = []
    for cI, eI, vI in it.product([0, 1], repeat=3):
        c = inv(Cm) if cI else Cm; e = inv(Em) if eI else Em; v = inv(Vm) if vI else Vm
        gg = gens(c, e, v)
        names = ['w', 'C', 'E', 'V'] + (['X'] if G == 'S216' else [])
        for order in it.permutations(range(len(names))):
            for msb in it.product([0, 1], repeat=len(F)):
              for rev in (0, 1):
                Xb = np.array([enc(i, msb, rev) + [0]*(n - sum(1 if k == 2 else 2 for k in F)) for i in allidx], bool)
                if src == 'edison': codes = {nm: eval_pla(plas[nm][1], plas[nm][2], Xb).astype(int) for nm in ORDER}
                else: codes = {nm: np.array([evalp(P, Xb[:, :len(Xb[0])]) for P in LS[nm]]).T.astype(int) for nm in ORDER}
                ok = 0
                for k, i in enumerate(allidx):
                    g = np.eye(3, dtype=complex)
                    for o in order: g = g@gg[names[o]](i[o])
                    a = [dec(ang_tables[nm], list(codes[nm][k])) for nm in ORDER]
                    ok += None not in a and is_diag(g, a)
                best.append((ok, (cI, eI, vI), [names[o] for o in order], msb, rev))
    best.sort(key=lambda t: -t[0])
    for b in best[:5]: print(G, src, b)
