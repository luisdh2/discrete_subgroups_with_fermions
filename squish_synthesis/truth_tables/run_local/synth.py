"""ESOP (.pla, type esop) -> reversible X/CX/CCX circuit (OpenQASM 2), Bennett style:
  compute AND nodes -> XOR each cube into its outputs -> uncompute.
Options (searched by best_synth.py):
  cse   : greedy common-pair extraction of AND nodes across cubes (else every cube is its own chain)
  multi : 'anc'    -> a multi-output cube is computed once into an ancilla and CNOT-ed to each output
          'direct' -> its last AND is a CCX into every output (no ancilla, more Toffolis)
  rng   : random cube order / tie-breaking / chain order (None = deterministic)
Qubits: inputs x_1..x_n = q[0..n-1], outputs q[n..n+m-1], ancillas after.
Usage: python3 synth.py ESOP.pla TRUTH.pla OUT.qasm
"""
import sys, collections, itertools as it, random

def read_esop(path):
    n = m = None; cubes = []
    for ln in open(path):
        ln = ln.split('#')[0].strip()
        if ln.startswith('.i '): n = int(ln.split()[1])
        elif ln.startswith('.o '): m = int(ln.split()[1])
        elif ln and ln[0] in '01-':
            a, b = ln.split(); cubes.append((a, b))
    return n, m, cubes

def synth(n, m, cubes, cse=True, multi='anc', rng=None):
    cubes = list(cubes)
    if rng: rng.shuffle(cubes)
    terms = [[set(('lit', i, ch == '1') for i, ch in enumerate(a) if ch != '-'), [j for j, ch in enumerate(b) if ch == '1']]
             for a, b in cubes]
    nodes = []
    while cse:
        cnt = collections.Counter()
        for toks, outs in terms:
            if len(toks) >= 2:
                for p in it.combinations(sorted(toks), 2): cnt[p] += 1
        if not cnt: break
        top = max(cnt.values())
        if top < 2: break
        best = [p for p, c in cnt.items() if c == top]
        pair = rng.choice(sorted(best)) if rng else sorted(best)[0]
        nodes.append(pair); tok = ('node', len(nodes) - 1, True)
        for t in terms:
            if pair[0] in t[0] and pair[1] in t[0]:
                t[0] -= set(pair); t[0].add(tok)
    final = []
    for toks, outs in terms:
        toks = sorted(toks)
        if rng: rng.shuffle(toks)
        if not toks: final.append((None, None, outs)); continue
        keep2 = multi == 'direct' or len(outs) == 1
        while len(toks) > 2 or (len(toks) == 2 and not keep2):
            nodes.append((toks[0], toks[1])); toks = [('node', len(nodes) - 1, True)] + toks[2:]
        final.append((toks[0], toks[1] if len(toks) == 2 else None, outs))
    anc = {k: n + m + k for k in range(len(nodes))}
    def ctrl(tok):
        return (tok[1], not tok[2]) if tok[0] == 'lit' else (anc[tok[1]], False)
    def ccx(t1, t2, tgt):
        (a, fa), (b, fb) = ctrl(t1), ctrl(t2)
        pre = [('x', a)] * fa + [('x', b)] * fb
        return pre + [('ccx', a, b, tgt)] + pre[::-1]
    compute = []
    for k, (t1, t2) in enumerate(nodes): compute += ccx(t1, t2, anc[k])
    body = []
    for op1, op2, outs in final:
        for j in outs:
            tgt = n + j
            if op1 is None: body.append(('x', tgt))
            elif op2 is None:
                q, f = ctrl(op1); body.append(('cx', q, tgt))
                if f: body.append(('x', tgt))
            else: body += ccx(op1, op2, tgt)
    return n + m + len(nodes), compute + body + compute[::-1]

def simulate(nq, gates, x):
    s = list(x) + [0] * (nq - len(x))
    for g in gates:
        if g[0] == 'x': s[g[1]] ^= 1
        elif g[0] == 'cx': s[g[2]] ^= s[g[1]]
        else: s[g[3]] ^= s[g[1]] & s[g[2]]
    return s

def read_truth(path):
    rows = []
    for ln in open(path):
        ln = ln.split('#')[0].strip()
        if not ln or ln[0] not in '01-': continue
        x, y = ln.split()
        if set(y) != {'-'}: rows.append(([int(c) for c in x], y))
    return rows

def verify(n, m, nq, gates, rows):
    for x, y in rows:
        s = simulate(nq, gates, x)
        if not (all(yc == '-' or int(yc) == s[n + j] for j, yc in enumerate(y)) and not any(s[n + m:])): return False
    return True

def qasm(nq, gates):
    out = [f'OPENQASM 2.0;\ninclude "qelib1.inc";\nqreg q[{nq}];']
    for g in gates:
        out.append(f'x q[{g[1]}];' if g[0] == 'x' else f'cx q[{g[1]}], q[{g[2]}];' if g[0] == 'cx' else f'ccx q[{g[1]}], q[{g[2]}], q[{g[3]}];')
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    esop, truth, out = sys.argv[1:4]
    n, m, cubes = read_esop(esop); rows = read_truth(truth)
    nq, gates = synth(n, m, cubes)
    assert verify(n, m, nq, gates, rows)
    open(out, 'w').write(qasm(nq, gates))
    print(f'{out}: qubits={nq} ccx={sum(g[0]=="ccx" for g in gates)} verified on {len(rows)} rows')
