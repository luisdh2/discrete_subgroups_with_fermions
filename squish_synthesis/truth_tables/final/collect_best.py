"""Best verified T-count per squish table across every staged source, plus Edison's SU(3) circuits scored the same way.

Candidates: final/stage/**/<x>.qasm (Toffoli level).  Each is checked against the table it was built for:
  DIR/spec.pla if present (relabeled codes / SU(2) don't cares), else final/dc_pla/NAME.pla for don't-care runs
  (paths containing 'su3dc' or 'dc-'), else run_local/pla/NAME.pla.
Score = quizx opt --full T-count.  Also folded in: final/best_so_far.json (earlier consolidation, min of quizx and
pyzx full, already verified).  Edison: min(quizx, pyzx full) from ED_QUIZX / ED_PYZX result files.
Writes final/best_all.json (table -> {T, src}) and final/comparison.md.
Usage (from truth_tables): python3 final/collect_best.py ED_QUIZX_RES ED_PYZX_LOG    (WORKERS env, default 12)
"""
import sys, os, re, glob, json, subprocess, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); TTD = os.path.dirname(HERE); sys.path.insert(0, TTD); os.chdir(TTD)
from consolidate import parse, failures, tcount, QUIZX
from synth import read_truth

def table_of(path):
    d = os.path.basename(os.path.dirname(path)); b = os.path.basename(path)[:-5]
    s = b if b not in ('best', 'best_cheap') else d
    s = re.sub(r'^dc-', '', s)
    while True:                                   # strip variant suffixes (codes, neighbours, don't cares, input maps), possibly stacked
        t = re.sub(r'-(orig|c\d+|r\d+|\w*n\d+|an\d+|dc\w*|i\d+|\d)$', '', s)
        if t == s: return s
        s = t

def spec_of(path, name):
    sp = os.path.join(os.path.dirname(path), 'spec.pla')
    if os.path.exists(sp): return sp
    if 'su3dc' in path or '/dc-' in path: return f'final/dc_pla/{name}.pla'
    return f'run_local/pla/{name}.pla'

def job(path):
    name = table_of(path); spec = spec_of(path, name)
    try:
        rows = read_truth(spec); n, m = len(rows[0][0]), len(rows[0][1])
        nq, gates = parse(open(path).read()); bad = failures(nq, gates, rows, n, m)
        out = path[:-5] + '.qz.qasm'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(path):
            subprocess.run([QUIZX, 'opt', '--full', path, '-o', out], check=True, capture_output=True)
        return dict(name=name, src=os.path.relpath(path, 'final/stage'), spec=spec, fails=bad, T=tcount(out))
    except Exception as e:
        return dict(name=name, src=path, spec=spec, error=repr(e)[:200])

if __name__ == '__main__':
    edq, edp = sys.argv[1:3]
    files = sorted(f for f in glob.glob('final/stage/**/*.qasm', recursive=True)
                   if not f.endswith(('.qz.qasm', '.pz.qasm', 'qz_check.qasm')))
    with mp.Pool(int(os.environ.get('WORKERS', 12))) as pool: res = pool.map(job, files, chunksize=1)
    for r in res:
        if 'error' in r or r['fails']: print('REJECT', r)
    best = {k: dict(T=v, src='consolidation') for k, v in json.load(open('final/best_so_far.json')).items()}
    for r in res:
        if 'error' not in r and r['fails'] == 0 and (r['name'] not in best or r['T'] < best[r['name']]['T']):
            best[r['name']] = dict(T=r['T'], src=r['src'], spec=r['spec'])
    if os.path.exists('final/pyzx_top_scores.json'):          # fold in earlier pyzx_top.py results (still-verified sources only)
        ok = {r['src'] for r in res if 'error' not in r and r['fails'] == 0}
        for r in json.load(open('final/pyzx_top_scores.json')):
            if r.get('T_pyzx') is not None and r['src'] in ok and r['T_pyzx'] < best[r['name']]['T']:
                best[r['name']] = dict(T=r['T_pyzx'], src=r['src'], spec=r['spec'], how='pyzx')
    json.dump(dict(sorted(best.items())), open('final/best_all.json', 'w'), indent=1)
    json.dump(res, open('final/stage_scores.json', 'w'), indent=1)
    ed = {}
    for l in open(edq):
        k, t = l.split()[:2]; ed[k] = int(t)
    for l in open(edp):
        p = l.split()
        if len(p) == 3 and p[1].isdigit(): ed[p[0]] = min(ed.get(p[0], 10**9), int(p[1]))
    json.dump(ed, open('final/edison_scores.json', 'w'), indent=1)
    print(json.dumps(best, indent=0))
