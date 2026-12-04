"""Check the paper's d=1,2 spinor blocks (Figs. wsu2_1d, wsu312d) are exact fermionic lifts of iW^i_pm (Tab. 12spinor_angles).
Block on wires 0..N (top = first spinor mode of color c, bottom = second, colors in between):
  CX(bottom->top), CZ(bottom, each middle wire), C-R_{X,Y}(alpha)[top -> bottom], C-R_Z(phi)[top -> bottom], undo."""
import numpy as np, itertools as it
I = 1j; X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -I], [I, 0]]); Z = np.diag([1, -1])
R = lambda P, a: np.cos(a/2)*np.eye(2) - I*np.sin(a/2)*P
def block(N, P, al, ph):
    n = N + 1; top, bot = 0, N; D = 2**n
    b = lambda s, q: (s >> (n-1-q)) & 1                      # wire 0 = most significant (drawn on top)
    def perm(f):
        U = np.zeros((D, D), complex)
        for s in range(D): a, t = f(s); U[t, s] += a
        return U
    CX = perm(lambda s: (1, s ^ (b(s, bot) << (n-1-top))))
    CZ = perm(lambda s: ((-1)**(b(s, bot)*sum(b(s, q) for q in range(1, N))), s))
    G = R(Z, ph) @ R(P, al)
    U = np.zeros((D, D), complex)
    for s in range(D):
        if b(s, top):
            x = b(s, bot)
            for y in (0, 1): U[(s & ~(1 << (n-1-bot))) | (y << (n-1-bot)), s] += G[y, x]
        else: U[s, s] = 1
    return CX @ CZ @ U @ CZ @ CX, n, b
def adag(k, n, b, rev):
    D = 2**n; M = np.zeros((D, D))
    for s in range(D):
        if not b(s, k):
            str_ = range(k) if not rev else range(k+1, n)
            M[s | (1 << (n-1-k)), s] = (-1)**sum(b(s, q) for q in str_)
    return M
rows = {'W1+': (X, -np.pi/2, np.pi, np.array([[I, -1], [1, -I]])/np.sqrt(2)),
        'W1-': (X,  np.pi/2, np.pi, np.array([[I, 1], [-1, -I]])/np.sqrt(2)),
        'W2+': (Y, -np.pi/2, np.pi, np.array([[I, I], [I, -I]])/np.sqrt(2)),
        'W2-': (Y,  np.pi/2, np.pi, np.array([[I, -I], [-I, -I]])/np.sqrt(2))}
for N in (2, 3):
    for k, (P, al, ph, Wt) in rows.items():
        U, n, b = block(N, P, al, ph); out = []
        for rev in (False, True):
            A = [adag(q, n, b, rev) for q in range(n)]; modes = [0, N]
            vac = np.zeros(2**n); vac[0] = 1
            W = np.array([[A[i][:, 0] @ U @ A[j][:, 0] for j in modes] for i in modes])   # one-particle block
            gauss = all(np.allclose(U @ A[j] @ U.conj().T, sum(W[a, c]*A[i] for a, i in enumerate(modes)))
                        for c, j in enumerate(modes))
            spect = all(np.allclose(U @ A[q] @ U.conj().T, A[q]) for q in range(1, N))
            ph_ = np.vdot(W.flatten(), Wt.flatten()); ok = np.allclose(W*ph_/abs(ph_), Wt) or np.allclose(W, Wt.T*ph_/abs(ph_))
            out.append(f"JW{'-rev' if rev else ''}: lift {gauss}, spectators {spect}, block~table {ok}")
        print(f'SU({N}) {k}:', ' | '.join(out))
