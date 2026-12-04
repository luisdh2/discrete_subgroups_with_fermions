import sys, collections, itertools as it
import numpy as np
luis_file, pla_dir, helper, G = sys.argv[1:5]
src = open(helper).read().split("ANG = static_get_angles")[0]
sys.argv = [helper, luis_file, pla_dir]; exec(src)
ANG = static_get_angles(luis_file)
for eig in (False, True):
    angles = ANG[G][eig]; nin = min(q for _, q in angles)
    X = ((np.arange(2**nin)[:, None] >> np.arange(nin)[None, :]) & 1).astype(bool)
    L = np.array([evalp(parse(p), X) for p, _ in angles]).T.astype(int)
    valid = ~np.any([X[:, a] & X[:, b] for a, b in [(0, 1), (2, 3), (4, 5)]], 0)
    pos = 0
    for nm in (['eig'] if eig else ['t1', 't2', 't3', 'p2', 'p4', 'p5']):
        n, m, cubes = read_pla(f'{pla_dir}/{G}-{nm}.pla')
        Lg = L[:, pos:pos+m]; pos += m
        Xe = np.concatenate([X, np.zeros((len(X), max(0, n-nin)), bool)], 1)[:, :n]
        F = eval_pla(m, cubes, Xe).astype(int)
        conf = collections.Counter()
        for r in np.where(valid)[0]:
            s = int(X[r, 6]) + 2*int(X[r, 7]) if nin >= 8 else 0
            conf[(''.join(map(str, Lg[r])), ''.join(map(str, F[r])))] += 1
        print(G, nm, 'luis->edison code pairs:', dict(sorted(conf.items())))
