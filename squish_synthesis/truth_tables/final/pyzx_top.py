"""Phase 2 of collect_best: pyzx full_reduce+extract+full_optimize on the TOP (default 2) best-by-quizx verified staged
candidates per table; updates final/best_all.json where pyzx is lower.  Per-call cap PYZX_SECS (default 1800).
Usage (from truth_tables): python3 final/pyzx_top.py [GROUP_PREFIX ...]   (WORKERS env, default 12)
"""
import sys, os, json, subprocess, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(HERE))
TOP = int(os.environ.get('TOP', 2)); SECS = float(os.environ.get('PYZX_SECS', 1800))

def job(r):
    src = os.path.join('final/stage', r['src']); dst = src[:-5] + '.pz.qasm'
    try:
        p = subprocess.run([sys.executable, 'consolidate.py', '--pyzx', src, dst], capture_output=True, text=True, timeout=SECS)
        return dict(r, T_pyzx=int(p.stdout.split()[-1])) if p.returncode == 0 and p.stdout.strip() else dict(r, T_pyzx=None)
    except subprocess.TimeoutExpired: return dict(r, T_pyzx=None)

if __name__ == '__main__':
    pre = tuple(sys.argv[1:]) or ('',)
    res = [r for r in json.load(open('final/stage_scores.json')) if 'error' not in r and r['fails'] == 0 and r['name'].startswith(pre)]
    jobs = []
    for nm in sorted({r['name'] for r in res}):
        jobs += sorted([r for r in res if r['name'] == nm], key=lambda r: r['T'])[:TOP]
    jobs.sort(key=lambda r: r['T'])                       # small first
    with mp.Pool(int(os.environ.get('WORKERS', 12))) as pool: out = pool.map(job, jobs, chunksize=1)
    best = json.load(open('final/best_all.json'))
    for r in out:
        print(r['name'], r['src'], 'quizx', r['T'], 'pyzx', r['T_pyzx'], flush=True)
        if r['T_pyzx'] is not None and r['T_pyzx'] < best[r['name']]['T']:
            best[r['name']] = dict(T=r['T_pyzx'], src=r['src'], spec=r['spec'], how='pyzx')
    json.dump(dict(sorted(best.items())), open('final/best_all.json', 'w'), indent=1)
    prev = json.load(open('final/pyzx_top_scores.json')) if os.path.exists('final/pyzx_top_scores.json') else []
    done = {r['src'] for r in out}
    json.dump([r for r in prev if r['src'] not in done] + out, open('final/pyzx_top_scores.json', 'w'), indent=1)
