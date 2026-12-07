"""Physics don't-cares for the BASIS-CODED SU(3) squish tables (variant of su3_dc.py).

Difference from su3_dc.py: for an angle with a base-angle code (BASISDIR/G-ANGLE-MODE.basis.json), the values the circuit
can output on a don't-care row are ALL subset sums of the basis (2^w values), so freedom is checked against those.
Angles without a basis keep the table values + 0.  Reads BASISDIR/*-bN.pla, writes OUTDIR/*-bN.pla with the extra don't cares.
Usage: python3 su3_dc_basis.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER BASISDIR OUTDIR GROUP...

Original description:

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
BDIR, OUT = sys.argv[5], sys.argv[6]; GROUPS = sys.argv[7:]; sys.argv = sys.argv[:5]
import glob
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
    for k, nm in enumerate(ORDER):                      # basis-coded angle: every subset sum can come out of a don't-care row
        bf = [f for f in (f'{BDIR}/{G}-{nm}-full.basis.json', f'{BDIR}/{G}-{nm}-select.basis.json') if os.path.exists(f)]
        if bf:
            B = json.load(open(bf[0]))['basis']
            vals[k] = sorted({round(np.pi * sum(c), 9) for r in range(len(B) + 1) for c in it.combinations(B, r)})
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
    for f in sorted(glob.glob(f'{BDIR}/{G}-*-b*.pla')):
        nm, mode = re.match(rf'{G}-(\w+)-(full|select)-b\d+\.pla', os.path.basename(f)).groups(); k = ORDER.index(nm)
        out = []; nfree = 0
        for l in open(f).read().split('\n'):
            m = re.match(r'^([01]+) ([01]+)$', l)
            if m and m[1] in free and k in free[m[1]][0] and not (mode == 'select' and in_prev(G, free[m[1]][1])):
                l = m[1] + ' ' + '-' * len(m[2]); nfree += 1
            out.append(l)
        open(f'{OUT}/{os.path.basename(f)}', 'w').write('\n'.join(out))
        print(f'{os.path.basename(f)}: {nfree} of {len(data)} element rows freed', flush=True)
