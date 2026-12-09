"""Color-diagonalization cost C_T(G) = squish + rotations (+ flag computation), three ways.

Paper model (reproduces the paper's equations): per angle value (zero included, N from tab:su3gaugerots / SU(2) register
tables) R Rz rotations, each Rz = 1.15 log2(1/eps) + 9.2 T; flags = paper Toffoli counts x 7 T; squish = paper value.
  SU(3): R = 2 per value, flags from tab:su3flagcomp.   SU(2): R = 4 per value, flags = paper's "extra Toffolis".
(A) paper rotations + flags, our best squish (best_all.json, full tables; the select variant alone undercounts, see TODO).
(B) one rotation per NONZERO value (value 0 needs no rotation), paper flag rates, our best squish.
(C) base-angle codes (rot_basis.py): R Rz per base angle, no flag computation (each rotation is controlled directly
    on its register bit); angles without a useful basis stay as in (B).  Squish = best basis-coded circuit
    (final/basis_best.json, if present).
Output: constant + coefficient * log2(1/eps), and the total at eps = 1e-10.
Usage (from truth_tables): python3 final/cost_model.py
"""
import json, os, math, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, '.')
from rot_basis import best_basis, close
RZC, RZL, TOF = 9.2, 1.15, 7
B = {k: v['T'] for k, v in json.load(open('final/best_all.json')).items()}
BB = json.load(open('final/basis_best.json')) if os.path.exists('final/basis_best.json') else {}
SQ_PAPER = {'Q8': 28, 'BT': 189, 'BO': 917, 'D27': 427, 'D54': 2023, 'S108': 7854, 'S216': 12789, 'S648': 89194}
N_PAPER = {'D27': [3, 3, 3, 10, 8, 8], 'D54': [4, 3, 3, 22, 18, 15], 'S108': [8, 7, 7, 22, 23, 15],
           'S216': [8, 7, 7, 25, 30, 15], 'S648': [13, 19, 15, 30, 34, 28], 'Q8': None, 'BT': None, 'BO': [7, 8]}
FLAG_PAPER = {'D27': [12, 12, 12, 80, 48, 64], 'D54': [16, 12, 12, 220, 180, 150], 'S108': [48, 42, 42, 220, 276, 150],
              'S216': [48, 42, 42, 250, 360, 150], 'S648': [104, 190, 120, 300, 408, 280]}
ROT_PAPER_SU2 = {'Q8': (327.6, 32.2), 'BT': (786, 59.8), 'BO': (944, 69)}     # paper eq. su2_color_rotcosts
FIRST = {'Q8', 'D27'}

def angles(G): return ['th', 'be'] if G in ('Q8', 'BT', 'BO') else ['t1', 't2', 't3', 'p2', 'p4', 'p5']
def kidx(G, a): return {'th': 0, 'be': 2}[a] if G in ('Q8', 'BT', 'BO') else angles(G).index(a)
def sq(G, a, src): return src.get(f'{G}-{a}-full')      # full tables: valid standalone (select needs the subgroup circuit silenced on new elements)

rows = []; DETAIL = {}
for G in ['Q8', 'BT', 'BO', 'D27', 'D54', 'S108', 'S216', 'S648']:
    su2 = G in ('Q8', 'BT', 'BO'); R = 4 if su2 else 2
    data = json.load(open(f'{G}_numeric.json'))
    vals = {a: sorted({round(d['angles'][kidx(G, a)] / math.pi, 7) for d in data}) for a in angles(G)}
    nz = {a: sum(1 for v in vals[a] if not close(v, 0)) for a in angles(G)}
    basis = {a: best_basis(vals[a]) for a in angles(G)}
    # paper
    if su2: pc, pl = ROT_PAPER_SU2[G]; flag_rate = {a: None for a in angles(G)}
    else:
        N = N_PAPER[G]; pc = sum(N) * R * RZC + TOF * sum(FLAG_PAPER[G]); pl = sum(N) * R * RZL
        flag_rate = {a: FLAG_PAPER[G][i] / N[i] for i, a in enumerate(angles(G))}
    paper = (pc + SQ_PAPER[G], pl)
    ours_sq = sum(sq(G, a, B) for a in angles(G))
    A_ = (pc + ours_sq, pl)
    # (B): nonzero values only; flags at paper per-value rate (SU(2): paper Toffolis scaled by nonzero/total values)
    if su2:
        ntot = sum(len(vals[a]) for a in angles(G)); nnz = sum(nz.values())
        tof_su2 = (ROT_PAPER_SU2[G][0] - (ROT_PAPER_SU2[G][1] / RZL) * RZC) / TOF          # paper's extra Toffolis
        bc = nnz * R * RZC + TOF * tof_su2 * nnz / max(1, round(ROT_PAPER_SU2[G][1] / RZL / R)); bl = nnz * R * RZL
    else:
        bc = sum(nz[a] * (R * RZC + TOF * flag_rate[a]) for a in angles(G)); bl = sum(nz[a] for a in angles(G)) * R * RZL
    B_ = (bc + ours_sq, bl)
    # (C): base angles where they reduce the rotation count, else as (B)
    cc = cl = 0; csq = 0; missing = []; detail = {}
    for a in angles(G):
        use = basis[a] is not None and len(basis[a]) <= nz[a]
        if use and sq(G, a, BB) is None: use = False        # no basis-coded squish yet: a value-coded squish cannot drive base-angle rotations
        if use and sq(G, a, BB) is not None:          # both schemes measured: keep the cheaper one for this angle (at eps = 1e-10)
            fr = (TOF * tof_su2 / max(1, round(ROT_PAPER_SU2[G][1] / RZL / R))) if su2 else TOF * flag_rate[a]
            Lr = math.log2(1e10)
            pv = nz[a] * (R * RZC + fr) + sq(G, a, B) + nz[a] * R * RZL * Lr
            bv = len(basis[a]) * R * RZC + sq(G, a, BB) + len(basis[a]) * R * RZL * Lr
            use = bv <= pv
        if use:
            cc += len(basis[a]) * R * RZC; cl += len(basis[a]) * R * RZL
            s = sq(G, a, BB)
            if s is None: missing.append(a); s = sq(G, a, B)
            csq += s; detail[a] = dict(scheme='basis', basis=basis[a], nrot=len(basis[a]), sq=s, flagT=0)
        else:
            fr = (TOF * tof_su2 / max(1, round(ROT_PAPER_SU2[G][1] / RZL / R))) if su2 else TOF * flag_rate[a]
            cc += nz[a] * (R * RZC + fr); cl += nz[a] * R * RZL; csq += sq(G, a, B)
            detail[a] = dict(scheme='value', nrot=nz[a], sq=sq(G, a, B), flagT=nz[a] * fr)
    C_ = (cc + csq, cl); DETAIL[G] = dict(R=R, angles=detail, C=C_, eig_full=B.get(f'{G}-eig-full'))
    rows.append((G, paper, A_, B_, C_, sum(nz.values()), sum(len(basis[a]) if basis[a] is not None and len(basis[a]) <= nz[a] else nz[a] for a in angles(G)), missing))

f = lambda c: f'{c[0]:.0f} + {c[1]:.1f} L  ({c[0] + c[1] * math.log2(1e10):.0f})'
print('L = log2(1/eps); value in parentheses at eps = 1e-10.  Squish = full-table circuits.\n')
print(f'| group | paper | (A) paper rot. + our squish | (B) nonzero values only | (C) base-angle codes | rotations B -> C |')
print('|---|---|---|---|---|---|')
for G, p, a, b, c, nb, nc, miss in rows:
    note = f' (squish for {",".join(miss)} not yet synthesized: uses (B) squish)' if miss else ''
    print(f'| {G} | {f(p)} | {f(a)} | {f(b)} | {f(c)}{note} | {nb} -> {nc} |')
json.dump(DETAIL, open('final/cost_model_C.json', 'w'), indent=1, default=float)
