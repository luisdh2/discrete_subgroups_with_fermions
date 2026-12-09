"""Verify + score every basis-coded (subset-sum rotation code) squish circuit in final/stage_basis/*/best.qasm.
Each dir holds best.qasm (Toffoli level), spec.pla (table it was built for, possibly with don't cares) and basis.json.
Checks the circuit on every care row of spec.pla, scores with quizx opt --full, and writes final/basis_best.json
(table -> min T over verified variants, keeping earlier entries if lower) and final/basis_scores.json.
Usage (from truth_tables): python3 final/collect_basis.py   (WORKERS env, default 8)"""
import os, re, glob, json, subprocess, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); TTD = os.path.dirname(HERE); os.chdir(TTD)
import sys; sys.path.insert(0, TTD)
from consolidate import parse, failures, tcount, QUIZX
from synth import read_truth
def table_of(d):
    return re.sub(r'-b\d+$', '', re.sub(r'^dc-', '', os.path.basename(d)))
def job(d):
    q = f'{d}/best.qasm'; out = f'{d}/best.qz.qasm'
    try:
        rows = read_truth(f'{d}/spec.pla'); n, m = len(rows[0][0]), len(rows[0][1])
        nq, gates = parse(open(q).read()); bad = failures(nq, gates, rows, n, m)
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(q):
            subprocess.run([QUIZX, 'opt', '--full', q, '-o', out], check=True, capture_output=True)
        return dict(name=table_of(d), dir=os.path.relpath(d, 'final/stage_basis'), fails=bad, T=tcount(out))
    except Exception as e:
        return dict(name=table_of(d), dir=d, error=repr(e)[:200])
if __name__ == '__main__':
    dirs = sorted(os.path.dirname(f) for f in glob.glob('final/stage_basis/*/best.qasm'))
    with mp.Pool(int(os.environ.get('WORKERS', 8))) as pool: res = pool.map(job, dirs, chunksize=1)
    for r in res:
        if 'error' in r or r['fails']: print('REJECT', r)
    best = json.load(open('final/basis_best.json')) if os.path.exists('final/basis_best.json') else {}
    for r in res:
        if 'error' not in r and r['fails'] == 0 and r['T'] < best.get(r['name'], 10**9):
            print(f"NEW {r['name']}: {best.get(r['name'])} -> {r['T']}  ({r['dir']})"); best[r['name']] = r['T']
    json.dump(dict(sorted(best.items())), open('final/basis_best.json', 'w'), indent=1)
    json.dump(res, open('final/basis_scores.json', 'w'), indent=1)
