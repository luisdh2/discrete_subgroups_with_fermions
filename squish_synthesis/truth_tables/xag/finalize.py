"""Rebuild circuits from saved mockturtle networks (OUTDIR/NAME/*.mc.gl), verify against the truth table,
score with best_synth.cheap (quizx), write OUTDIR/NAME/best_cheap.qasm and print one RESULT line per table.
Lets results be collected without waiting for (or after killing) run_xag's pyzx full_optimize stage.
Usage: python3 finalize.py OUTDIR NAME [NAME ...]   (TT env = truth-table dir, as in run_xag.py)"""
import sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
import xag_tools as X
from best_synth import cheap
TT = os.environ.get('TT', os.path.join(HERE, '..', 'run_local', 'pla'))

out = sys.argv[1]
for name in sys.argv[2:]:
    rows = X.read_truth(os.path.join(TT, name + '.pla'))
    best = None
    for gl in sorted(glob.glob(os.path.join(out, name, '*.mc.gl'))):
        g = X.read_gl(gl); n, m = g[0], g[1]
        for dmode in (0, 1, 99):
            nq, gates = X.gl_to_circuit(*g, direct=dmode)
            assert X.verify(n, m, nq, gates, rows), (name, gl, dmode)
            text = X.qasm(nq, gates); T = cheap(text)[0]
            if best is None or T < best[0]: best = (T, os.path.basename(gl)[:-6], dmode, text)
    if best is None: print(f'NONE {name}', flush=True); continue
    open(os.path.join(out, name, 'best_cheap.qasm'), 'w').write(best[3])
    print(f'RESULT {name} T_cheap={best[0]} ({best[1]}/d{best[2]})', flush=True)
