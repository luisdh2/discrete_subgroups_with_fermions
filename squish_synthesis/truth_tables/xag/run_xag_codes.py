"""mockturtle MC-optimized XAG -> Bennett circuit -> pyzx T-count, for one or more tables.
For each table NAME:
  fills : 'esop' = don't cares filled with the function of our best ESOP (scratchpad best/esop/NAME.best.pla)
          'zero' = don't cares (and invalid inputs) -> 0
  starts: esop fill: (a) our ESOP + greedy pair-CSE (as synth.py), (b) ABC AIG of the filled function,
          (c) ABC &exorcism ESOP of the filled function (+CSE);  zero fill: (b), (c)
  each start -> ./xag_mc (mockturtle MC passes, iterated) ; keep every result.
  circuits: direct in {0,1,99} (see xag_tools.gl_to_circuit), verified exhaustively vs the truth table,
            scored with best_synth.cheap (teleport_reduce); the TOP best get best_synth.full (full_reduce+extract+full_optimize).
Usage: python3 run_xag.py OUTDIR NAME [NAME ...]   (WORKERS env, default 4; TOP env, default 2)"""
import sys, os, subprocess, time, multiprocessing as mp, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
import xag_tools as X
from best_synth import cheap, full

TT = os.environ.get('TT', os.path.join(HERE, '..', 'run_local', 'pla'))
ESOPDIR = os.environ.get('ESOPDIR', '/tmp/claude-1000/-home-hlamm-Desktop-QC-fermion-primitives/'
                         '7a19dc61-65d6-40e8-b04e-63329faf95db/scratchpad/best/esop')
ABC = os.path.expanduser('~/tools/abc/abc')

def eval_esop(n, cubes, x):
    out = None
    for a, b in cubes:
        if all(c == '-' or int(c) == x[i] for i, c in enumerate(a)):
            v = [int(c) for c in b]; out = v if out is None else [p ^ q for p, q in zip(out, v)]
    return out or [0] * len(cubes[0][1])

def full_table(n, m, rows_all, fill, cubes):
    """complete truth table (list of output bit lists, index = input row as LSB-first-in-string order)."""
    tab = {}
    for x, y in rows_all: tab[tuple(x)] = y
    res = []
    for k in range(2 ** n):
        x = [(k >> (n - 1 - i)) & 1 for i in range(n)]          # string order: x[0] is first char
        y = tab.get(tuple(x), '-' * m)
        ev = eval_esop(n, cubes, x) if fill == 'esop' else [0] * m
        res.append((x, [int(c) if c != '-' else ev[j] for j, c in enumerate(y)]))
    return res

def write_fd_pla(path, n, m, table):
    with open(path, 'w') as f:
        f.write(f'.i {n}\n.o {m}\n.type fd\n')
        for x, y in table:
            if any(y): f.write(''.join(map(str, x)) + ' ' + ''.join(map(str, y)) + '\n')
        f.write('.e\n')

def read_all_rows(path):
    rows = []
    for ln in open(path):
        ln = ln.split('#')[0].strip()
        if ln and ln[0] in '01-': x, y = ln.split(); rows.append(([int(c) for c in x], y))
    return rows

def run_table(name, out):
    d = os.path.join(out, name); os.makedirs(d, exist_ok=True)
    rows = X.read_truth(os.path.join(TT, name + '.pla'))
    n, m, cubes = X.read_esop(os.path.join(ESOPDIR, name + '.best.pla'))
    assert all(set(x) <= {0, 1} for x, _ in read_all_rows(os.path.join(TT, name + '.pla')))
    starts = {}
    starts['esop-cse'] = X.esop_to_gl(n, m, cubes)
    for fill in ('esop', 'zero'):
        table = full_table(n, m, read_all_rows(os.path.join(TT, name + '.pla')), fill, cubes)
        pla = os.path.join(d, f'{fill}.pla'); write_fd_pla(pla, n, m, table)
        aig = os.path.join(d, f'{fill}.aig'); ex = os.path.join(d, f'{fill}.exor.pla')
        subprocess.run([ABC, '-c', f'read_pla {pla}; strash; dc2; &get -n; &deepsyn -T 20; &put; write_aiger {aig}; '
                        f'read_pla {pla}; strash; &get -n; &exorcism -Q 2 {ex}'], capture_output=True, check=True)
        starts[f'{fill}-aig'] = aig
        nn, mm, cc = X.read_esop(ex); starts[f'{fill}-exor'] = X.esop_to_gl(nn, mm, cc)
    res = {}
    for k, s in starts.items():
        if isinstance(s, tuple): src = os.path.join(d, k + '.in.gl'); X.write_gl(src, *s)
        else: src = s
        dst = os.path.join(d, k + '.mc.gl'); t = time.time()
        if os.path.exists(dst + '.ok'): line = open(dst + '.ok').read()          # resume: network already optimized
        else:
            p = subprocess.run([os.path.join(HERE, 'xag_mc'), src, dst], capture_output=True, text=True)
            if p.returncode != 0: print(f'WARNING xag_mc failed on {name}/{k} (code {p.returncode}); start skipped', flush=True); continue
            line = p.stdout.strip(); open(dst + '.ok', 'w').write(line)
        g = X.read_gl(dst)
        assert all(all(yc == '-' or int(yc) == v for yc, v in zip(y, X.eval_gl(*g, x))) for x, y in rows), (name, k)
        res[k] = dict(line=line, ands=X.count_ands(g[2]), secs=time.time() - t, gl=dst)
    return name, n, m, res

def score(a):
    key, text, stage = a; t = time.time()
    return key, (cheap(text)[0] if stage == 1 else full(text)), time.time() - t

if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:]; W = int(os.environ.get('WORKERS', 4)); TOP = int(os.environ.get('TOP', 2))
    summary = {}
    with mp.Pool(W) as pool:
        tabs = pool.starmap(run_table, [(nm, out) for nm in names])
        circ = {}
        for name, n, m, res in tabs:
            rows = X.read_truth(os.path.join(TT, name + '.pla'))
            if not res: print(f'WARNING {name}: no usable start', flush=True); continue
            summary[name] = {'starts': {k: {kk: v[kk] for kk in ('ands', 'secs', 'line')} for k, v in res.items()}}
            best_and = min(v['ands'] for v in res.values())
            for k, v in res.items():
                if v['ands'] > best_and + 1: continue
                g = X.read_gl(v['gl'])
                for dmode in (0, 1, 99):
                    nq, gates = X.gl_to_circuit(*g, direct=dmode)
                    assert X.verify(n, m, nq, gates, rows), (name, k, dmode)
                    text = X.qasm(nq, gates)
                    if text not in circ.values(): circ[(name, k, dmode)] = text
            print(name, {k: v['ands'] for k, v in res.items()}, flush=True)
        s1 = {}
        for key, T, dt in pool.imap_unordered(score, [(k, t, 1) for k, t in circ.items()]):
            s1[key] = T; print('cheap', key, T, f'{dt:.0f}s', flush=True)
        todo = []
        for name in names:
            ks = sorted([k for k in s1 if k[0] == name], key=lambda k: s1[k])[:TOP]; todo += ks
        s2 = {}
        for key, T, dt in pool.imap_unordered(score, [(k, circ[k], 2) for k in todo]):
            s2[key] = T; print('full', key, T, f'{dt:.0f}s', flush=True)
    for name in names:
        ks = [k for k in s1 if k[0] == name]
        if not ks: continue
        bk = min(ks, key=lambda k: s1[k]); f2 = [k for k in s2 if k[0] == name]
        if f2: fk = min(f2, key=lambda k: s2[k])
        else: fk = bk; s2[fk] = s1[bk]          # TOP=0: no full_optimize, keep the cheap (quizx) score
        summary[name].update(cheap={f'{k[1]}/d{k[2]}': s1[k] for k in ks}, full={f'{k[1]}/d{k[2]}': s2[k] for k in s2 if k[0] == name},
                             best_cheap=[s1[bk], f'{bk[1]}/d{bk[2]}'], best_full=[s2[fk], f'{fk[1]}/d{fk[2]}'])
        open(os.path.join(out, name, 'best.qasm'), 'w').write(circ[fk])
        print(f'RESULT {name} ands={min(v["ands"] for v in summary[name]["starts"].values())} T_teleport={s1[bk]} T_full={s2[fk]} ({fk[1]}/d{fk[2]})', flush=True)
    json.dump(summary, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
