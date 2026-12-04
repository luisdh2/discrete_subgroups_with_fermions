"""Exact / anytime multi-output ESOP minimization with don't cares, by SAT (python-sat, Glucose4).

Model: K cube slots; cube c has literal vars a[c,i] (x_i appears), b[c,i] (polarity, 1 = positive), output vars o[c,j].
For every care minterm m and output j:  XOR_c (cube_c(m) AND o[c,j]) = f_j(m).  Slots are ordered (used[c] -> used[c-1])
so K' < K cubes is tested with the assumption not used[K'].  After the minimum cube count, the number of literals is
minimized with a cardinality bound (fewer literals = fewer Toffolis).
Usage: python3 esop_sat.py IN.pla OUT.pla [Kmax] [seconds_per_call] [warm_start_esop.pla]
"""
import sys, time, threading, itertools as it
from synth import read_esop
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

def read_fr(path):
    n = m = None; rows = []
    for ln in open(path):
        ln = ln.split('#')[0].strip()
        if not ln: continue
        if ln.startswith('.i '): n = int(ln.split()[1])
        elif ln.startswith('.o '): m = int(ln.split()[1])
        elif ln[0] in '01-':
            x, y = ln.split()
            if set(y) == {'-'}: continue
            rows.append((x, y))
    return n, m, rows

def build(n, m, rows, K):
    P = IDPool(); cl = []
    a = lambda c, i: P.id(('a', c, i)); b = lambda c, i: P.id(('b', c, i))
    o = lambda c, j: P.id(('o', c, j)); u = lambda c: P.id(('u', c))
    r1 = lambda c, i: P.id(('r1', c, i)); r0 = lambda c, i: P.id(('r0', c, i))
    for c in range(K):
        for i in range(n):
            cl.append([a(c, i), -b(c, i)])                        # absent literal -> b = 0 (symmetry)
            cl += [[-r1(c, i), a(c, i)], [-r1(c, i), -b(c, i)], [r1(c, i), -a(c, i), b(c, i)]]   # r1 = a & ~b (rejects x_i=1)
            cl += [[-r0(c, i), a(c, i)], [-r0(c, i), b(c, i)], [r0(c, i), -a(c, i), -b(c, i)]]   # r0 = a & b  (rejects x_i=0)
        cl.append([-u(c)] + [o(c, j) for j in range(m)])
        for j in range(m): cl.append([-o(c, j), u(c)])
        if c: cl.append([-u(c), u(c - 1)])
    # symmetry breaking: cube slots in lexicographically non-increasing order of (o, a, b) bit vectors
    vec = lambda c: [o(c, j) for j in range(m)] + [v for i in range(n) for v in (a(c, i), b(c, i))]
    for c in range(K - 1):
        x, y = vec(c), vec(c + 1); e_prev = None
        for k in range(len(x)):
            pre = [] if e_prev is None else [-e_prev]
            cl.append(pre + [x[k], -y[k]])                       # prefix equal -> y[k] <= x[k]
            if k < len(x) - 1:
                e = P.id(('lex', c, k))
                cl.append(pre + [e, x[k], y[k]]); cl.append(pre + [e, -x[k], -y[k]])
                e_prev = e
    for mi, (x, y) in enumerate(rows):
        s = lambda c: P.id(('s', c, mi))
        for c in range(K):
            rej = [r1(c, i) if x[i] == '1' else r0(c, i) for i in range(n) if x[i] in '01']
            for r in rej: cl.append([-s(c), -r])
            cl.append([s(c)] + rej)
        for j in range(m):
            if y[j] == '-': continue
            t = [P.id(('t', c, mi, j)) for c in range(K)]
            for c in range(K):
                cl += [[-t[c], s(c)], [-t[c], o(c, j)], [t[c], -s(c), -o(c, j)]]
            acc = t[0]
            for c in range(1, K):                                  # Tseitin XOR chain
                z = P.id(('x', c, mi, j))
                cl += [[-z, acc, t[c]], [-z, -acc, -t[c]], [z, -acc, t[c]], [z, acc, -t[c]]]
                acc = z
            cl.append([acc] if y[j] == '1' else [-acc])
    return P, cl, a, b, o, u

def solve(S, assumptions, secs):
    timer = threading.Timer(secs, S.interrupt); timer.start()
    r = S.solve_limited(assumptions=assumptions, expect_interrupt=True)
    timer.cancel(); S.clear_interrupt(); return r

def extract(model, n, m, K, a, b, o):
    M = set(v for v in model if v > 0); cubes = []
    for c in range(K):
        outs = ''.join('1' if o(c, j) in M else '0' for j in range(m))
        if '1' not in outs: continue
        inp = ''.join(('1' if b(c, i) in M else '0') if a(c, i) in M else '-' for i in range(n))
        cubes.append((inp, outs))
    return cubes

def verify(n, m, rows, cubes):
    for x, y in rows:
        v = [0]*m
        for inp, outs in cubes:
            if all(ch == '-' or ch == xi for ch, xi in zip(inp, x)):
                v = [vi ^ int(oi) for vi, oi in zip(v, outs)]
        assert all(yj == '-' or int(yj) == vj for yj, vj in zip(y, v)), (x, y, v)

def main():
    src, dst = sys.argv[1], sys.argv[2]
    Kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    secs = float(sys.argv[4]) if len(sys.argv) > 4 else 300
    n, m, rows = read_fr(src); t0 = time.time()
    P, cl, a, b, o, u = build(n, m, rows, Kmax)
    S = Solver(name='glucose4', bootstrap_with=cl)
    if len(sys.argv) > 5:                      # warm start: phases from an existing ESOP (e.g. exorcism)
        from synth import read_esop
        st = read_esop(sys.argv[5])[2]; ph = []
        for c in range(Kmax):
            cube = st[c] if c < len(st) else None
            for i in range(n):
                ch = cube[0][i] if cube else '-'
                ph += [a(c, i) if ch != '-' else -a(c, i), b(c, i) if ch == '1' else -b(c, i)]
            for j in range(m): ph.append(o(c, j) if cube and cube[1][j] == '1' else -o(c, j))
            ph.append(u(c) if cube else -u(c))
        S.set_phases(ph)
    warm = len(sys.argv) > 5
    r = solve(S, [], secs if warm else secs * 4)
    if r:
        best = extract(S.get_model(), n, m, Kmax, a, b, o)
    elif warm:                                  # fall back to the (verified) starting ESOP and try to go below it
        best = [c for c in read_esop(sys.argv[5])[2]]; verify(n, m, rows, best)
    else:
        print(f'{src}: no solution with K<={Kmax} ({r})'); return
    status = 'heuristic'
    while True:
        k = len(best) - 1
        r = solve(S, [-u(k)], secs)
        if r is True: best = extract(S.get_model(), n, m, Kmax, a, b, o)
        else: status = 'optimal' if r is False else 'timeout'; break
    K = len(best)
    lits = [a(c, i) for c in range(Kmax) for i in range(n)]
    nl = sum(ch != '-' for inp, _ in best for ch in inp)
    top = P.top
    while nl > 0:
        enc = CardEnc.atmost(lits, bound=nl - 1, top_id=top, encoding=EncType.seqcounter)
        top = max(top, enc.nv)
        sel = top + 1; top += 1
        for c_ in enc.clauses: S.add_clause(c_ + [-sel])
        r = solve(S, [-u(K), sel], secs)
        if r is True:
            best = extract(S.get_model(), n, m, Kmax, a, b, o); nl = sum(ch != '-' for inp, _ in best for ch in inp)
        else: break
    verify(n, m, rows, best)
    with open(dst, 'w') as f:
        f.write(f'# from {src}: {len(best)} cubes ({status}), {nl} literals, {time.time()-t0:.0f}s\n')
        f.write(f'.i {n}\n.o {m}\n.type esop\n.p {len(best)}\n' + ''.join(f'{i} {o_}\n' for i, o_ in best) + '.e\n')
    print(f'{src}: {len(best)} cubes ({status}), {nl} literals, {time.time()-t0:.0f}s', flush=True)

# ---------------- parallel portfolio (WORKERS > 1): each round tries several target cube counts at once ----------------
def _phases(n, m, K, st, a, b, o, u):
    ph = []
    for c in range(K):
        cube = st[c] if c < len(st) else None
        for i in range(n):
            ch = cube[0][i] if cube else '-'
            ph += [a(c, i) if ch != '-' else -a(c, i), b(c, i) if ch == '1' else -b(c, i)]
        for j in range(m): ph.append(o(c, j) if cube and cube[1][j] == '1' else -o(c, j))
        ph.append(u(c) if cube else -u(c))
    return ph

def _attempt(args):
    """One independent SAT call: K cube slots, optional literal bound; returns (K, litbound, status, cubes)."""
    n, m, rows, K, litb, st, secs = args
    P, cl, a, b, o, u = build(n, m, rows, K)
    S = Solver(name='glucose4', bootstrap_with=cl)
    if litb is not None:
        enc = CardEnc.atmost([a(c, i) for c in range(K) for i in range(n)], bound=litb, top_id=P.top, encoding=EncType.seqcounter)
        for c_ in enc.clauses: S.add_clause(c_)
    S.set_phases(_phases(n, m, K, st, a, b, o, u))
    r = solve(S, [], secs)
    cubes = extract(S.get_model(), n, m, K, a, b, o) if r else None
    S.delete(); return K, litb, r, cubes

def main_parallel(W):
    import multiprocessing as mp
    src, dst = sys.argv[1], sys.argv[2]
    secs = float(sys.argv[4]) if len(sys.argv) > 4 else 300
    n, m, rows = read_fr(src); t0 = time.time()
    best = read_esop(sys.argv[5])[2]; verify(n, m, rows, best)
    lb = 1; status = 'timeout'; nlits = lambda cs: sum(ch != '-' for inp, _ in cs for ch in inp)
    with mp.Pool(W) as pool:
        while True:                                            # cube-count rounds
            K0 = len(best); steps = [1, 2, 4, 7, 11, 16, 24, 32][:W]
            targets = sorted({K0 - d for d in steps if K0 - d >= lb}, reverse=True)
            if not targets: status = 'optimal'; break
            found = None
            for K, _, r, cubes in pool.imap_unordered(_attempt, [(n, m, rows, K, None, best, secs) for K in targets]):
                if r is False: lb = max(lb, K + 1)
                if r and (found is None or len(cubes) < len(found)): found = cubes
            if found: verify(n, m, rows, found); best = found
            elif lb >= K0: status = 'optimal'; break
            else: break
        K = len(best)
        while True:                                            # literal rounds at fixed K
            nl = nlits(best); targets = sorted({nl - d for d in (1, 2, 4, 8, 12, 16, 24, 32)[:W] if nl - d >= 0}, reverse=True)
            if not targets: break
            found = None
            for _, lb_, r, cubes in pool.imap_unordered(_attempt, [(n, m, rows, K, t, best, secs) for t in targets]):
                if r and (found is None or nlits(cubes) < nlits(found)): found = cubes
            if not found: break
            verify(n, m, rows, found); best = found
    nl = nlits(best)
    with open(dst, 'w') as f:
        f.write(f'# from {src}: {len(best)} cubes ({status}, parallel x{W}), {nl} literals, {time.time()-t0:.0f}s\n')
        f.write(f'.i {n}\n.o {m}\n.type esop\n.p {len(best)}\n' + ''.join(f'{i} {o_}\n' for i, o_ in best) + '.e\n')
    print(f'{src}: {len(best)} cubes ({status}, parallel x{W}), {nl} literals, {time.time()-t0:.0f}s', flush=True)

if __name__ == "__main__":
    import os
    W = int(os.environ.get('WORKERS', 1))
    if W > 1 and len(sys.argv) > 5: main_parallel(W)
    else: main()
