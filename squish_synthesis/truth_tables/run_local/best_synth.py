"""Try synthesis variants for one ESOP and keep the lowest verified T-count circuit.
  stage 1: every variant (cse x multi x seeds) is verified exhaustively, then scored with the cheap pyzx pass
           teleport_reduce -> basic_optimization (same T as full_reduce+extract in our tests, ~10x faster)
  stage 2: the TOP best stage-1 variants get the expensive full_reduce -> extract -> full_optimize
Variants run in parallel (WORKERS env, default 4).  The best circuit so far is written to OUT after every result,
and a progress line per variant goes to OUT.log, so an interrupted run keeps what it found.
Usage: python3 best_synth.py ESOP.pla TRUTH.pla OUT.qasm [n_random=12] [top=3]"""
import sys, os, random, time
import multiprocessing as mp
import pyzx as zx
from synth import read_esop, read_truth, synth, verify, qasm

QUIZX = os.environ.get('QUIZX', os.path.expanduser('~/tools/quizx/target/release/quizx'))

def cheap(text):
    """stage-1 score. quizx full_simp+extract gives the same T as pyzx teleport_reduce+basic_optimization in all our
    tests (D27..S216), 100-200x faster; pyzx is the fallback when the quizx binary is absent."""
    tin = 7 * sum(l.startswith('ccx') for l in text.split('\n'))
    if os.path.exists(QUIZX):
        import tempfile, subprocess
        with tempfile.TemporaryDirectory() as d:
            open(f'{d}/in.qasm', 'w').write(text)
            subprocess.run([QUIZX, 'opt', '--full', f'{d}/in.qasm', '-o', f'{d}/out.qasm'], check=True)
            return zx.Circuit.from_qasm(open(f'{d}/out.qasm').read()).to_basic_gates().tcount(), tin
    c = zx.Circuit.from_qasm(text); g = zx.simplify.teleport_reduce(c.to_graph())
    return zx.optimize.basic_optimization(zx.Circuit.from_graph(g).to_basic_gates()).tcount(), tin

def full(text):
    g = zx.Circuit.from_qasm(text).to_graph(); zx.simplify.full_reduce(g)
    return zx.optimize.full_optimize(zx.extract_circuit(g).to_basic_gates()).tcount()

def job(a):
    stage, (cse, multi, seed), text = a
    t = time.time()
    r = cheap(text) if stage == 1 else (full(text), None)
    return stage, (cse, multi, seed), text, r, time.time() - t

if __name__ == '__main__':
    esop, truth, out = sys.argv[1:4]
    nr = int(sys.argv[4]) if len(sys.argv) > 4 else 12; top = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    workers = int(os.environ.get('WORKERS', 4))
    n, m, cubes = read_esop(esop); rows = read_truth(truth); t0 = time.time()
    big = len(cubes) > 60                       # no-cse variants never win on big ESOPs and are the slowest to reduce
    if os.path.exists(QUIZX): nr = max(nr, 100 if len(cubes) <= 30 else 50 if len(cubes) <= 120 else 25)   # scoring is ~free now
    elif len(cubes) > 120: nr = min(nr, 3)      # pyzx-only: huge ESOPs (S648) take ~0.5-1 h per variant
    variants = [(cse, multi, None) for cse in ((True,) if big else (True, False)) for multi in ('direct', 'anc')]
    variants += [(cse, multi, s) for s in range(nr) for cse, multi in ((True, 'direct'), (True, 'anc'))]
    texts = {}
    for v in variants:
        nq, gates = synth(n, m, cubes, v[0], v[1], random.Random(v[2]) if v[2] is not None else None)
        assert verify(n, m, nq, gates, rows), v
        texts.setdefault(qasm(nq, gates), v)          # drop duplicate circuits
    import ast, re                             # resume: variants already scored in OUT.log are not redone
    done1, done2 = {}, {}
    if os.path.exists(out + '.log'):
        for ln in open(out + '.log'):
            mm = re.match(r'stage(\d) (\(.*?\)) T=(\d+)(?: Tin=(\d+))?', ln)
            if mm: (done1 if mm[1] == '1' else done2)[ast.literal_eval(mm[2])] = (int(mm[3]), int(mm[4] or 0))
    log = open(out + '.log', 'a'); best = None; s1 = []; tin = {}
    def keep(T, v, text, how):
        global best
        if best is None or T < best[0]:
            best = (T, v, how); open(out + '.tmp', 'w').write(text); os.replace(out + '.tmp', out)
    byv = {v: t for t, v in texts.items()}
    for v, (T, ti) in done1.items():
        if v in byv: s1.append((T, v, byv[v])); tin[v] = ti
    if os.path.exists(out):
        for v, (T, _) in list(done1.items()) + list(done2.items()):
            if v in byv and (best is None or T < best[0]): best = (T, v, 'resumed')
    with mp.Pool(workers) as pool:
        for stage, v, text, (T, ti), dt in pool.imap_unordered(job, [(1, v, t) for t, v in texts.items() if v not in done1]):
            s1.append((T, v, text)); tin[v] = ti; keep(T, v, text, 'teleport')
            print(f'stage1 {v} T={T} Tin={ti} {dt:.0f}s', file=log, flush=True)
        s1.sort(key=lambda r: r[0])
        for v, (T, _) in done2.items(): tin.setdefault(v, 0)
        for stage, v, text, (T, _), dt in pool.imap_unordered(job, [(2, v, t) for _, v, t in s1[:top] if v not in done2]):
            keep(T, v, text, 'full_optimize')
            print(f'stage2 {v} T={T} {dt:.0f}s', file=log, flush=True)
    T, (cse, multi, seed), how = best
    det = {(v[0], v[1]): t for t, v, _ in s1 if v[2] is None}
    print(f'{out.split("/")[-1][:-5]},tcount_zx={T},tcount_in={tin[(cse, multi, seed)]},cse={cse},multi={multi},seed={seed},'
          f'via={how},variants={len(texts)},deterministic_teleport={det},secs={time.time()-t0:.0f}', flush=True)
