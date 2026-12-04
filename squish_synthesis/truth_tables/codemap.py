"""With a fixed input layout, is each Edison output code a consistent function of the notebook's angle value
(i.e. does Edison use a different code<->angle assignment than the paper tables)?"""
import sys, json, collections, itertools as it
import numpy as np
G = sys.argv[5]; sys.argv = sys.argv[:5]
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", ""))
nb = [d['angles'] for d in data]; eg = [tuple(round((a % 1)*36) % 36 for a in d['eig_arg_over_2pi']) for d in data]
F = {'D27': [3,3,3], 'D54': [3,3,3,2], 'S108': [3,3,3,4], 'S216': [3,3,3,4,2]}[G]
def enc(i, order, msb):
    b = []
    for f in order:
        w = 1 if F[f] == 2 else 2
        bb = [(i[f] >> j) & 1 for j in range(w)]; b += bb[::-1] if msb[f] else bb
    return b
xs = {''.join(map(str, x.astype(int))): k for k, x in enumerate(X)}
best = {}
for order in it.permutations(range(len(F))):
  for msb in it.product([0, 1], repeat=len(F)):
    for rev in (0, 1):
      rows = []
      for k, i in enumerate(idxs):
          b = enc(i, order, msb); b = b[::-1] if rev else b
          b = b + [0]*(n - len(b)); rows.append(xs[''.join(map(str, b))])
      for j, nm in enumerate(ORDER + ['eig']):
          val = [round(v[j], 6) for v in nb] if nm != 'eig' else eg
          code = [tuple(outs[nm][r]) for r in rows]
          # consistency: number of elements whose code agrees with the majority code of its angle value
          byv = collections.defaultdict(collections.Counter)
          for v, c in zip(val, code): byv[v][c] += 1
          sc = sum(c.most_common(1)[0][1] for c in byv.values())
          inj = len({c.most_common(1)[0][0] for c in byv.values()}) == len(byv)
          if sc > best.get(nm, (-1,))[0]: best[nm] = (sc, inj, order, msb, rev, len(byv))
for nm, b in best.items():
    print(f'{G} {nm}: {b[0]}/{len(idxs)} consistent (code is function of angle value); distinct values {b[5]}; injective={b[1]}; layout order={b[2]} msb={b[3]} rev={b[4]}')
