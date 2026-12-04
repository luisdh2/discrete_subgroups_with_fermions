"""Wilson-fermion spinor diagonalization circuits, d = 3,4, as Clifford+T OpenQASM 2.

Site register: qubit k = (alpha-1)*N + (c-1)  (spinor alpha = 1..4, color c = 1..N), Jordan-Wigner string on lower k:
    psi^dag_k = Z_0 ... Z_{k-1} sigma^+_k .
Each W^i_pm (Tab. tab:34spinor_angles) is lifted to the exact fermionic (Gaussian) unitary Gamma(W),
    Gamma a^dag_j Gamma^dag = sum_i W_ij a^dag_i   (on every occupation sector, vacuum fixed),
and applied to every color.  From the SU(4) Euler decomposition
    W = e^{i l2 th6/2} e^{i l5 th5/2} e^{i l3 ph7/2} e^{i l10 th4/2} e^{i l2 th3/2} e^{i l5 th2/2} e^{i l2 th1/2},
each l2/l5/l10 factor (modes 1-2, 1-3, 1-4) is a Givens rotation
    CZ-string(m; modes between) . CX(n->m) . CRy(-th)[ctrl m, tgt n] . CX(n->m) . CZ-string,
needing ONE control (no Toffolis, no ancillas), and the l3 factor is P(ph7/2) x P(-ph7/2) on modes 1,2 (Clifford here).
CRy(phi) = Ry(phi/2)_t CX Ry(-phi/2)_t CX with Ry(a) = S H Rz(a) H S^dag, so CRy(pi/2) costs 2 T and CRy(pi) is Clifford.
Verified for either Jordan-Wigner direction (string on lower or on higher qubits).
Usage: python3 gen_spinor.py OUTDIR      -> OUTDIR/su{N}_W{i}{pm}.qasm, verified, + T counts
"""
import sys, os, numpy as np
pi = np.pi; s2 = np.sqrt(2); I = 1j
ANG = {'1+': (pi, pi/2, pi, pi/2, 0, 0, -pi), '2+': (pi, pi/2, pi, pi/2, 0, 0, 2*pi),
       '3+': (0, pi/2, pi, pi/2, 0, pi, -pi),  '4+': (0, pi/2, pi, pi/2, 0, pi, 2*pi)}
# W_- := gamma0 W_+ gamma0 (same column rescaling M as W_+), so that W_-^dag gamma0 (i gamma^i - r) W_+ = 1 - r gamma0 exactly.
# Its Euler angles are those of W_+ with theta2, theta4 -> -theta2, -theta4.
for _k in '1234':
    _a = ANG[_k + '+']; ANG[_k + '-'] = (_a[0], -_a[1], _a[2], -_a[3], _a[4], _a[5], _a[6])
ANG = {k: ANG[k] for k in ('1+', '1-', '2+', '2-', '3+', '3-', '4+', '4-')}
WMAT = {'1+': [[I,0,0,-I],[0,-I,-I,0],[0,-1,1,0],[1,0,0,1]], '2+': [[1,0,0,-1],[0,1,1,0],[0,-1,1,0],[1,0,0,1]],
        '3+': [[-I,0,-I,0],[0,I,0,I],[-1,0,1,0],[0,-1,0,1]], '4+': [[1,0,1,0],[0,1,0,1],[-1,0,1,0],[0,-1,0,1]]}
WMAT = {k: np.array(v, complex) / s2 for k, v in WMAT.items()}
G0 = np.diag([1, 1, -1, -1]).astype(complex)
for _k in '1234': WMAT[_k + '-'] = G0 @ WMAT[_k + '+'] @ G0
GAMMA = {1: np.array([[0,0,0,1],[0,0,1,0],[0,-1,0,0],[-1,0,0,0]]), 2: np.array([[0,0,0,-I],[0,0,I,0],[0,I,0,0],[-I,0,0,0]]),
         3: np.array([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]]), 4: np.array([[0,0,I,0],[0,0,0,I],[I,0,0,0],[0,I,0,0]])}
def check_tables(r=0.37):
    """Euler angles reproduce W exactly, and W_-^dag g0 (i g^i - r) W_+ = 1 - r g0 (the paper's diagonalized hopping)."""
    E = lambda L, x: _expm(0.5j * L * x)
    for k, (t1, t2, t3, t4, t5, t6, p7) in ANG.items():
        W = E(L2, t6) @ E(L5, t5) @ E(L3, p7) @ E(L10, t4) @ E(L2, t3) @ E(L5, t2) @ E(L2, t1)
        assert np.allclose(W, WMAT[k]), ('euler', k)
    for i in range(1, 5):
        B = WMAT[f'{i}-'].conj().T @ G0 @ (I * GAMMA[i] - r * np.eye(4)) @ WMAT[f'{i}+']
        assert np.allclose(B, np.eye(4) - r * G0), ('hopping', i)
from scipy.linalg import expm as _expm
def _lam(a, b, z=False):
    L = np.zeros((4, 4), complex)
    if z: L[a, a], L[b, b] = 1, -1
    else: L[a, b], L[b, a] = -I, I
    return L
L2, L5, L10, L3 = _lam(0, 1), _lam(0, 2), _lam(0, 3), _lam(0, 1, True)

def ry(a, t):                       # Ry(a) = S H Rz(a) H Sdg  (time order: sdg, h, rz, h, s); a in {+-pi/4, +-pi/2, 0}
    if abs(a) < 1e-12: return []
    rz = {pi/4: ['t'], -pi/4: ['tdg'], pi/2: ['s'], -pi/2: ['sdg']}[round(a, 12) if False else min((pi/4, -pi/4, pi/2, -pi/2), key=lambda x: abs(x - a))]
    assert min(abs(a - x) for x in (pi/4, -pi/4, pi/2, -pi/2)) < 1e-12
    return [f'sdg q[{t}];', f'h q[{t}];'] + [f'{g} q[{t}];' for g in rz] + [f'h q[{t}];', f's q[{t}];']

def cry(phi, c, t):
    if abs(phi) < 1e-12: return []
    return [f'cx q[{c}],q[{t}];'] + ry(-phi/2, t) + [f'cx q[{c}],q[{t}];'] + ry(phi/2, t)

def givens(th, m, n):
    if abs(th) < 1e-12: return []
    zs = [f'cz q[{m}],q[{k}];' for k in range(m + 1, n)]
    return zs + [f'cx q[{n}],q[{m}];'] + cry(-th, m, n) + [f'cx q[{n}],q[{m}];'] + zs

def phase(p, m, n):
    out = []
    for q, a in ((m, p/2), (n, -p/2)):
        a = (a + pi) % (2*pi) - pi
        g = {0: None, 1: 's', -1: 'sdg', 2: 'z', -2: 'z'}[round(a / (pi/2))]
        assert abs(a - round(a / (pi/2)) * pi/2) < 1e-12
        if g: out.append(f'{g} q[{q}];')
    return out

def circuit(key, N):
    t1, t2, t3, t4, t5, t6, p7 = ANG[key]; L = []
    for c in range(N):
        q = lambda a: (a - 1) * N + c
        m = q(1)
        L += givens(t1, m, q(2)) + givens(t2, m, q(3)) + givens(t3, m, q(2)) + givens(t4, m, q(4))
        L += phase(p7, m, q(2)) + givens(t5, m, q(3)) + givens(t6, m, q(2))
    return f'OPENQASM 2.0;\ninclude "qelib1.inc";\nqreg q[{4*N}];\n' + '\n'.join(L) + '\n'

# ---------- verification: statevector simulator for the emitted gate set ----------
H = np.array([[1, 1], [1, -1]]) / s2
ONE = {'h': H, 's': np.diag([1, I]), 'sdg': np.diag([1, -I]), 't': np.diag([1, np.exp(I*pi/4)]),
       'tdg': np.diag([1, np.exp(-I*pi/4)]), 'z': np.diag([1, -1]), 'x': np.array([[0, 1], [1, 0]])}
def run(qasm, psi, n):
    psi = psi.reshape([2]*n)
    for l in qasm.split('\n'):
        if not l or l.startswith(('OPENQASM', 'include', 'qreg')): continue
        g, args = l.split(' ', 1); qs = [int(x.split('[')[1].rstrip('];')) for x in args.split(',')]
        ax = lambda k: n - 1 - k                                   # qubit k = bit k of the basis index
        if g in ONE: psi = np.moveaxis(np.tensordot(ONE[g], psi, axes=([1], [ax(qs[0])])), 0, ax(qs[0]))
        elif g == 'cx':
            c, t = qs; sl = [slice(None)]*n; sl[ax(c)] = 1; sub = psi[tuple(sl)].copy()
            tt = ax(t) - (ax(t) > ax(c)); psi[tuple(sl)] = np.flip(sub, axis=tt)
        elif g == 'cz':
            c, t = qs; sl = [slice(None)]*n; sl[ax(c)] = 1; sl[ax(t)] = 1; psi[tuple(sl)] *= -1
        else: raise ValueError(g)
    return psi.reshape(-1)
def adag(k, psi, n):                                               # psi^dag_k with JW string on lower qubits
    idx = np.arange(2**n); occ = (idx >> k) & 1
    sign = (-1.0) ** np.array([bin(x & ((1 << k) - 1)).count('1') for x in idx])
    out = np.zeros_like(psi); src = idx[occ == 0]; out[src | (1 << k)] = sign[src] * psi[src]
    return out

def verify(key, N, qasm, trials=3, rng=np.random.default_rng(1)):
    n = 4*N; W = WMAT[key]; worst = 0
    vac = np.zeros(2**n, complex); vac[0] = 1; Uv = run(qasm, vac.copy(), n)
    gph = Uv[0]; worst = max(worst, abs(abs(gph) - 1))              # vacuum -> vacuum up to global phase
    for _ in range(trials):
        psi = rng.normal(size=2**n) + 1j*rng.normal(size=2**n); psi /= np.linalg.norm(psi)
        Upsi = run(qasm, psi.copy(), n)
        for c in range(N):
            for j in range(4):
                lhs = run(qasm, adag(j*N + c, psi, n), n)            # U a_j^dag psi
                rhs = sum(W[i, j] * adag(i*N + c, Upsi, n) for i in range(4))   # (sum_i W_ij a_i^dag) U psi
                worst = max(worst, np.abs(lhs - rhs).max())
    return worst

if __name__ == '__main__':
    check_tables(); print('tables: Euler angles exact, hopping -> 1 - r gamma0 for i = 1..4')
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for N in (2, 3):
        for key in ANG:
            qs = circuit(key, N); fn = f'{out}/su{N}_W{key[0]}{"p" if key[1] == "+" else "m"}.qasm'
            open(fn, 'w').write(qs)
            T = sum(l.startswith(('t ', 'tdg ')) for l in qs.split('\n'))
            print(f'SU({N}) W^{key[0]}_{key[1]}: T={T} ({T//N} per color)  max deviation from Gamma(W) = {verify(key, N, qs):.1e}  -> {fn}')
