"""Local-search neighbours of a code assignment: from SPEC.pla write N tables, each with 1-2 random moves
(swap the codes of two values, or move one value to an unused code).  'select' tables keep code 0 fixed.
Usage: python3 neighbors.py SPEC.pla OUTDIR select|full N [seed] [tag]   -> OUTDIR/NAME-<tag>nXX.pla (NAME = table name)
"""
import sys, re, os, random
spec, out, mode, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1); tag = sys.argv[6] if len(sys.argv) > 6 else ''
base = os.path.basename(spec)[:-4]; name = re.sub(r'-(orig|c\d+|r\d+|\w*n\d+)$', '', base)
os.makedirs(out, exist_ok=True)
L = open(spec).read().split('\n'); w = int(next(l.split()[1] for l in L if l.startswith('.o ')))
used = sorted({int(m[2], 2) for l in L if (m := re.match(r'^([01]+) ([01]+)$', l))})
movable = [u for u in used if not (mode == 'select' and u == 0)]
lo = 1 if mode == 'select' else 0
for k in range(N):
    pi = {u: u for u in used}
    for _ in range(rnd.choice((1, 1, 2))):
        a = rnd.choice(movable); free = [c for c in range(lo, 2 ** w) if c not in pi.values()]
        if free and rnd.random() < 0.4: pi[a] = rnd.choice(free)                  # move to an unused code
        else:
            b = rnd.choice([u for u in movable if u != a] or [a]); pi[a], pi[b] = pi[b], pi[a]   # swap two values' codes
    res = [(m[1] + ' ' + format(pi[int(m[2], 2)], f'0{w}b')) if (m := re.match(r'^([01]+) ([01]+)$', l)) else l for l in L]
    open(f'{out}/{name}-{tag}n{k:02d}.pla', 'w').write('\n'.join(res))
print(f'{name}: {N} neighbours of {base}')
