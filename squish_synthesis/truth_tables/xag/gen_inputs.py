"""Input re-encodings of an SU(3) squish table: per 2-bit gauge-register field, an affine map x -> A x + c over GF(2)^2
(= any permutation of the 4 bit patterns; CNOT/X only, so T-free).  The synthesized circuit C' for the re-encoded table is
wrapped as  M^-1 . C' . M  (M = the field maps on the input qubits) by wrap(), which gives a circuit for the ORIGINAL table.
Usage:  python3 gen_inputs.py SRC.pla OUTDIR GROUP N [seed]      -> OUTDIR/NAME-iXX.pla + OUTDIR/NAME-iXX.map.json
        python3 gen_inputs.py --wrap MAP.json IN.qasm OUT.qasm  -> wrapped circuit for the original table
"""
import sys, os, re, json, random, itertools as it
FIELDS = {'D27': [3, 3, 3], 'D54': [3, 3, 3, 2], 'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2], 'S648': [3, 3, 3, 4, 2, 3]}
GL2 = [((1, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((1, 1), (1, 0)), ((0, 1), (1, 1))]  # rows of A

def apply(A, c, b0, b1):
    return ((A[0][0] & b0) ^ (A[0][1] & b1) ^ c[0], (A[1][0] & b0) ^ (A[1][1] & b1) ^ c[1])

def gates(A, c, q0, q1):
    """CNOT/X sequence mapping (q0, q1) -> A (q0, q1) + c, found by search over short sequences."""
    target = {(b0, b1): apply(A, c, b0, b1) for b0 in (0, 1) for b1 in (0, 1)}
    ops = [('cx', q0, q1), ('cx', q1, q0), ('x', q0), ('x', q1)]
    def run(seq, b):
        s = {q0: b[0], q1: b[1]}
        for g in seq:
            if g[0] == 'cx': s[g[2]] ^= s[g[1]]
            else: s[g[1]] ^= 1
        return (s[q0], s[q1])
    for L in range(0, 6):
        for seq in it.product(ops, repeat=L):
            if all(run(seq, b) == target[b] for b in target): return list(seq)
    raise ValueError('no sequence')

def fieldbits(G):
    pos, out = 0, []
    for k in FIELDS[G]:
        if k == 2: pos += 1
        else: out.append((pos, pos + 1)); pos += 2
    return out

if sys.argv[1] == '--wrap':
    m = json.load(open(sys.argv[2])); text = open(sys.argv[3]).read()
    fwd = [g for (q0, q1), (A, c) in zip(m['fields'], m['maps']) for g in gates(A, c, q0, q1)]
    inv = [g for g in reversed(fwd)]                      # CNOT and X are self-inverse
    fmt = lambda g: f'cx q[{g[1]}], q[{g[2]}];' if g[0] == 'cx' else f'x q[{g[1]}];'
    lines = text.split('\n'); k = next(i for i, l in enumerate(lines) if l.startswith('qreg')) + 1
    open(sys.argv[4], 'w').write('\n'.join(lines[:k] + [fmt(g) for g in fwd] + lines[k:] + [fmt(g) for g in inv]) + '\n')
    sys.exit()

src, out, G, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1); os.makedirs(out, exist_ok=True)
name = os.path.basename(src)[:-4]; L = open(src).read().split('\n'); fb = fieldbits(G)
for k in range(N):
    maps = [(list(map(list, rnd.choice(GL2))), [rnd.randint(0, 1), rnd.randint(0, 1)]) for _ in fb]
    res = []
    for l in L:
        m = re.match(r'^([01]+) ([01-]+)$', l)
        if not m: res.append(l); continue
        x = [int(ch) for ch in m[1]]
        for (q0, q1), (A, c) in zip(fb, maps): x[q0], x[q1] = apply(A, c, x[q0], x[q1])
        res.append(''.join(map(str, x)) + ' ' + m[2])
    open(f'{out}/{name}-i{k:02d}.pla', 'w').write('\n'.join(res))
    json.dump(dict(fields=fb, maps=maps), open(f'{out}/{name}-i{k:02d}.map.json', 'w'))
print(f'{name}: {N} input re-encodings over fields {fb}')
