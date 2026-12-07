"""Output-code assignments that are inequivalent up to free relabelings, for a squish table (.pla, type fr).

Relabeling the register codes by an invertible GF(2)-linear map costs only CNOTs on the outputs, and adding a constant
costs only X gates, so T-count is invariant under them.  'select' tables keep code 0 fixed (rows of the smaller chain
group must stay 0 = no rotation): linear maps only.  'full' tables: affine maps.  Since the rotation stage applies one
controlled rotation per angle value, controlled on that value's code, any relabeling is also free there.
w <= 3: every class is written.  Larger w: N random assignments (orbits are not enumerated).
Usage: python3 gen_codes.py SRC.pla OUTDIR select|full [N_random=60] [seed=1]
Writes OUTDIR/NAME-cXX.pla (NAME = SRC basename); the class holding the original assignment is NAME-orig.pla.
"""
import sys, re, os, itertools as it, random
src, out, mode = sys.argv[1:4]; N = int(sys.argv[4]) if len(sys.argv) > 4 else 60
rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
name = os.path.basename(src)[:-4]; os.makedirs(out, exist_ok=True)
L = open(src).read().split('\n')
w = int(next(l.split()[1] for l in L if l.startswith('.o ')))
used = sorted({int(m[2], 2) for l in L if (m := re.match(r'^([01]+) ([01]+)$', l))})
fix0 = mode == 'select'
free = [u for u in used if not (fix0 and u == 0)]
pool = list(range(1 if fix0 else 0, 2 ** w))

def write(tag, pi):
    pi = dict(pi); pi.setdefault(0, 0)
    res = [(m[1] + ' ' + format(pi[int(m[2], 2)], f'0{w}b')) if (m := re.match(r'^([01]+) ([01]+)$', l)) else l for l in L]
    open(f'{out}/{name}-{tag}.pla', 'w').write('\n'.join(res))

if w <= 3:
    maps = []
    for cols in it.product(range(1, 2 ** w), repeat=w):
        im = [0] * (2 ** w)
        for v in range(2 ** w):
            for b in range(w):
                if v >> b & 1: im[v] ^= cols[b]
        if len(set(im)) == 2 ** w: maps.append(im)
    if not fix0: maps = [[A[v] ^ c for v in range(2 ** w)] for A in maps for c in range(2 ** w)]
    visited = set(); k = 0
    for img in it.permutations(pool, len(free)):
        if img in visited: continue
        orbit = {tuple(A[v] for v in img) for A in maps}; visited |= orbit
        write('orig' if tuple(free) in orbit else f'c{k:02d}', zip(free, img)); k += 1
    print(f'{name}: w={w} codes used {used}: {k} classes', flush=True)
else:
    write('orig', zip(free, free))
    for k in range(N): write(f'r{k:02d}', zip(free, rnd.sample(pool, len(free))))
    print(f'{name}: w={w} codes used {len(used)}: orig + {N} random assignments', flush=True)
