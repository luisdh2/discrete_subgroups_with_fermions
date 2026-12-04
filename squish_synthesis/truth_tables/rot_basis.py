"""Rotation-stage count: one controlled rotation per distinct nonzero angle value (paper) vs. a subset-sum basis.

Rotations about one axis add: if every value v of an angle equals sum_{b in S_v} b (mod 2 pi, so V keeps its exact sign)
for a small base set B, the register can store the indicator bits of S_v and the rotation stage needs one controlled
rotation per base angle (controlled directly on that bit: no flag compute), instead of one per value.  Value 0 <-> empty set,
so 'select' (smaller group -> code 0 -> no rotation) still works.  Distinct values need distinct subsets automatically.
Search: smallest B drawn from {values} U {pairwise differences} (mod 2) such that all values are subset sums; for angles on a
lattice (multiples of pi/36) also the binary lattice basis {g*2^j * pi/36}.
Usage: python3 rot_basis.py [GROUP ...]
"""
import sys, json, math, itertools as it
TOL = 1e-6
def m2(x): return x % 2.0
def close(a, b): d = abs(m2(a) - m2(b)); return min(d, 2 - d) < TOL

def covers(B, vals):
    sums = [m2(sum(S)) for r in range(len(B) + 1) for S in it.combinations(B, r)]
    return all(any(close(v, s) for s in sums) for v in vals)

def lattice_basis(vals):
    ks = [round(v * 36) for v in vals]
    if any(abs(v * 36 - k) > 1e-4 for v, k in zip(vals, ks)): return None
    g = math.gcd(*[k % 72 for k in ks if k % 72]) if any(k % 72 for k in ks) else 1
    g = math.gcd(g, 72); n = 72 // g                       # residues k/g mod n
    return [g * 2 ** j / 36 for j in range(max(1, math.ceil(math.log2(n))))]

def best_basis(vals, maxsize=6):
    nz = [v for v in vals if not close(v, 0)]
    if not nz: return []
    cand = sorted({round(m2(x), 7) for x in nz + [a - b for a in nz for b in nz]} - {0.0})
    lat = lattice_basis(nz)
    for r in range(1, maxsize + 1):
        if lat is not None and len(lat) <= r and covers(lat, nz): return lat
        if len(cand) ** r > 3e6: break
        for B in it.combinations(cand, r):
            if covers(B, nz): return list(B)
    return lat if lat is not None and covers(lat, nz) else None

if __name__ == '__main__':
    groups = sys.argv[1:] or ['Q8', 'BT', 'BO', 'D27', 'D54', 'S108', 'S216', 'S648']
    for G in groups:
        d = json.load(open(f'{G}_numeric.json'))
        ks = [(0, 'th'), (2, 'be')] if G in ('Q8', 'BT', 'BO') else [(k, n) for k, n in enumerate(['t1', 't2', 't3', 'p2', 'p4', 'p5'])]
        tv = tb = 0
        for k, nm in ks:
            vals = sorted({round(x['angles'][k] / math.pi, 7) for x in d})
            nv = sum(1 for v in vals if not close(v, 0)); B = best_basis(vals)
            tv += nv; tb += len(B) if B is not None else nv
            print(f'{G}-{nm}: {nv} nonzero values -> basis {len(B) if B is not None else "none"}'
                  f'{"" if B is None else " " + str([round(b, 5) for b in B])}', flush=True)
        print(f'{G} TOTAL rotations: per-value {tv} -> basis {tb}\n', flush=True)
