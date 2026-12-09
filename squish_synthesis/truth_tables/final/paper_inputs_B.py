"""Step-1 paper inputs (2026-12-03): paper's register encoding, our verified squish circuits, rotations only for nonzero values.
Squish = best verified full-table circuit per angle (final/best_all.json; per-angle code relabelings allowed, flag cost depends
only on register width w).  Flags (compute + uncompute with clean ancillas, no measurement):
  SU(3): flag = AND of the w code bits and the fermion-index scratch bit -> 2w Toffolis per nonzero value; 2 Rz per nonzero value.
         (Reproduces tab:su3flagcomp except phi_5 for D27..S216, where the paper used the 5-bit width of the S648 register.)
  SU(2): flag = AND of the w code bits -> 2(w-1) Toffolis per nonzero value; 4 Rz per nonzero value.
         (Reproduces the paper's 10 and 44 extra Toffolis for Q8 and BT; BO gives 52, the paper has 56 = 14 values.)  Hopping: eig-full squish,
paper k and flag T.  Writes final/paper_inputs_B.json (input to paper_numbers.py) and prints the per-angle squish table.
Usage (from truth_tables): python3 final/paper_inputs_B.py
"""
import json, math, os, sys, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, '.')
from rot_basis import close
sys.argv = sys.argv[:1]
import importlib.util
spec = importlib.util.spec_from_file_location('pn', 'final/paper_numbers.py')
src = open('final/paper_numbers.py').read().split('inp = json.load')[0]; ns = {}; exec(src, ns); PAPER = ns['INPUTS']
B = json.load(open('final/best_all.json'))
N_PAPER = {'D27': [3, 3, 3, 10, 8, 8], 'D54': [4, 3, 3, 22, 18, 15], 'S108': [8, 7, 7, 22, 23, 15],
           'S216': [8, 7, 7, 25, 30, 15], 'S648': [13, 19, 15, 30, 34, 28]}
FLAG_PAPER = {'D27': [12, 12, 12, 80, 48, 64], 'D54': [16, 12, 12, 220, 180, 150], 'S108': [48, 42, 42, 220, 276, 150],
              'S216': [48, 42, 42, 250, 360, 150], 'S648': [104, 190, 120, 300, 408, 280]}
def angles(G): return ['th', 'be'] if G in ('Q8', 'BT', 'BO') else ['t1', 't2', 't3', 'p2', 'p4', 'p5']
def kidx(G, a): return {'th': 0, 'be': 2}[a] if G in ('Q8', 'BT', 'BO') else angles(G).index(a)
def qubits(path):
    t = open(path).read(); return sum(int(n) for n in re.findall(r'qreg \w+\[(\d+)\]', t))
out, table = {}, {}
for G, p in PAPER.items():
    su2 = G in ('Q8', 'BT', 'BO'); data = json.load(open(f'{G}_numeric.json'))
    vals = {a: sorted({round(d['angles'][kidx(G, a)] / math.pi, 7) for d in data}) for a in angles(G)}
    nz = {a: sum(1 for v in vals[a] if not close(v, 0)) for a in angles(G)}
    sq = {a: B[f'{G}-{a}-full']['T'] for a in angles(G)}
    W = {a: int(re.search(r'\.o (\d+)', open(f'run_local/pla/{G}-{a}-full.pla').read())[1]) for a in angles(G)}
    if su2:
        nv = sum(len(v) for v in vals.values()); nn = sum(nz.values())
        rz = 4 * nn; rate = {a: 2 * (W[a] - 1) for a in angles(G)}
    else:
        rz = 2 * sum(nz.values()); rate = {a: 2 * W[a] for a in angles(G)}
    tof = sum(nz[a] * rate[a] for a in angles(G))
    out[G] = dict(p, rz=rz, tof=tof, sq=sum(sq.values()), hsq=B[f'{G}-eig-full']['T'])
    table[G] = dict(sq, eig=B[f'{G}-eig-full']['T'], nz=nz, nvals={a: len(v) for a, v in vals.items()}, w=W, rate=rate,
                    flags={a: nz[a] * rate[a] for a in angles(G)})
json.dump(out, open('final/paper_inputs_B.json', 'w'), indent=1)
json.dump(table, open('final/paper_squish_table.json', 'w'), indent=1)
for G in out: print(G, table[G], 'rz', out[G]['rz'], 'tof', round(out[G]['tof'], 2), 'sq', out[G]['sq'], 'hsq', out[G]['hsq'])
