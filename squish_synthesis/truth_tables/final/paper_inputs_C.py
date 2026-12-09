"""Paper inputs with base-angle rotation codes (rot_basis.py) where they are cheaper; otherwise as paper_inputs_B (per value).
Per angle a of group G, two schemes (same R = 2 Rz per controlled rotation for SU(3), 4 for SU(2)):
  value: nz rotations, nz * rate Toffolis of flags (rate = 2w SU(3), 2(w-1) SU(2)), squish = best_all.json full table
  basis: nb rotations (one per base angle, controlled on its register bit), squish = basis_best.json full table;
         SU(3) also ANDs the bit with the fermion-index scratch qubit: 2 Toffolis (compute + uncompute) per base angle;
         SU(2) needs no flag.
The cheaper scheme at L = log2(1/eps) = LSEL (default 40, about the fiducial value) is kept; the script reports whether
the choice would change anywhere in 20 <= L <= 60.
Writes final/paper_inputs_C.json (same format as paper_inputs_B.json, input to paper_numbers.py) and
final/basis_table.json (per-angle detail for the paper's base-angle table).
Usage (from truth_tables): python3 final/paper_inputs_B.py && python3 final/paper_inputs_C.py"""
import json, os, sys, math
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, '.')
from rot_basis import best_basis, close
LSEL = float(os.environ.get('LSEL', 40))
INB = json.load(open('final/paper_inputs_B.json')); TAB = json.load(open('final/paper_squish_table.json'))
BB = json.load(open('final/basis_best.json'))
def angles(G): return ['th', 'be'] if G in ('Q8', 'BT', 'BO') else ['t1', 't2', 't3', 'p2', 'p4', 'p5']
def kidx(G, a): return {'th': 0, 'be': 2}[a] if G in ('Q8', 'BT', 'BO') else angles(G).index(a)
out, table = {}, {}
for G, p in INB.items():
    su2 = G in ('Q8', 'BT', 'BO'); R = 4 if su2 else 2; T = TAB[G]
    data = json.load(open(f'{G}_numeric.json'))
    rz = tof = sq = 0; det = {}
    for a in angles(G):
        vals = sorted({round(d['angles'][kidx(G, a)] / math.pi, 7) for d in data}); B = best_basis(vals)
        val = dict(scheme='value', nrot=T['nz'][a], tof=T['flags'][a], sq=T[a])
        cands = [val]
        if B is not None and BB.get(f'{G}-{a}-full') is not None:
            cands.append(dict(scheme='basis', nrot=len(B), tof=0 if su2 else 2 * len(B), sq=BB[f'{G}-{a}-full'],
                              basis=[round(b, 7) for b in B]))
        cost = lambda c, L: c['nrot'] * R * (9.2 + 1.15 * L) + 7 * c['tof'] + c['sq']
        best = min(cands, key=lambda c: cost(c, LSEL))
        flip = {min(cands, key=lambda c: cost(c, L))['scheme'] for L in range(20, 61)}
        if len(flip) > 1: print('note: choice for', G, a, 'depends on eps in 20<=L<=60', flip)
        rz += R * best['nrot']; tof += best['tof']; sq += best['sq']
        det[a] = dict(best, nz=T['nz'][a], value_sq=T[a], value_tof=T['flags'][a])
    out[G] = dict(p, rz=rz, tof=tof, sq=sq); table[G] = det
    print(G, 'rz', p['rz'], '->', rz, ' tof', p['tof'], '->', tof, ' sq', p['sq'], '->', sq,
          ' ', {a: (d['scheme'][0], d['nrot'], d['sq']) for a, d in det.items()})
json.dump(out, open('final/paper_inputs_C.json', 'w'), indent=1)
json.dump(table, open('final/basis_table.json', 'w'), indent=1)
# ancillas: largest clean-ancilla count of any squish circuit used (base-angle circuits from final/stage_basis, value ones from paper_ancillas)
import re, glob
SC = {}
for r in json.load(open('final/basis_scores.json')):
    if 'error' in r or r['fails']: continue
    if r['T'] < SC.get(r['name'], (10**9,))[0]: SC[r['name']] = (r['T'], r['dir'])
def anc(d):
    q = sum(int(n) for n in re.findall(r'qreg \w+\[(\d+)\]', open(f'final/stage_basis/{d}/best.qasm').read()))
    m = re.search(r'\.i (\d+)', open(f'final/stage_basis/{d}/spec.pla').read()); o = re.search(r'\.o (\d+)', open(f'final/stage_basis/{d}/spec.pla').read())
    return q - int(m[1]) - int(o[1])
ANCV = json.load(open('final/paper_ancillas.json')); ANCC = {}
for G, det in table.items():
    a = [anc(SC[f'{G}-{x}-full'][1]) for x, d in det.items() if d['scheme'] == 'basis']
    ANCC[G] = max(a + ([ANCV[G]['color']] if any(d['scheme'] == 'value' for d in det.values()) else []))
    for x, d in det.items():
        if d['scheme'] == 'basis': d['dir'] = SC[f'{G}-{x}-full'][1]; d['anc'] = anc(d['dir'])
print('ancillas', ANCC)
json.dump(table, open('final/basis_table.json', 'w'), indent=1)
json.dump(ANCC, open('final/paper_ancillas_C.json', 'w'), indent=1)
