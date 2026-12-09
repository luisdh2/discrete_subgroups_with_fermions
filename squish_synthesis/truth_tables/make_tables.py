"""Build our own squish truth tables (.pla, type fr, '-' outputs on invalid encodings) for the SU(3) groups.

Element (Luis notebook ordered product):  g = w^p C^q E^r [V2^s | V^s] X^t D^u
Input variables (pla column j = x_{j+1}):   p0 p1 q0 q1 r0 r1 [s0 [s1]] [t] [u0 u1]   (each field binary, LSB first;
    value 3 of a 3-valued field is an invalid encoding -> don't care).  D54: s is one bit (power of V2 = V^2).
Outputs: register codes from the paper tables (su3map_codes_source.tex angles, section_hopping.tex eigenvalues), MSB first,
    width = highest bit any element of the group uses.  Angles = notebook Euler angles (verified to diagonalize g).
Paper-table fixes applied (see TODO.md E.x):  theta_3 |0100> was listed twice -> 1.2199 moved to T3_CODE_12199;
    eig |11000> {-i,-i,1} -> {-i,i,1}.
Modes: 'full'   = every element of G gets its code (self-contained circuit for G)
       'select' = elements of the previous chain group get code 0 (Edison's convention for D27/D54)
Usage: python3 make_tables.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER  GROUP...
"""
import sys, json, itertools as it, os
import numpy as np
T3_CODE_12199 = '0011'
GROUPS = sys.argv[5:]; sys.argv = sys.argv[:5]
os.environ['T3FIX'] = f'{T3_CODE_12199},0100'
exec(open('validate_diag.py').read().split("for G in groups:")[0])   # element, vdag, is_diag, ang_tables, eig_table
groups = GROUPS
eig_table = [(b, (27, 9, 0) if b == '11000' and k == (27, 27, 0) else k) for b, k in eig_table]
assert any(k == (27, 9, 0) for b, k in eig_table)
FIELDS = {'D27': [3, 3, 3], 'D54': [3, 3, 3, 2], 'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2], 'S648': [3, 3, 3, 4, 2, 3]}
PREV = {'D54': 'D27', 'S108': 'D54', 'S216': 'S108', 'S648': 'S216'}
TWOPI = 2*np.pi

def code_of(nm, v):
    hits = [b for b, x in ang_tables[nm] if abs(x - v) < 1e-6]
    if not hits: hits = [b for b, x in ang_tables[nm] if abs((x - v + np.pi) % TWOPI - np.pi) < 1e-6]
    if not hits: raise KeyError(f'{nm} value {v:.6f} has no code in the paper table')
    # paper phi_5 lists +-3pi/18 (= +-pi/6) again in the Sigma(648) rows (typo?): take the smallest code
    return sorted(set(hits))[0]

def eig_code(e):
    key = tuple(round((a % 1)*36) % 36 for a in e)
    hits = [b for b, k in eig_table if k == key]
    if not hits: raise KeyError(f'eig {key} not in paper table')
    return hits[0]

def bits_of(idx, F):
    b = []
    for v, k in zip(idx, F):
        b += [v & 1] if k == 2 else [v & 1, (v >> 1) & 1]
    return b

def in_prev(G, idx):
    P = PREV.get(G)
    if P is None: return False
    if G == 'D54': return idx[3] == 0
    if G == 'S108': return idx[3] in (0, 2)          # V^0, V^2 = V2 -> D54
    if G == 'S216': return idx[4] == 0
    if G == 'S648': return idx[5] == 0

for G in groups:
    data = json.load(open(f'{G}_numeric.json')); F = FIELDS[G]
    rows = []
    for d in data:
        idx = tuple(d['idx']); g = element(G, idx); a = d['angles']
        assert is_diag(g, a), (G, idx)
        U = vdag(*a); lam = np.exp(2j*np.pi*np.array(d['eig_arg_over_2pi']))
        assert np.abs(U@np.diag(lam)@U.conj().T - g).max() < 1e-7, ('eig order', G, idx)
        codes = {nm: code_of(nm, v) for nm, v in zip(ORDER, a)}
        codes['eig'] = eig_code(d['eig_arg_over_2pi'])
        rows.append((idx, bits_of(idx, F), codes))
    n = len(rows[0][1])
    allin = list(it.product([0, 1], repeat=n))
    have = {tuple(b): (idx, c) for idx, b, c in rows}
    for mode in ('full', 'select'):
        if mode == 'select' and G not in PREV: continue
        for nm in ORDER + ['eig']:
            used = [c[nm] if not (mode == 'select' and in_prev(G, idx)) else '0'*len(c[nm]) for idx, b, c in rows]
            L = len(used[0]); width = max([L - s.index('1') for s in used if '1' in s] or [1])
            # decode check: low `width` bits with zero prefix must decode back uniquely to the same value
            lines = []
            for x in allin:
                key = ''.join(map(str, x))
                if x in have:
                    idx, c = have[x]
                    out = '0'*width if (mode == 'select' and in_prev(G, idx)) else c[nm][-width:]
                else:
                    out = '-'*width
                lines.append(f'{key} {out}')
            hdr = f'# {G} {nm} mode={mode}; inputs p0 p1 q0 q1 r0 r1 s.. t u.. (LSB first); outputs = paper code low {width} bits, MSB first\n'
            open(f'pla/{G}-{nm}-{mode}.pla', 'w').write(hdr + f'.i {n}\n.o {width}\n.type fr\n.p {len(lines)}\n' + '\n'.join(lines) + '\n.e\n')
        print(G, mode, 'ok', {nm: int(open(f'pla/{G}-{nm}-{mode}.pla').read().split('.o ')[1].split()[0]) for nm in ORDER + ['eig']})
