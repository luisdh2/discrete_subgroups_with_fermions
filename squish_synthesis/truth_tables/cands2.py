"""Layout-free: for each NEW element of G (not in the previous chain group), the set of circuit inputs whose decoded
angles diagonalize it.  If many new elements have no such input, no input layout can make the circuit correct."""
import sys, json, collections, itertools as it
import numpy as np
G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", ""))
newf = {'S108': lambda i: i[3] % 2 == 1, 'S216': lambda i: i[4] == 1, 'D54': lambda i: i[3] == 1}[G]
new = [k for k, i in enumerate(idxs) if newf(i)]
if src_ == 'luis':
    luis_ang = ANG[G][False]; nin = min(q for _, q in luis_ang); pos = 0
    X = np.array(list(it.product([0, 1], repeat=nin)), bool)
    for nm in ORDER:
        m = plas[nm][1]; outs[nm] = np.array([evalp(parse(p), X) for p, _ in luis_ang[pos:pos+m]]).T.astype(int); pos += m
cand = collections.defaultdict(set)
for xi in range(len(X)):
    a = [dec(ang_tables[nm], list(outs[nm][xi])) for nm in ORDER]
    if None in a: continue
    U = vdag(*a)
    for k in new:
        M = U.conj().T@gs[k]@U
        if np.abs(M - np.diag(np.diag(M))).max() < 1e-7: cand[k].add(xi)
print(f'{G} {src_}: {len(new)} new elements; with >=1 diagonalizing input: {sum(1 for k in new if cand[k])}; '
      f'distinct useful inputs: {len(set().union(*cand.values()))}; inputs total {len(X)}')
