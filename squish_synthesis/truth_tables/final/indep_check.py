"""Independent re-verification of the Toffoli-level squish circuits: own qasm parser, own PLA parser, own bit simulator
(no code shared with consolidate.py / synth.py).  For each circuit: every care row of the spec must give the specified
outputs on the output wires, inputs restored, all other wires back to 0.
Wire convention (same as the pipeline): inputs on q[0..n-1], outputs on q[n..n+m-1], rest ancillas.
Usage (from truth_tables): python3 final/indep_check.py   -> checks best_all picks + stage_basis circuits"""
import json, os, re, glob, sys
def qasm(path):
    ops = []; nq = None
    for l in open(path):
        l = l.split('//')[0].strip()
        if not l or l.startswith(('OPENQASM', 'include')): continue
        m = re.match(r'qreg\s+\w+\[(\d+)\];', l)
        if m: nq = int(m[1]); continue
        g, rest = l.split(None, 1); qs = [int(x) for x in re.findall(r'\[(\d+)\]', rest)]
        if g not in ('x', 'cx', 'ccx'): raise ValueError(f'non-classical gate {g} in {path}')
        ops.append(qs)
    return nq, ops
def pla(path):
    rows = []; ni = no = None
    for l in open(path):
        l = l.strip()
        if l.startswith('.i '): ni = int(l.split()[1])
        elif l.startswith('.o '): no = int(l.split()[1])
        elif l and l[0] in '01-' and ' ' in l:
            a, b = l.split(); rows.append((a, b))
    return ni, no, rows
def check(q, spec):
    nq, ops = qasm(q); ni, no, rows = pla(spec); bad = 0; nrow = 0
    for a, b in rows:
        assert '-' not in a, 'input don\'t-cares not expected'
        s = 0
        for i, ch in enumerate(a):
            if ch == '1': s |= 1 << i
        for qs in ops:
            t = qs[-1]
            if all(s >> c & 1 for c in qs[:-1]): s ^= 1 << t
        ok = all(s >> i & 1 == (ch == '1') for i, ch in enumerate(a))                  # inputs restored
        ok &= all(ch == '-' or (s >> (ni + j) & 1) == (ch == '1') for j, ch in enumerate(b))
        ok &= (s >> (ni + no)) == 0                                                    # ancillas clean
        bad += not ok; nrow += 1
    return nrow, bad
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    jobs = []
    for k, v in json.load(open('final/best_all.json')).items():
        if v['src'] == 'consolidation': jobs.append((k, f'final/best/{k}.qasm', f'run_local/pla/{k}.pla'))
        else: jobs.append((k, 'final/stage/' + v['src'], v['spec']))
    for d in sorted(glob.glob('final/stage_basis/*/')): jobs.append(('basis:' + os.path.basename(d[:-1]), d + 'best.qasm', d + 'spec.pla'))
    tot = fail = 0
    for k, q, s in jobs:
        n, b = check(q, s); tot += 1; fail += b > 0
        if b: print('FAIL', k, q, f'{b}/{n} rows')
    print(f'{tot} circuits checked independently, {fail} failing')
