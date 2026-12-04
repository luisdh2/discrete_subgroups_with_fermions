"""Run the end-to-end physics checks (verify_e2e.py / verify_su2.py) on the circuits picked in final/best_all.json.
Picks with src 'consolidation' are final/best/NAME.qasm with spec run_local/pla/NAME.pla; staged picks use their own
Toffoli-level source and spec (a pyzx-picked entry is checked through the Toffoli circuit it was optimized from).
Usage (from truth_tables): python3 final/e2e_best.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER [GROUP ...]
"""
import sys, os, json, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = sys.argv[1:5]; groups = sys.argv[5:] or ['Q8', 'BT', 'BO', 'D27', 'D54', 'S108', 'S216', 'S648']
best = json.load(open('final/best_all.json'))

def pick(name):
    b = best[name]
    if b['src'] == 'consolidation': return f'final/best/{name}.qasm', f'run_local/pla/{name}.pla'
    return os.path.join('final/stage', b['src']), b['spec']

for g in groups:
    for mode in (['full'] if g in ('Q8', 'D27') else ['full', 'select']):
        if g in ('Q8', 'BT', 'BO'):
            tq, ts = pick(f'{g}-th-{mode}'); bq, bs = pick(f'{g}-be-{mode}')
            cmd = [sys.executable, 'verify_su2.py', g, mode, tq, ts, bq, bs]
        else:
            cmd = [sys.executable, 'verify_e2e.py', *A, g, mode] + \
                  ['%s=%s:%s' % (a, *pick(f'{g}-{a}-{mode}')) for a in ('t1', 't2', 't3', 'p2', 'p4', 'p5')]
        p = subprocess.run(cmd, capture_output=True, text=True)
        out = [l for l in (p.stdout + p.stderr).splitlines() if not l.startswith('paper')]
        print(out[-1] if out else f'{g} {mode}: no output (code {p.returncode})', flush=True)
        if p.returncode: print('\n'.join(out[-5:]))
