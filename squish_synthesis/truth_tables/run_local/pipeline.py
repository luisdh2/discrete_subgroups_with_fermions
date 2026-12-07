"""Full per-table pipeline:  truth table -> ESOP candidates -> best verified ZX T-count circuit.
  1. exorcism (ABC) with don't-care fills: zero + any existing ESOPs given
  2. SAT polish (esop_sat.py) warm-started from the exorcism result, Kmax = its cube count
  3. every candidate ESOP (exorcism, SAT, existing) -> best_synth.py (variants + seeds, verified) -> keep min T
Usage: python3 pipeline.py NAME [sat_secs=600] [seeds=12]   (expects pla/NAME.pla; writes exor/, esop/, qasm/, results/NAME.txt)"""
import sys, os, subprocess, glob
name = sys.argv[1]; secs = sys.argv[2] if len(sys.argv) > 2 else '600'; seeds = sys.argv[3] if len(sys.argv) > 3 else '12'
py = sys.executable
if os.path.isdir('claimed'):   # shared queue: whoever mkdirs claimed/NAME first runs it
    try: os.mkdir(f'claimed/{name}')
    except FileExistsError: print(f'{name} claimed elsewhere, skipping'); sys.exit(0)
for d in ('exor', 'esop', 'qasm', 'results', 'cand'): os.makedirs(d, exist_ok=True)
truth = f'pla/{name}.pla'
prior = [p for p in (f'esop/{name}.pla', f'out/{name}.pla') if os.path.exists(p)]
log = []
if not os.path.exists(f'exor/{name}.pla'):
    r = subprocess.run([py, 'exor_driver.py', truth, f'exor/{name}.pla', '2', '4'] + prior, capture_output=True, text=True)
    log.append(r.stdout.strip() or r.stderr[-500:])
cands = list(prior)
if os.path.exists(f'exor/{name}.pla'):
    cands.append(f'exor/{name}.pla')
    K = open(f'exor/{name}.pla').read().split('.p ')[1].split()[0]
    if not os.path.exists(f'cand/{name}-sat.done'):
        r = subprocess.run([py, 'esop_sat.py', truth, f'cand/{name}-sat.pla', K, secs, f'exor/{name}.pla'],
                           capture_output=True, text=True)
        log.append(r.stdout.strip() or r.stderr[-500:]); open(f'cand/{name}-sat.done', 'w').write(log[-1])
    if os.path.exists(f'cand/{name}-sat.pla'): cands.append(f'cand/{name}-sat.pla')
def _key(f): return tuple(sorted(l.split('#')[0].strip() for l in open(f) if l.strip()[:1] in '01-'))
_seen = set(); _u = []
for c in cands:                      # identical ESOPs (e.g. SAT fell back to the exorcism start) are synthesized once
    if os.path.exists(c) and _key(c) not in _seen: _seen.add(_key(c)); _u.append(c)
cands = _u
best = None
for k, c in enumerate(cands):
    out = f'cand/{name}-{k}.qasm'
    r = subprocess.run([py, 'best_synth.py', c, truth, out, seeds], capture_output=True, text=True)
    line = r.stdout.strip(); log.append(f'{c}: {line or r.stderr[-300:]}')
    open(f'results/{name}.partial', 'a').write(log[-1] + '\n')
    if line:
        t = int(line.split('tcount_zx=')[1].split(',')[0])
        if best is None or t < best[0]: best = (t, c, out, line)
if best:
    os.replace(best[2], f'qasm/{name}.qasm')
    subprocess.run(['cp', best[1], f'esop/{name}.best.pla'])
open(f'results/{name}.txt', 'w').write('\n'.join(log) + f'\nBEST {name} T={best[0] if best else None} from {best[1] if best else None}\n')
print(f'BEST {name} T={best[0] if best else None} from {best[1] if best else None}', flush=True)
