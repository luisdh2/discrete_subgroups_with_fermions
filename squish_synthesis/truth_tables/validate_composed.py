"""Validity of the COMPOSED squish circuits: the register code for an element of G is the XOR of the circuits of
every group in the chain D27 < D54 < S108 < S216 < S648 up to G, each acting on its own input prefix
(Luis variables x_1..x_{n_k}; Edison's .pla columns are Luis variables reversed, col j = x_{n_k - j}).
Decoded angles (paper tables) are tested for actually diagonalizing g; eigen codes against the paper eig table.
Usage: python3 validate_composed.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER GROUP...
"""
import sys, json, itertools as it, collections
import numpy as np

src = open('validate_diag.py').read().split("for G in groups:")[0]
exec(src)   # element, vdag, is_diag, ang_tables, eig_table, parsers, ANG, ORDER

ORIENT = {}
CHAIN = ['D27', 'D54', 'S108', 'S216', 'S648']
NIN = {}
for G in CHAIN:
    NIN[G] = min(q for _, q in ANG[G][False])


def luis_funcs(G, nm):
    angles = ANG[G][True] if nm == 'eig' else ANG[G][False]
    if nm == 'eig':
        return [parse(p) for p, _ in angles]
    pos = 0
    for k in ORDER:
        m = read_pla(f'{pla_dir}/{G}-{k}.pla')[1]
        if k == nm:
            return [parse(p) for p, _ in angles[pos:pos+m]]
        pos += m


def source_eval(srcname, Gk, nm, X):
    """X: Luis-variable bit matrix for the full group (n_G columns). Returns int matrix (rows, m_k), bit order as Luis/pla."""
    n_k = NIN[Gk]
    Xk = X[:, :n_k]
    if srcname == 'luis':
        return np.array([evalp(P, Xk) for P in luis_funcs(Gk, nm)]).T.astype(int)
    n, m, cubes = read_pla(f'{pla_dir}/{Gk}-{nm}.pla')
    Xe = Xk[:, ::-1] if ORIENT.get(Gk, 'rev') == 'rev' else Xk
    Xe = np.concatenate([Xe, np.zeros((len(Xe), max(0, n - n_k)), bool)], 1)
    return eval_pla(m, cubes, Xe).astype(int)


def composed(srcname, G, nm, X):
    chain = CHAIN[:CHAIN.index(G) + 1]
    outs = [source_eval(srcname, Gk, nm, X) for Gk in chain]
    m = max(o.shape[1] for o in outs)
    tot = np.zeros((len(X), m), int)
    for o in outs:   # align low bits (rightmost column = LSB, as in the paper codes)
        tot[:, m - o.shape[1]:] ^= o
    return tot


def decode(nm, bits):
    m = len(bits); key = ''.join(map(str, bits))
    c = [(b, v) for b, v in ang_tables[nm] if b[-m:] == key and set(b[:-m]) <= {'0'}]
    if not c:
        c = [(b, v) for b, v in ang_tables[nm] if b == key[-len(b):] and set(key[:-len(b)]) <= {'0'}]
    return c[0][1] if c else None


def eig_key(g):
    l = np.angle(np.linalg.eigvals(g))/(2*np.pi)
    return l


def field_layouts(G):
    sizes = FIELDS[G]; widths = [1 if k == 2 else 2 for k in sizes]
    base = list(range(3))
    for tail in it.permutations(range(3, len(sizes))):
        for msb in it.product([False, True], repeat=len(sizes)):
            yield base + list(tail), msb, widths


def encode2(idx, lay):
    order, msb, widths = lay
    bits = []
    for f in order:
        b = [(idx[f] >> j) & 1 for j in range(widths[f])]
        bits += b[::-1] if msb[f] else b
    return bits


for G in groups:
    data = json.load(open(f'{G}_numeric.json'))
    idxs = [tuple(d['idx']) for d in data]
    gs = [element(G, i) for i in idxs]
    for srcname in ('edison', 'luis'):
        best = None
        for lay in field_layouts(G):
            X = np.array([encode2(i, lay) for i in idxs], bool)
            codes = {nm: composed(srcname, G, nm, X) for nm in ORDER}
            ok = 0; fails = collections.Counter(); undec = 0
            for k, g in enumerate(gs):
                a = [decode(nm, list(codes[nm][k])) for nm in ORDER]
                if None in a: undec += 1; continue
                if is_diag(g, a): ok += 1
                else: fails[idxs[k][3:] if len(idxs[k]) > 3 else ()] += 1
            if best is None or ok > best[0]:
                best = (ok, lay, undec, fails)
            if ok == len(gs): break
        ok, lay, undec, fails = best
        print(f'{G:5s} {srcname:6s} composed angle circuits diagonalize {ok:3d}/{len(gs)}  undecodable={undec}  '
              f'layout(order={lay[0]}, msb-first={lay[1]})  failures by (s,t,u)={dict(fails)}')


# ---------------- "select" semantics: use only the circuit of the smallest chain group containing g -------------
def group_elements(Gk):
    d = json.load(open(f'{Gk}_numeric.json'))
    return np.array([element(Gk, tuple(x['idx'])) for x in d])


def smallest_group(g, upto):
    for Gk in CHAIN[:CHAIN.index(upto) + 1]:
        M = SUB[Gk]
        if (np.abs(M - g[None]).reshape(len(M), -1).max(1) < 1e-7).any():
            return Gk
    return None


print('--- select semantics ---')
ORIENT = {}
for G in groups:
  for orient in ('rev', 'id'):
    ORIENT.update({Gk: orient for Gk in ('S108', 'S216', 'S648')})
    if G in ('D27', 'D54') and orient == 'id': continue
    SUB = {Gk: group_elements(Gk) for Gk in CHAIN[:CHAIN.index(G) + 1]}
    data = json.load(open(f'{G}_numeric.json'))
    idxs = [tuple(d['idx']) for d in data]
    gs = [element(G, i) for i in idxs]
    owner = [smallest_group(g, G) for g in gs]
    for srcname in ('edison', 'luis'):
        best = None
        for lay in field_layouts(G):
            X = np.array([encode2(i, lay) for i in idxs], bool)
            per = {Gk: {nm: source_eval(srcname, Gk, nm, X) for nm in ORDER} for Gk in SUB}
            ok = 0; fails = collections.Counter(); undec = 0
            for k, g in enumerate(gs):
                a = [decode(nm, list(per[owner[k]][nm][k])) for nm in ORDER]
                if None in a: undec += 1; fails[owner[k] + ':undecodable'] += 1; continue
                if is_diag(g, a): ok += 1
                else: fails[owner[k]] += 1
            if best is None or ok > best[0]: best = (ok, lay, undec, fails)
            if ok == len(gs): break
        ok, lay, undec, fails = best
        print(f'{G:5s} edison-cols={orient} {srcname:6s} select: {ok:3d}/{len(gs)} diagonalized; failures by owning group {dict(fails)}; '
              f'layout(order={lay[0]}, msb-first={lay[1]}); owners {dict(collections.Counter(owner))}')
