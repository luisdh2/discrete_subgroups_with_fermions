"""Multi-output 'affine ESOP' by SAT: f_j = XOR_c [o_cj] AND_l (k_cl XOR <s_cl, x>), i.e. cubes whose literals are
parities of inputs (computed with CNOTs only, no T gates).  Cost = number of 2-input ANDs = sum_c (literals_c - 1),
the Toffoli count of the cube network; minimized directly (cardinality), then cubes are only a cap.
Don't-care rows are skipped.  Output: .esopx file, one cube per line:  outmask | lit ; lit ; ...  with lit = [~]i+j+k.
Usage: python3 esop_affine_sat.py IN.pla OUT.esopx K Lmax secs_per_call [start_bound]"""
import sys, time, threading
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from esop_sat import read_fr

def main():
    src, dst = sys.argv[1], sys.argv[2]; K, L = int(sys.argv[3]), int(sys.argv[4]); secs = float(sys.argv[5])
    n, m, rows = read_fr(src); P = IDPool(); cl = []
    s = lambda c, l, i: P.id(('s', c, l, i)); k = lambda c, l: P.id(('k', c, l)); u = lambda c, l: P.id(('u', c, l))
    o = lambda c, j: P.id(('o', c, j)); cu = lambda c: P.id(('cu', c))
    for c in range(K):
        for l in range(L):
            # unused slot: s = 0, k = 1 (literal constant 1); used slot: some s set
            for i in range(n): cl.append([u(c, l), -s(c, l, i)])
            cl.append([u(c, l), k(c, l)])
            cl.append([-u(c, l)] + [s(c, l, i) for i in range(n)])
            if l: cl.append([-u(c, l), u(c, l - 1)])
            if l: # literals in slots ordered by first differing s (weak symmetry breaking: lowest set index nondecreasing not enforced)
                pass
        cl.append([-cu(c)] + [o(c, j) for j in range(m)])
        for j in range(m): cl.append([-o(c, j), cu(c)])
        if c: cl.append([-cu(c), cu(c - 1)])
        for l in range(L): cl.append([-u(c, l), cu(c)])
    for mi, (x, y) in enumerate(rows):
        ones = [i for i in range(n) if x[i] == '1']
        cv = []
        for c in range(K):
            lits = []
            for l in range(L):
                acc = k(c, l)                        # v = k XOR (XOR_{i in ones} s_i)
                for i in ones:
                    z = P.id(('v', c, l, mi, i))
                    cl += [[-z, acc, s(c, l, i)], [-z, -acc, -s(c, l, i)], [z, -acc, s(c, l, i)], [z, acc, -s(c, l, i)]]
                    acc = z
                lits.append(acc)
            a = P.id(('cube', c, mi))                # a = AND lits
            for v in lits: cl.append([-a, v])
            cl.append([a] + [-v for v in lits])
            cv.append(a)
        for j in range(m):
            if y[j] == '-': continue
            t = [P.id(('t', c, mi, j)) for c in range(K)]
            for c in range(K): cl += [[-t[c], cv[c]], [-t[c], o(c, j)], [t[c], -cv[c], -o(c, j)]]
            acc = t[0]
            for c in range(1, K):
                z = P.id(('x', c, mi, j)); cl += [[-z, acc, t[c]], [-z, -acc, -t[c]], [z, -acc, t[c]], [z, acc, -t[c]]]; acc = z
            cl.append([acc] if y[j] == '1' else [-acc])
    S = Solver(name='glucose4', bootstrap_with=cl); t0 = time.time()
    def run(assum, sec):
        tm = threading.Timer(sec, S.interrupt); tm.start(); r = S.solve_limited(assumptions=assum, expect_interrupt=True)
        tm.cancel(); S.clear_interrupt(); return r
    ands = [u(c, l) for c in range(K) for l in range(1, L)]
    def decode(M):
        M = set(v for v in M if v > 0); cubes = []
        for c in range(K):
            outs = ''.join('1' if o(c, j) in M else '0' for j in range(m))
            if '1' not in outs: continue
            lits = [('' if k(c, l) not in M else '~') + '+'.join(str(i) for i in range(n) if s(c, l, i) in M)
                    for l in range(L) if u(c, l) in M]
            cubes.append((outs, lits))
        return cubes
    # literal value = k XOR parity; we print '~' when k = 1 (complemented parity)
    top = P.top; best = None; status = 'timeout'
    bound = int(sys.argv[6]) if len(sys.argv) > 6 else None     # e.g. #ANDs of the plain ESOP: search strictly below
    if bound is None:
        r = run([], secs * 4)
        if r is not True: print(f'{src}: no affine ESOP with K={K}, L={L} ({r})'); return
        best = decode(S.get_model()); cost = sum(max(0, len(ls) - 1) for _, ls in best)
    else:
        cost = bound
    while cost > 0:
        enc = CardEnc.atmost(ands, bound=cost - 1, top_id=top, encoding=EncType.seqcounter); top = max(top, enc.nv) + 1; sel = top
        for c_ in enc.clauses: S.add_clause(c_ + [-sel])
        r = run([sel], secs)
        if r is True:
            best = decode(S.get_model()); cost = sum(max(0, len(ls) - 1) for _, ls in best)
        else:
            status = 'optimal' if r is False else 'timeout'; break
    if best is None: print(f'{src}: no affine ESOP below {bound} ANDs ({status}), {time.time()-t0:.0f}s'); return
    with open(dst, 'w') as f:
        f.write(f'# {src}: {len(best)} cubes, {cost} ANDs ({status}, K<={K}, L<={L}), {time.time()-t0:.0f}s\n.i {n}\n.o {m}\n')
        for outs, lits in best: f.write(outs + ' | ' + ' ; '.join(lits) + '\n')
    print(f'{src}: affine {len(best)} cubes, {cost} ANDs ({status}), {time.time()-t0:.0f}s', flush=True)

main()
