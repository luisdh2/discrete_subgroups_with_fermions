"""Physics don't-cares for the SU(3) squish tables.

For an element g with notebook angles a = (t1, t2, t3, p2, p4, p5), angle k is "free" at g if replacing a_k by ANY value
the circuit could output (every value appearing in that angle's table for the group, plus 0 = an unused code, which fires
no rotation) still gives  V'^dag diag(lam) V' = g  with the same eigenvalue order (the hopping-eigenvalue table is untouched).
Free angles of one element are checked jointly (every combination, or 400 random ones if there are too many), and
dropped greedily until the joint check passes.  Rows of the previous chain group in 'select' tables stay forced to 0.
Writes OUTDIR/NAME-{full,select}.pla with the extra don't cares, and prints how many rows were freed per table.
Usage: python3 su3_dc.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER OUTDIR GROUP...
"""
import sys, json, itertools as it, os, re, random
import numpy as np
OUT = sys.argv[5]; GROUPS = sys.argv[6:]; sys.argv = sys.argv[:5]
os.environ['T3FIX'] = '0011,0100'
exec(open('validate_diag.py').read().split("for G in groups:")[0])   # element, vdag, is_diag, ang_tables, ORDER
src = open('make_tables.py').read()
exec(src[src.index('FIELDS = '):src.rindex('for G in groups:')])        # FIELDS, PREV, bits_of, in_prev (code_of unused)
os.makedirs(OUT, exist_ok=True); rnd = random.Random(1)

def ok(g, lam, a):
    U = vdag(*a); return np.abs(U @ np.diag(lam) @ U.conj().T - g).max() < 1e-7

for G in GROUPS:
    data = json.load(open(f'{G}_numeric.json'))
    vals = [sorted({round(d['angles'][k], 9) for d in data} | {0.0}) for k in range(6)]
    free = {}                                          # input bitstring -> set of free angle indices
    for d in data:
        idx = tuple(d['idx']); g = element(G, idx); a = list(d['angles'])
        lam = np.exp(2j*np.pi*np.array(d['eig_arg_over_2pi'])); assert ok(g, lam, a)
        S = [k for k in range(6) if all(ok(g, lam, a[:k] + [v] + a[k+1:]) for v in vals[k])]
        while S:
            if np.prod([float(len(vals[k])) for k in S]) <= 400: combos = list(it.product(*[vals[k] for k in S]))
            else: combos = [tuple(rnd.choice(vals[k]) for k in S) for _ in range(400)]
            fails = {k: 0 for k in S}; good = True
            for c in combos:
                b = list(a)
                for k, v in zip(S, c): b[k] = v
                if not ok(g, lam, b):
                    good = False
                    for k, v in zip(S, c):
                        if abs(v - a[k]) > 1e-9: fails[k] += 1
            if good: break
            S.remove(max(S, key=lambda k: fails[k]))
        free[''.join(map(str, bits_of(idx, FIELDS[G])))] = (set(S), idx)
    for mode in ('full', 'select'):
        for k, nm in enumerate(ORDER):
            f = f'run_local/pla/{G}-{nm}-{mode}.pla'
            if not os.path.exists(f): continue
            out = []; nfree = 0
            for l in open(f).read().split('\n'):
                m = re.match(r'^([01]+) ([01]+)$', l)
                if m and m[1] in free and k in free[m[1]][0] and not (mode == 'select' and in_prev(G, free[m[1]][1])):
                    l = m[1] + ' ' + '-' * len(m[2]); nfree += 1
                out.append(l)
            open(f'{OUT}/{G}-{nm}-{mode}.pla', 'w').write('\n'.join(out))
            print(f'{G}-{nm}-{mode}: {nfree} of {len(data)} element rows freed', flush=True)
