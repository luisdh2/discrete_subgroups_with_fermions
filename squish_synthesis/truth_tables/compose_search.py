"""S108 codes = S108.pla(x) XOR D54.pla(x minus one column) XOR D27.pla(...)?  Search which column(s) feed the lower
circuits and report how many S108 elements get a diagonalizing input."""
import sys, json, collections, itertools as it
import numpy as np
G = 'S108'
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", "G='S108'"))
low = {Gk: {nm: read_pla(f'{pla_dir}/{Gk}-{nm}.pla') for nm in ORDER} for Gk in ('D27', 'D54')}

def run(drop, use27, use54):
    keep = [c for c in range(8) if c != drop]
    codes = {}
    for nm in ORDER:
        o = outs[nm].copy()
        if use54:
            nn, m, cb = low['D54'][nm]; o2 = eval_pla(m, cb, X[:, keep]).astype(int)
            mm = max(o.shape[1], m); t = np.zeros((len(X), mm), int); t[:, mm-o.shape[1]:] ^= o; t[:, mm-m:] ^= o2; o = t
        if use27:
            nn, m, cb = low['D27'][nm]; o2 = eval_pla(m, cb, X[:, keep[1:]]).astype(int)
            mm = max(o.shape[1], m); t = np.zeros((len(X), mm), int); t[:, mm-o.shape[1]:] ^= o; t[:, mm-m:] ^= o2; o = t
        codes[nm] = o
    D = []
    for xi in range(len(X)):
        a = [dec(ang_tables[nm], list(codes[nm][xi])) for nm in ORDER]
        D.append(set() if None in a else {k for k in range(len(gs)) if is_diag(gs[k], a)})
    covered = set().union(*D)
    nontriv = sum(1 for d in D if len(d) > 3)
    return len(covered), nontriv

print('no composition:', run(None, False, False))
for drop in range(8):
    for u27, u54 in [(False, True), (True, True), (True, False)]:
        print('drop col', drop, 'D27' if u27 else '   ', 'D54' if u54 else '   ', run(drop, u27, u54), flush=True)
