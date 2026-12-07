"""SU(2) squish truth tables for Q8 < BT < BO (paper tab:su2angles, tab:pregister_su2, tab:qregister_su2,
tab:su2mapeigenvalues).  Element g = (-1)^p j^q k^r u^s t^o (Luis notebook).  Inputs x1..: p q r [s0 s1] [o]
(s in 0..2, s=3 -> don't care).  Outputs: theta (p register), beta (q register), eig, 3-bit codes, width trimmed.
Angles from the notebook (theta = angle 1, beta = angle 3; angle 2 = alpha, removed by rescaling eigenvectors).
Checks: notebook angles vs the paper's element table, and diagonalization under the notebook and paper conventions."""
import json, itertools as it, re, math, os
import numpy as np
from scipy.linalg import expm
I2 = np.eye(2); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.]).astype(complex)
j_ = np.array([[0, 1], [-1, 0]], complex); k_ = np.diag([1j, -1j]); u_ = np.array([[-1-1j, -1+1j], [1+1j, -1+1j]])/2
t_ = np.array([[1, -1j], [-1j, 1]])/np.sqrt(2); mp = np.linalg.matrix_power
def element(idx):
    p, q, r = idx[:3]; s = idx[3] if len(idx) > 3 else 0; o = idx[4] if len(idx) > 4 else 0
    return (-1)**p*mp(j_, q)@mp(k_, r)@mp(u_, s)@mp(t_, o)
ap, am = math.atan(math.sqrt(2+math.sqrt(3))), math.atan(math.sqrt(2-math.sqrt(3)))
PI = math.pi
THETA = {0: '000', PI/4: '001', PI/2: '010', ap: '100', am: '101', PI/8: '110', 3*PI/8: '111'}
BETA = {0: '000', PI/4: '001', PI/2: '010', -PI/4: '011', PI/8: '100', -PI/8: '101', 3*PI/8: '110', -3*PI/8: '111'}
EIG = {(0, 0): '000', (18, 18): '001', (9, 27): '010', (12, 24): '100', (6, 30): '110', (4.5, 31.5): '101', (13.5, 22.5): '111'}
def lookup(D, v, what):
    h = [c for a, c in D.items() if np.max(np.abs(np.subtract(a, v))) < 1e-9]
    if not h: raise KeyError(f'{what} {v}')
    return h[0]
# paper element table
txt = open('../paper/publication_draft/section_su2map.tex').read().split(r'\label{tab:su2angles}')[1].split(r'\end{tabular}')[0]
def lat(v):
    v = v.strip().strip('$').replace(r'\frac{\pi}{', 'pi/(').replace(r'\frac{3\pi}{', '3*pi/(')
    v = v.replace('a^+', 'ap').replace('a^-', 'am').replace('}', ')')
    return eval(v, {'pi': PI, 'ap': ap, 'am': am})
paper = {}
for m in re.finditer(r'\|(\d{6})\\rangle\$\s*&\s*([^&]+?)\s*&\s*([^&]+?)\s*&', txt):
    paper[m.group(1)] = (lat(m.group(2)), lat(m.group(3)))
print('paper rows', len(paper))
os.makedirs('pla', exist_ok=True)
for G, n in (('Q8', 3), ('BT', 5), ('BO', 6)):
    data = json.load(open(f'{G}_numeric.json'))
    have = {}; mism = []; conv = {'nb U^+gU': 0, 'paper V^+gV': 0, 'paper VgV^+': 0}
    for d in data:
        idx = tuple(d['idx']); g = element(idx); th, al, be = d['angles']
        lam = np.exp(2j*np.pi*np.array(d['eig_arg_over_2pi']))
        U = expm(1j*Z*be)@expm(1j*Y*th)                         # notebook convention, alpha dropped
        conv['nb U^+gU'] += np.allclose(U.conj().T@g@U, np.diag(lam))
        V = expm(-1j*Z*be)@expm(-1j*Y*th)
        conv['paper V^+gV'] += np.allclose(V.conj().T@g@V, np.diag(np.diag(V.conj().T@g@V)))
        conv['paper VgV^+'] += np.allclose(V@g@V.conj().T, np.diag(np.diag(V@g@V.conj().T)))
        st = ''.join(map(str, [idx[0], idx[1], idx[2]] + ([idx[3] & 1, idx[3] >> 1] if len(idx) > 3 else [0, 0]) + ([idx[4]] if len(idx) > 4 else [0])))
        if st in paper and (abs(paper[st][0] - th) > 1e-9 or abs(paper[st][1] - be) > 1e-9): mism.append((st, paper[st], (round(th, 4), round(be, 4))))
        key = tuple(round((a % 1)*36*2)/2 for a in d['eig_arg_over_2pi'])
        x = [idx[0], idx[1], idx[2]] + ([idx[3] & 1, idx[3] >> 1] if n > 3 else []) + ([idx[4]] if n > 5 else [])
        have[tuple(x)] = {'th': lookup(THETA, th, 'theta'), 'be': lookup(BETA, be, 'beta'), 'eig': lookup(EIG, key, 'eig')}
    print(G, len(data), 'elements; diagonalization', conv, '; paper-table mismatches:', mism)
    for nm in ('th', 'be', 'eig'):
        used = [c[nm] for c in have.values()]; width = max([3 - s.index('1') for s in used if '1' in s] or [1])
        lines = [f"{''.join(map(str, x))} {have[x][nm][-width:] if x in have else '-'*width}" for x in it.product([0, 1], repeat=n)]
        open(f'pla/{G}-{nm}-full.pla', 'w').write(f'# {G} {nm}; inputs p q r s0 s1 o; paper codes low {width} bits\n.i {n}\n.o {width}\n.type fr\n.p {len(lines)}\n' + '\n'.join(lines) + '\n.e\n')
