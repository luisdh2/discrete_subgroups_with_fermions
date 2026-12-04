"""Fix the column structure (p p q q r r s s t pad) and search arbitrary per-field value->2-bit code maps
(injections), plus pad constant, for the new elements of G."""
import sys, collections, itertools as it
import numpy as np
G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]
exec(open('cands2.py').read().split("print(f'{G} {src_}")[0].replace("G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]", ""))
nb = X.shape[1]
F = {'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2]}[G]
ok = np.zeros((len(new), len(X)), bool)
for kk, k in enumerate(new):
    for xi in cand[k]: ok[kk, xi] = True
maps = {k: list(it.permutations(range(4), k)) if k > 2 else [(0, 1)] for k in (2, 3, 4)}
fieldpos = []; c = 0
for k in F: wdt = 1 if k == 2 else 2; fieldpos.append((c, wdt)); c += wdt
pads = list(it.product([0, 1], repeat=nb - c))
I = np.array([idxs[k] for k in new])
best = []
for pad in pads:
  for mp_ in it.product(*[maps[k] for k in F]):
    x = np.zeros(len(new), np.int64)
    for f, (c0, wdt) in enumerate(fieldpos):
        code = np.array(mp_[f])[I[:, f]]
        x |= code << (nb - c0 - wdt)
    for j, b in enumerate(pad): x |= b << (nb - c - 1 - j)
    best.append((int(ok[np.arange(len(new)), x].sum()), mp_, pad))
best.sort(key=lambda t: -t[0])
for b in best[:6]: print(G, src_, b)
