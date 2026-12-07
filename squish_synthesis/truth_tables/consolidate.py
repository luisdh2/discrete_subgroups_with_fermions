"""Pick the best circuit per table across every source, with independent checks.

Layout: final/cands/NAME/SOURCE.qasm  (unoptimized X/CX/CCX circuits from pipeline, mockturtle runs, ...)
For each candidate:
  1. simulate on every care row of pla/NAME.pla: outputs correct, inputs unchanged, ancillas back to 0
  2. quizx opt --full -> T  (optimized circuit kept as final/cands/NAME/SOURCE.qz.qasm)
  3. pyzx full_reduce + extract + full_optimize -> T, only if it finishes within PYZX_SECS (default 1800)
Writes final/summary.csv (all candidates) and final/best/NAME.qasm (+ .zx.qasm, the optimized circuit that achieves the T).
Usage: python3 consolidate.py [NAME ...]   (WORKERS env, default 8; TOP env = pyzx-full only on the TOP best-by-quizx per table, default 2; TT env = truth-table dir, default run_local/pla)
"""
import sys, os, re, glob, subprocess, time, shutil, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
TT = os.environ.get('TT', os.path.join(HERE, 'run_local', 'pla'))
QUIZX = os.environ.get('QUIZX', os.path.expanduser('~/tools/quizx/target/release/quizx'))
PYZX_SECS = float(os.environ.get('PYZX_SECS', 1800))
FINAL = os.path.join(HERE, 'final')

def parse(text):
    nq = int(re.search(r'qreg q\[(\d+)\]', text)[1]); gates = []
    for l in text.split('\n'):
        q = [int(x) for x in re.findall(r'q\[(\d+)\]', l)]
        if l.startswith('x '): gates.append(('x', q[0]))
        elif l.startswith('cx '): gates.append(('cx', q[0], q[1]))
        elif l.startswith('ccx '): gates.append(('ccx', q[0], q[1], q[2]))
        elif l.strip() and not l.startswith(('OPENQASM', 'include', 'qreg')): raise ValueError('unexpected gate: ' + l)
    return nq, gates

def failures(nq, gates, rows, n, m):
    from synth import simulate
    bad = 0
    for x, y in rows:
        s = simulate(nq, gates, x)
        if s[:n] != list(x) or any(s[n + m:]) or any(c != '-' and int(c) != s[n + j] for j, c in enumerate(y)): bad += 1
    return bad

def tcount(path):
    import pyzx as zx
    return zx.Circuit.from_qasm(open(path).read()).to_basic_gates().tcount()

def pyzx_full(src, dst):
    import pyzx as zx
    g = zx.Circuit.from_qasm(open(src).read()).to_graph(); zx.simplify.full_reduce(g)
    c = zx.optimize.full_optimize(zx.extract_circuit(g).to_basic_gates())
    open(dst, 'w').write(c.to_qasm()); return c.tcount()

def score(args):
    name, qf = args[:2]; base = qf[:-5]; t0 = time.time()
    if len(args) > 2 and not args[2]: return score_no_pyzx((name, qf))
    from synth import read_truth
    rows = read_truth(os.path.join(TT, name + '.pla')); n, m = len(rows[0][0]), len(rows[0][1])
    nq, gates = parse(open(qf).read())
    bad = failures(nq, gates, rows, n, m)
    subprocess.run([QUIZX, 'opt', '--full', qf, '-o', base + '.qz.qasm'], check=True, capture_output=True)
    tq = tcount(base + '.qz.qasm'); tf = None
    p = subprocess.run([sys.executable, __file__, '--pyzx', qf, base + '.pz.qasm'], capture_output=True, text=True,
                       timeout=None if PYZX_SECS <= 0 else PYZX_SECS) if PYZX_SECS > 0 else None
    if p and p.returncode == 0 and p.stdout.strip(): tf = int(p.stdout.split()[-1])
    return dict(name=name, src=os.path.basename(base), qubits=nq, ccx=sum(g[0] == 'ccx' for g in gates),
                fails=bad, rows=len(rows), T_quizx=tq, T_pyzx=tf, secs=round(time.time() - t0))

def safe_score(args):
    try: return score(args)
    except subprocess.TimeoutExpired:
        r = score_no_pyzx(args); return r
    except Exception as e:
        return dict(name=args[0], src=os.path.basename(args[1])[:-5], error=repr(e))

def score_no_pyzx(args):
    global PYZX_SECS
    old = PYZX_SECS; PYZX_SECS = 0
    try: return score(args)
    finally: PYZX_SECS = old

if __name__ == '__main__':
    if sys.argv[1:2] == ['--pyzx']:
        print(pyzx_full(sys.argv[2], sys.argv[3])); sys.exit(0)
    names = sys.argv[1:] or sorted(os.listdir(os.path.join(FINAL, 'cands')))
    jobs = [(nm, q) for nm in names for q in sorted(glob.glob(os.path.join(FINAL, 'cands', nm, '*.qasm')))
            if not q.endswith(('.qz.qasm', '.pz.qasm'))]
    W = int(os.environ.get('WORKERS', 8)); TOP = int(os.environ.get('TOP', 2)); res = []
    with mp.Pool(W) as pool:                     # phase 1: verify + quizx on every candidate
        for r in pool.imap_unordered(safe_score, [(nm, q, False) for nm, q in jobs]):
            res.append(r); print(r, flush=True)
        top = []                                 # phase 2: pyzx full on the TOP best verified candidates per table
        for nm in names:
            ok = sorted([r for r in res if r['name'] == nm and 'error' not in r and r['fails'] == 0], key=lambda r: r['T_quizx'])
            top += [(nm, os.path.join(FINAL, 'cands', nm, r['src'] + '.qasm'), True) for r in ok[:TOP]]
        res = [r for r in res if (r['name'], os.path.join(FINAL, 'cands', r['name'], r['src'] + '.qasm'), True) not in top]
        for r in pool.imap_unordered(safe_score, top):
            res.append(r); print(r, flush=True)
    os.makedirs(os.path.join(FINAL, 'best'), exist_ok=True)
    cols = ['name', 'src', 'qubits', 'ccx', 'fails', 'rows', 'T_quizx', 'T_pyzx', 'secs', 'error']
    with open(os.path.join(FINAL, 'summary.csv'), 'w') as f:
        f.write(','.join(cols) + '\n')
        for r in sorted(res, key=lambda r: (r['name'], r['src'])): f.write(','.join(str(r.get(c, '')) for c in cols) + '\n')
    print('\nBEST (verified candidates only; T = min over quizx and pyzx-full):')
    for nm in names:
        ok = [r for r in res if r['name'] == nm and 'error' not in r and r['fails'] == 0]
        if not ok: print(f'{nm:18s} NO VERIFIED CANDIDATE'); continue
        T = lambda r: min(t for t in (r['T_quizx'], r['T_pyzx']) if t is not None)
        b = min(ok, key=lambda r: (T(r), r['qubits']))
        how = 'pz' if b['T_pyzx'] is not None and b['T_pyzx'] <= b['T_quizx'] else 'qz'
        d = os.path.join(FINAL, 'cands', nm)
        shutil.copy(os.path.join(d, b['src'] + '.qasm'), os.path.join(FINAL, 'best', nm + '.qasm'))
        shutil.copy(os.path.join(d, f"{b['src']}.{how}.qasm"), os.path.join(FINAL, 'best', nm + '.zx.qasm'))
        print(f"{nm:18s} T={T(b):5d} from {b['src']} ({how}) qubits={b['qubits']} ccx={b['ccx']} "
              f"[{len(ok)} verified candidates]", flush=True)
