import sys, json, collections, itertools as it
import numpy as np
G = sys.argv[5]; sys.argv = sys.argv[:5]
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", ""))
new = [k for k, i in enumerate(idxs) if (i[3] % 2 == 1 if G == 'S108' else True)]
cand = collections.defaultdict(list)
for xi, x in enumerate(X):
    a = [dec(ang_tables[nm], list(outs[nm][xi])) for nm in ORDER]
    if None in a: continue
    for k in new:
        if is_diag(gs[k], a): cand[k].append(''.join(map(str, x.astype(int))))
sz = collections.Counter(len(cand[k]) for k in new)
print('candidate-x counts per new element:', dict(sorted(sz.items())))
for k in new: print(idxs[k], cand[k])
