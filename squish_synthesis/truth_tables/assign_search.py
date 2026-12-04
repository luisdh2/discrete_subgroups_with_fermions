"""Brute-force every assignment of circuit input columns <- element field bits (p0 p1 q0 q1 r0 r1 s0 s1 [t]) plus
constant-0 padding, scoring how many NEW elements get an input whose decoded angles diagonalize them."""
import sys, json, collections, itertools as it
import numpy as np
G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]
exec(open('cands2.py').read().split("print(f'{G} {src_}")[0].replace("G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]", ""))
nb = X.shape[1]
F = {'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2], 'D54': [3, 3, 3, 2]}[G]
srcs = []
for f, k in enumerate(F):
    for j in range(1 if k == 2 else 2): srcs.append((f, j))
nz = nb - len(srcs)
B = np.array([[(idxs[k][f] >> j) & 1 for f, j in srcs] + [0]*nz for k in new], np.int64)   # (nnew, nb)
ok = np.zeros((len(new), len(X)), bool)
for kk, k in enumerate(new):
    for xi in cand[k]: ok[kk, xi] = True
w = 1 << np.arange(nb - 1, -1, -1)
best = (-1,); hist = collections.Counter()
perms = it.permutations(range(nb))
rows = np.arange(len(new))[:, None]
while True:
    P = np.array(list(it.islice(perms, 200000)))
    if len(P) == 0: break
    xidx = (B[:, P] * w).sum(-1)          # (nnew, chunk)
    sc = ok[rows, xidx].sum(0)
    i = int(sc.argmax())
    hist.update(sc.tolist())
    if sc[i] > best[0]: best = (int(sc[i]), [srcs[s] if s < len(srcs) else 'zero' for s in P[i]])
print(f'{G} {src_}: best {best[0]}/{len(new)} new elements; columns <- {best[1]}')
print('  top scores:', sorted(hist.items())[-5:])
