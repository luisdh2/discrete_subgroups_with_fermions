"""Fallback check for optimized Clifford+T circuits that pyzx could not prove equal: sparse state-vector simulation on
care-row basis inputs (inputs on q[0..n-1], ancillas/outputs |0>).  The optimized circuit must map |x,0> to a single basis
state (up to phase) equal to the specified outputs (don't cares free), inputs restored, ancillas clean.
Usage: python3 final/sparse_check.py OPT.qasm SPEC.pla [NROWS|all] [MAXTERMS]"""
import sys, re, random, math, cmath
def load(p):
    ops = []; nq = 0
    for l in open(p):
        l = l.strip()
        if not l or l.startswith(('OPENQASM', 'include')): continue
        m = re.match(r'qreg \w+\[(\d+)\];', l)
        if m: nq = int(m[1]); continue
        g, rest = l.split(None, 1); qs = [int(x) for x in re.findall(r'\[(\d+)\]', rest)]
        a = None
        m = re.match(r'rz\((.*)\)', g)
        if m: a = eval(m[1].replace('pi', 'math.pi')); g = 'rz'
        ops.append((g, qs, a))
    return nq, ops
def run(nq, ops, s0, cap):
    st = {s0: 1 + 0j}; r2 = 1 / math.sqrt(2); peak = 1
    for g, q, a in ops:
        if g == 'x': st = {s ^ (1 << q[0]): v for s, v in st.items()}
        elif g == 'z': st = {s: (-v if s >> q[0] & 1 else v) for s, v in st.items()}
        elif g == 'cx': st = {(s ^ (1 << q[1]) if s >> q[0] & 1 else s): v for s, v in st.items()}
        elif g == 'cz': st = {s: (-v if (s >> q[0] & 1) and (s >> q[1] & 1) else v) for s, v in st.items()}
        elif g == 'swap':
            def sw(s):
                a_, b_ = s >> q[0] & 1, s >> q[1] & 1
                return s if a_ == b_ else s ^ (1 << q[0]) ^ (1 << q[1])
            st = {sw(s): v for s, v in st.items()}
        elif g == 'rz':
            e0, e1 = cmath.exp(-0.5j * a), cmath.exp(0.5j * a)
            st = {s: v * (e1 if s >> q[0] & 1 else e0) for s, v in st.items()}
        elif g == 'h':
            n = {}
            for s, v in st.items():
                b = s >> q[0] & 1; s0_ = s & ~(1 << q[0]); s1_ = s0_ | (1 << q[0])
                n[s0_] = n.get(s0_, 0) + v * r2; n[s1_] = n.get(s1_, 0) + (-v if b else v) * r2
            st = {s: v for s, v in n.items() if abs(v) > 1e-9}
        else: raise ValueError(g)
        peak = max(peak, len(st))
        if len(st) > cap: return None, peak
    return st, peak
if __name__ == '__main__':
    nq, ops = load(sys.argv[1]); rows = []
    for l in open(sys.argv[2]):
        m = re.match(r'^([01]+) ([01-]+)$', l.strip())
        if m: rows.append((m[1], m[2]))
    k = sys.argv[3] if len(sys.argv) > 3 else '20'; cap = int(sys.argv[4]) if len(sys.argv) > 4 else 2_000_000
    random.seed(0); sel = rows if k == 'all' else random.sample(rows, min(int(k), len(rows)))
    ni = len(rows[0][0]); no = len(rows[0][1]); bad = 0; pk = 0
    for a, b in sel:
        s0 = sum(1 << i for i, c in enumerate(a) if c == '1')
        st, peak = run(nq, ops, s0, cap); pk = max(pk, peak)
        if st is None: print('CAP', a, peak); sys.exit(2)
        (s, v), = [(s, v) for s, v in st.items() if abs(v) > 1e-6] if sum(abs(v) > 1e-6 for v in st.values()) == 1 else [(None, 0)]
        ok = s is not None and abs(abs(v) - 1) < 1e-6
        ok = ok and all((s >> i & 1) == (c == '1') for i, c in enumerate(a)) and all(c == '-' or (s >> (ni + j) & 1) == (c == '1') for j, c in enumerate(b)) and (s >> (ni + no)) == 0
        bad += not ok
    print(f'{len(sel)} rows, {bad} failing, peak terms {pk}')
