"""Basis-coded squish tables for the subset-sum rotation scheme (see rot_basis.py).

For each angle table SPEC (any code assignment, '-' rows = don't care): read each care row's angle value (from the
element's numeric angles), write the indicator bits of a subset S of the basis B with sum(S) = value (mod 2 pi).
Bit j = 1 <-> controlled rotation by B[j] fires.  Value 0 -> empty subset (so 'select' smaller-group rows stay 0).
If a value has several subsets, variant k picks one at random (k = 0: fewest bits set, ties -> lowest index).
Writes OUT/NAME-bk.pla and OUT/NAME.basis.json (basis in units of pi).
Usage: python3 mk_basis_tables.py OUT NVARIANTS SPEC.pla [SPEC.pla ...]   (table name from file name: GROUP-ANGLE-MODE)
Needs the same helper args as verify_e2e for SU(3): env E2E_ARGS="PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER".
"""
import sys, os, re, json, math, random, itertools as it
out, NV, specs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
os.makedirs(out, exist_ok=True)
from rot_basis import best_basis, close, m2
sys.argv = ['x'] + os.environ.get('E2E_ARGS', '').split()
os.environ['T3FIX'] = '0011,0100'
exec(open('validate_diag.py').read().split("for G in groups:")[0])
src = open('make_tables.py').read(); exec(src[src.index('FIELDS = '):src.rindex('for G in groups:')])
SU2 = ('Q8', 'BT', 'BO'); K2 = {'th': 0, 'be': 2}; K3 = {n: k for k, n in enumerate(['t1', 't2', 't3', 'p2', 'p4', 'p5'])}
def xbits2(idx, NIN): return [idx[0], idx[1], idx[2]] + ([idx[3] & 1, idx[3] >> 1] if NIN > 3 else []) + ([idx[4]] if NIN > 5 else [])

for spec in specs:
    G, A, M = re.match(r'(\w+?)-(\w+)-(full|select)', os.path.basename(spec)).groups()
    data = json.load(open(f'{G}_numeric.json'))
    k = K2[A] if G in SU2 else K3[A]
    vals = sorted({round(d['angles'][k] / math.pi, 7) for d in data})
    B = best_basis(vals)
    if B is None: print(f'{G}-{A}-{M}: no basis found, skipped'); continue
    subsets = {}
    for v in vals:
        reps = [S for r in range(len(B) + 1) for S in it.combinations(range(len(B)), r) if close(sum(B[j] for j in S), v)]
        subsets[v] = reps if not close(v, 0) else [()]
    # refit B exactly: each value's first subset must sum to its exact value (mod 2); least squares over all values
    import numpy as np
    exact = {}
    for d in data:
        exact.setdefault(round(d['angles'][k] / math.pi, 7), d['angles'][k] / math.pi)
    Mrows, rhs = [], []
    for v, reps in subsets.items():
        for S in reps:
            if not S: continue
            approx = sum(B[j] for j in S); wrap = round((approx - exact[v]) / 2)
            Mrows.append([1.0 if j in S else 0.0 for j in range(len(B))]); rhs.append(exact[v] + 2 * wrap)
    Bx = np.linalg.lstsq(np.array(Mrows), np.array(rhs), rcond=None)[0]
    resid = max(abs(np.array(Mrows) @ Bx - np.array(rhs)))
    assert resid < 1e-12 and max(abs(Bx - np.array(B))) < 1e-5, (spec, resid)
    B = [float(b) for b in Bx]
    # row bits -> value
    NIN = {'Q8': 3, 'BT': 5, 'BO': 6}.get(G)
    v_of = {}; prev = set()
    PREV2 = {'BO': lambda x: x[5] == 0, 'BT': lambda x: x[3:5] == [0, 0]}
    for d in data:
        xb = xbits2(d['idx'], NIN) if G in SU2 else bits_of(tuple(d['idx']), FIELDS[G]); x = ''.join(map(str, xb))
        v_of[x] = round(d['angles'][k] / math.pi, 7)
        if M == 'select' and (PREV2[G](list(xb)) if G in SU2 else in_prev(G, tuple(d['idx']))): prev.add(x)
    L = open(spec).read().split('\n'); w = len(B)
    for var in range(NV):
        rnd = random.Random(var); choice = {v: (r[0] if var == 0 or len(r) == 1 else rnd.choice(r)) for v, r in subsets.items()}
        res = []
        for l in L:
            m = re.match(r'^([01]+) ([01-]+)$', l)
            if l.startswith('.o '): res.append(f'.o {w}'); continue
            if not m: res.append(l); continue
            if '-' in m[2]: res.append(f'{m[1]} ' + '-' * w); continue
            if m[1] in prev or m[1] not in v_of: res.append(f'{m[1]} ' + '0' * w); continue   # smaller-group rows / unused inputs: no rotation
            S = choice[v_of[m[1]]]
            assert abs((sum(B[j] for j in S) - exact[v_of[m[1]]] + 1) % 2 - 1) < 1e-12, (spec, m[1], S, v_of[m[1]])
            res.append(m[1] + ' ' + ''.join('1' if j in S else '0' for j in range(w)))
        open(f'{out}/{G}-{A}-{M}-b{var}.pla', 'w').write('\n'.join(res))
    json.dump(dict(basis=B, subsets={str(v): [list(s) for s in r] for v, r in subsets.items()}), open(f'{out}/{G}-{A}-{M}.basis.json', 'w'))
    print(f'{G}-{A}-{M}: basis {len(B)} {[round(b, 5) for b in B]}, max reps/value {max(len(r) for r in subsets.values())}', flush=True)
