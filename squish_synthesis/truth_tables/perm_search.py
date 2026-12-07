"""Match Edison's .pla to Luis's polynomials as Boolean functions under every input-column permutation
(and output-bit reversal).  Prints best agreement (on Luis-valid inputs) per angle."""
import sys, itertools as it
import numpy as np
luis_file, pla_dir, helper, G = sys.argv[1:5]
src = open(helper).read().split("ANG = static_get_angles")[0]
sys.argv = [helper, luis_file, pla_dir]; exec(src)
ANG = static_get_angles(luis_file)
for eig in (False, True):
    angles = ANG[G][eig]; nin = min(q for _, q in angles)
    X = ((np.arange(2**nin)[:, None] >> np.arange(nin)[None, :]) & 1).astype(bool)
    L = np.array([evalp(parse(p), X) for p, _ in angles]).T.astype(int)
    pairs = [(0, 1), (2, 3), (4, 5)] + ([(9, 10)] if G == 'S648' else [])
    valid = ~np.any([X[:, a] & X[:, b] for a, b in pairs], 0)
    pos = 0
    for nm in (['eig'] if eig else ['t1', 't2', 't3', 'p2', 'p4', 'p5']):
        n, m, cubes = read_pla(f'{pla_dir}/{G}-{nm}.pla')
        Lg = L[:, pos:pos+m]; pos += m
        Xe = np.concatenate([X, np.zeros((len(X), max(0, n-nin)), bool)], 1)[:, :n]
        best = (-1,)
        nn = min(n, nin)
        for perm in it.permutations(range(nn)):
            Xp = Xe.copy(); Xp[:, :nn] = Xe[:, list(perm)]
            F = eval_pla(m, cubes, Xp).astype(int)
            for rv in (False, True):
                Fo = F[:, ::-1] if rv else F
                sc = int(((Fo == Lg).all(1) & valid).sum())
                if sc > best[0]: best = (sc, perm, rv)
        print(f'{G} {nm}: best {best[0]}/{int(valid.sum())} valid inputs agree; perm(col<-luis var)={best[1]} outrev={best[2]}', flush=True)
