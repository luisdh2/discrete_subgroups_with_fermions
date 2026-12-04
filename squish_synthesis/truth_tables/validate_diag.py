"""Physical validity check of SU(3) color-diagonalization angle maps.

For every group element g (ordered product w^p C^q E^r V^s X^t D^u, as in euler_angles.nb), take the six Euler
angles (theta1, theta2, theta3, phi2, phi4, phi5) from a source, build
    Vdag = e^{i l3 phi5} e^{i l2 theta3} e^{i l3 phi4} e^{i l5 theta1} e^{i l3 phi2} e^{i l2 theta2}   (phi1 = phi3 = 0)
(paper Eq. su3euler) and test whether Vdag^dagger g Vdag is diagonal.

Sources:  'notebook' = angles straight from <G>_numeric.json
          'edison'   = register codes from Edison's .pla, decoded to angles with the paper's tables
          'luis'     = same with Luis's hand polynomials
For the circuit sources the input-bit layout is searched (field order, bit order) and the best one reported.
Usage: python3 validate_diag.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER GROUP...
"""
import sys, json, itertools as it
import numpy as np
from scipy.linalg import expm

paper, pla_dir, luis_file, helper = sys.argv[1:5]
groups = sys.argv[5:]
ct_src = open('check_tables.py').read()
ct_src = ct_src.split("report = []")[0]
sys.argv = ['check_tables.py', paper, pla_dir, luis_file, helper]
exec(ct_src)   # gives ang_tables, eig_table, ANG, parse/evalp/read_pla/eval_pla, FIELDS, layouts, encode, ORDER

w = np.exp(2j*np.pi/3); ee = np.exp(4j*np.pi/9)
Cm = np.diag([1, w, w*w]); Em = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], complex)
Vm = -1j/np.sqrt(3)*np.array([[1, 1, 1], [1, w, w*w], [1, w*w, w]])
Xm = -1j/np.sqrt(3)*np.array([[1, 1, w*w], [1, w, w], [w, 1, w]])
Dm = np.diag([ee, ee, ee*w]); V2 = np.array([[-1, 0, 0], [0, 0, -1], [0, -1, 0]], complex)
mp = np.linalg.matrix_power
l2 = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]]); l3 = np.diag([1, -1, 0]).astype(complex)
l5 = np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]])


def element(G, idx):
    p, q, r = idx[:3]
    g = (w**p)*mp(Cm, q)@mp(Em, r)
    if G == 'D54': g = g@mp(V2, idx[3])
    elif len(idx) > 3: g = g@mp(Vm, idx[3])
    if len(idx) > 4: g = g@mp(Xm, idx[4])
    if len(idx) > 5: g = g@mp(Dm, idx[5])
    return g


def vdag(t1, t2, t3, p2, p4, p5):
    E = lambda L, a: expm(1j*a*L)
    return E(l3, p5)@E(l2, t3)@E(l3, p4)@E(l5, t1)@E(l3, p2)@E(l2, t2)


def is_diag(g, a):
    U = vdag(*a)
    M = U.conj().T@g@U
    return np.abs(M - np.diag(np.diag(M))).max() < 1e-7


for G in groups:
    data = json.load(open(f'{G}_numeric.json'))
    idxs = [tuple(d['idx']) for d in data]
    gs = [element(G, i) for i in idxs]
    nb_ok = sum(is_diag(g, d['angles']) for g, d in zip(gs, data))
    # alternative convention check: maybe V (not Vdag) is the product
    nb_ok2 = sum((lambda U: np.abs((U@g@U.conj().T) - np.diag(np.diag(U@g@U.conj().T))).max() < 1e-7)(vdag(*d['angles'])) for g, d in zip(gs, data))
    print(f'{G}: notebook angles diagonalize {nb_ok}/{len(gs)} elements with Vdag^+ g Vdag ; {nb_ok2}/{len(gs)} with Vdag g Vdag^+')

    # decode circuits
    luis_ang = ANG[G][False]; nin = min(q for _, q in luis_ang)
    counts = {nm: read_pla(f'{pla_dir}/{G}-{nm}.pla') for nm in ORDER}
    luis_split = {}; pos = 0
    for nm in ORDER:
        m = counts[nm][1]; luis_split[nm] = [parse(p) for p, _ in luis_ang[pos:pos+m]]; pos += m
    tab = {nm: {b: v for b, v in ang_tables[nm]} for nm in ORDER}

    def decode(nm, bits):
        # match the m low bits against the paper codes (prefer the shortest/lowest code with those low bits)
        m = len(bits); key = ''.join(map(str, bits))
        cands = [(b, v) for b, v in ang_tables[nm] if b[-m:] == key and set(b[:-m]) <= {'0'}]
        return cands[0][1] if cands else None

    for srcname in ('edison', 'luis'):
        best = (-1, None)
        for lay in layouts(G):
            X = np.array([encode(i, lay) for i in idxs], bool)
            outs = {}
            for nm in ORDER:
                n, m, cubes = counts[nm]
                if srcname == 'edison':
                    Xe = np.concatenate([X, np.zeros((len(X), max(0, n - X.shape[1])), bool)], 1)[:, :n]
                    outs[nm] = eval_pla(m, cubes, Xe).astype(int)
                else:
                    Xl = np.concatenate([X, np.zeros((len(X), max(0, nin - X.shape[1])), bool)], 1)[:, :nin]
                    outs[nm] = np.array([evalp(P, Xl) for P in luis_split[nm]]).T.astype(int)
            for oo in ('as-is', 'reversed'):
                ok = 0; undecodable = 0
                for k, g in enumerate(gs):
                    a = []
                    for nm in ORDER:
                        bits = outs[nm][k] if oo == 'as-is' else outs[nm][k][::-1]
                        v = decode(nm, list(bits))
                        if v is None: break
                        a.append(v)
                    if len(a) < 6: undecodable += 1; continue
                    ok += is_diag(g, a)
                if ok > best[0]: best = (ok, (lay[:3], oo, undecodable))
        print(f'   {srcname:6s} circuits: best layout diagonalizes {best[0]}/{len(gs)} elements  (layout={best[1][0]}, outputs {best[1][1]}, undecodable codes={best[1][2]})')
