"""XAG gate lists <-> ESOP / truth tables, and XAG -> unitary Bennett X/CX/CCX circuit.
Gate-list format (.gl, shared with xag_mc.cpp): literal = 2*id + compl, id 0 = const 0, ids 1..n = PIs,
gates n+1.. in topological order ('AND a b' / 'XOR a b'), then m lines 'O lit'.
Circuit (same conventions as ../synth.py): inputs q[0..n-1], outputs q[n..n+m-1], one ancilla per AND node.
  XOR nodes are folded: every AND fanin is a linear form (parity of PIs/AND-ancillas + constant) and is prepared
  in place on one of its own qubits by CNOTs/X, used as a CCX control, then undone (no XOR ancillas).
  direct=k : an AND node that feeds no other AND and appears in <= k outputs is CCX-ed straight into those
  outputs (not computed into an ancilla and not uncomputed); k=0 = everything via ancillas.
  Bennett: compute ANDs -> CNOT linear forms into outputs -> uncompute ANDs."""
import sys, os, itertools as it
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from synth import read_esop, read_truth, simulate, verify, qasm   # noqa: E402

def read_gl(path):
    toks = open(path).read().split()
    n, m = int(toks[0]), int(toks[1]); gates, outs = [], []; i = 2
    while i < len(toks):
        if toks[i] == 'O': outs.append(int(toks[i + 1])); i += 2
        else: gates.append((toks[i], int(toks[i + 1]), int(toks[i + 2]))); i += 3
    return n, m, gates, outs

def write_gl(path, n, m, gates, outs):
    with open(path, 'w') as f:
        f.write(f'{n} {m}\n' + ''.join(f'{g} {a} {b}\n' for g, a, b in gates) + ''.join(f'O {o}\n' for o in outs))

def esop_to_gl(n, m, cubes):
    """ESOP -> XAG with the same greedy pair-CSE as synth.py (each cube = one AND chain, outputs = XOR of cubes)."""
    import collections
    terms = [[set(('lit', i, ch == '1') for i, ch in enumerate(a) if ch != '-'), [j for j, ch in enumerate(b) if ch == '1']]
             for a, b in cubes]
    nodes = []
    while True:
        cnt = collections.Counter()
        for toks, _ in terms:
            if len(toks) >= 2:
                for p in it.combinations(sorted(toks), 2): cnt[p] += 1
        if not cnt or max(cnt.values()) < 2: break
        pair = sorted(p for p, c in cnt.items() if c == max(cnt.values()))[0]
        nodes.append(pair); tok = ('node', len(nodes) - 1, True)
        for t in terms:
            if pair[0] in t[0] and pair[1] in t[0]: t[0] -= set(pair); t[0].add(tok)
    for t in terms:
        toks = sorted(t[0])
        while len(toks) > 1:
            nodes.append((toks[0], toks[1])); toks = [('node', len(nodes) - 1, True)] + toks[2:]
        t[0] = toks
    gates = []; nid = {}
    def lit(tok): return 2 * (tok[1] + 1) + (not tok[2]) if tok[0] == 'lit' else 2 * nid[tok[1]]
    for k, (a, b) in enumerate(nodes):
        gates.append(('AND', lit(a), lit(b))); nid[k] = n + len(gates)
    outs = []
    for j in range(m):
        acc = 0
        for toks, os_ in terms:
            if j not in os_: continue
            l = lit(toks[0]) if toks else 1
            if acc == 0: acc = l
            elif acc == 1: acc = l ^ 1
            elif l == 1: acc ^= 1
            else: gates.append(('XOR', acc, l)); acc = 2 * (n + len(gates))
        outs.append(acc)
    return n, m, gates, outs

def eval_gl(n, m, gates, outs, x):
    v = [0] + list(x)
    for g, a, b in gates:
        va, vb = v[a >> 1] ^ (a & 1), v[b >> 1] ^ (b & 1)
        v.append(va & vb if g == 'AND' else va ^ vb)
    return [v[o >> 1] ^ (o & 1) for o in outs]

def gl_to_circuit(n, m, gates, outs, direct=0):
    # linear form of every node: (frozenset of basis ids, const); basis = PIs (1..n) and AND nodes
    lin = {0: (frozenset(), 0)}
    for i in range(1, n + 1): lin[i] = (frozenset([i]), 0)
    def litform(l):
        s, c = lin[l >> 1]; return s, c ^ (l & 1)
    ands = []
    for k, (g, a, b) in enumerate(gates):
        nid = n + 1 + k
        if g == 'AND': lin[nid] = (frozenset([nid]), 0); ands.append((nid, litform(a), litform(b)))
        else:
            (sa, ca), (sb, cb) = litform(a), litform(b); lin[nid] = (sa ^ sb, ca ^ cb)
    outforms = [litform(o) for o in outs]
    used_by_and = set().union(*[fa[0] | fb[0] for _, fa, fb in ands]) if ands else set()
    nout = {nid: sum(nid in f[0] for f in outforms) for nid, _, _ in ands}
    is_direct = {nid for nid, _, _ in ands if nid not in used_by_and and nout[nid] <= direct}
    q = {i: i - 1 for i in range(1, n + 1)}
    for nid, _, _ in ands:
        if nid not in is_direct: q[nid] = n + m + len([1 for k in q if k > n])
    nq = n + m + sum(1 for k in q if k > n)

    def prep(fa, fb):
        """CNOT/X sequence putting linear forms fa, fb on two distinct qubits; returns (ops, qa, qb) or a constant."""
        (sa, ca), (sb, cb) = fa, fb
        if not sa or not sb or sa == sb: raise ValueError('degenerate AND (constant/duplicate fanin)')
        if sa < sb: sb, cb = sb - sa, cb ^ ca ^ 1          # A&(A^c^k) = A&~(c^k^1)... see below
        elif sb < sa: sa, ca = sa - sb, ca ^ cb ^ 1
        # identity: A & (A ^ C) = A & ~C, with C = (c-part, const) ; constants absorbed above
        ha = min(sa - sb); hb = min(sb - sa)
        ops = []
        for t in sorted(sa - {ha}): ops.append(('cx', q[t], q[ha]))
        if ca: ops.append(('x', q[ha]))
        for t in sorted(sb - {hb}): ops.append(('cx', q[t], q[hb]))
        if cb: ops.append(('x', q[hb]))
        return ops, q[ha], q[hb]
    # NB: the 'sa < sb' branch: B = A ^ C where A=(sa,ca), C=(sb-sa, cb^ca); A&B = A&~C -> const (cb^ca^1)
    def ccx(fa, fb, tgt):
        ops, a, b = prep(fa, fb); return ops + [('ccx', a, b, tgt)] + ops[::-1]
    compute = []
    for nid, fa, fb in ands:
        if nid not in is_direct: compute += ccx(fa, fb, q[nid])
    body = []
    forms = {nid: (fa, fb) for nid, fa, fb in ands}
    for j, (s, c) in enumerate(outforms):
        for t in sorted(s):
            if t in is_direct: body += ccx(*forms[t], n + j)
            else: body.append(('cx', q[t], n + j))
        if c: body.append(('x', n + j))
    return nq, compute + body + compute[::-1]

def count_ands(gates): return sum(g == 'AND' for g, _, _ in gates)
