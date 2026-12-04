import sys, json, collections, itertools as it
import numpy as np
G = 'S108'
exec(open('reconstruct.py').read().split("res = {}")[0].replace("G = sys.argv[5]\nsys.argv = sys.argv[:5]", "G='S108'"))
low = {Gk: {nm: read_pla(f'{pla_dir}/{Gk}-{nm}.pla') for nm in ORDER + ['eig']} for Gk in ('D27', 'D54')}
# Edison S108 col j = Luis x_{j+1}; D54 col j = x_{7-j}; D27 col j = x_{6-j}
def xor_into(o, o2):
    mm = max(o.shape[1], o2.shape[1]); t = np.zeros((len(o), mm), int)
    t[:, mm-o.shape[1]:] ^= o; t[:, mm-o2.shape[1]:] ^= o2; return t
def codes_for(mode, s54):
    """mode: which lower circuits are XORed in. s54: which Luis var plays D54's s bit (6 = x7, 7 = x8)"""
    cols54 = [s54] + [5, 4, 3, 2, 1, 0]; cols27 = [5, 4, 3, 2, 1, 0]
    C = {}
    for nm in ORDER + ['eig']:
        o = outs[nm]
        if '54' in mode: nn, m, cb = low['D54'][nm]; o = xor_into(o, eval_pla(m, cb, X[:, cols54]).astype(int))
        if '27' in mode: nn, m, cb = low['D27'][nm]; o = xor_into(o, eval_pla(m, cb, X[:, cols27]).astype(int))
        C[nm] = o
    return C
def lookup(g):
    d = np.abs(gs - g[None]).reshape(len(gs), -1).max(1); k = int(d.argmin()); return k if d[k] < 1e-6 else None
def enc(i, smsb):
    p, q, r, s = i; sb = [(s >> 1) & 1, s & 1] if smsb else [s & 1, (s >> 1) & 1]
    return [p & 1, p >> 1, q & 1, q >> 1, r & 1, r >> 1] + sb
xs = {''.join(map(str, x.astype(int))): k for k, x in enumerate(X)}
for mode in ['', '54', '27', '27+54']:
    for s54 in (6, 7):
        if not mode or mode == '27':
            if s54 == 7: continue
        C = codes_for(mode, s54)
        for smsb in (False, True):
            ok = okA = 0
            for k, i in enumerate(idxs):
                xi = xs[''.join(map(str, enc(i, smsb)))]
                a = [dec(ang_tables[nm], list(C[nm][xi])) for nm in ORDER]
                if None in a: continue
                if is_diag(gs[k], a):
                    okA += 1
                    e = dec(eig_table, list(C['eig'][xi]))
                    if e is not None:
                        U = vdag(*a); lam = np.exp(2j*np.pi*np.array(e)/36)
                        ok += lookup(U@np.diag(lam)@U.conj().T) == k
            print(f'mode={mode or "alone":6s} D54 s-bit=x{s54+1} s msb-first={smsb}: angles diagonalize {okA}/108, full (angles+eig) reproduce g {ok}/108')
