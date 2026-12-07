"""End-to-end physics check of a set of SU(3) squish circuits (one per angle) for one group.

For every element g (notebook ordering, input bits as in make_tables.bits_of): simulate each angle's circuit on g's input,
decode its output code to an angle with the code->value map of the ORIGINAL table for that angle (codes the original table
never uses fire no rotation -> 0), build V^dag from the six decoded angles (paper Eq. su3euler) and require
V^dag diag(lam) V = g with the notebook eigenvalue order.  Also checks inputs restored and ancillas clean.
'select' circuits: elements of the previous chain group must output code 0 (they are handled by the smaller group's circuit
and are not checked against g here); every other element is checked as above.
Usage: python3 verify_e2e.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER GROUP MODE t1=QASM[:SPEC[:BASIS.json]] ... p5=...\n(SPEC defaults to run_local/pla/GROUP-ANGLE-MODE.pla; give it for relabeled codes)
"""
import sys, json, os, re, itertools
import numpy as np
G, MODE = sys.argv[5], sys.argv[6]; circ = dict(a.split('=', 1) for a in sys.argv[7:]); sys.argv = sys.argv[:5]
os.environ['T3FIX'] = '0011,0100'
exec(open('validate_diag.py').read().split("for G in groups:")[0])   # element, vdag, ORDER
src = open('make_tables.py').read(); exec(src[src.index('FIELDS = '):src.rindex('for G in groups:')])
from synth import simulate
from consolidate import parse

data = json.load(open(f'{G}_numeric.json'))
def rows(f): return {m[1]: m[2] for m in re.finditer(r'^([01]+) ([01]+)$', open(f).read(), re.M)}
bad = 0; checked = 0; gates = {}; cmap = {}; width = {}
for k, nm in enumerate(ORDER):
    qf, _, specf = circ[nm].partition(':')            # nm=QASM[:SPEC[:BASIS.json]]  SPEC = the table (code assignment) it was made for
    specf, _, basisf = specf.partition(':')
    if basisf:                                        # base-angle code: bit j fires a rotation by B[j]*pi -> angle = pi * sum of set bits
        nq, gl = parse(open(qf).read()); gates[nm] = (nq, gl); Bj = json.load(open(basisf))['basis']; width[nm] = len(Bj)
        cmap[nm] = {''.join(c): np.pi * sum(b for b, ch in zip(Bj, c) if ch == '1') for c in itertools.product('01', repeat=len(Bj))}
        continue
    nq, gl = parse(open(qf).read()); gates[nm] = (nq, gl)
    orig = {x: c for x, c in rows(specf or f'run_local/pla/{G}-{nm}-{MODE}.pla').items() if '-' not in c}
    width[nm] = len(next(iter(orig.values())))
    m = {}
    for d in data:
        x = ''.join(map(str, bits_of(tuple(d['idx']), FIELDS[G])))
        if MODE == 'select' and in_prev(G, tuple(d['idx'])): continue
        if x not in orig: continue                      # don't-care row of SPEC: any output is fine
        c = orig[x]; v = d['angles'][k]
        assert c not in m or abs(m[c] - v) < 1e-9, (nm, c, m.get(c), v)
        m[c] = v
    cmap[nm] = m
n = len(bits_of(tuple(data[0]['idx']), FIELDS[G]))
for d in data:
    idx = tuple(d['idx']); x = [int(b) for b in bits_of(idx, FIELDS[G])]; a = []; prev = MODE == 'select' and in_prev(G, idx)
    for nm in ORDER:
        nq, gl = gates[nm]; wd = width[nm]; s = simulate(nq, gl, x)
        if s[:n] != x or any(s[n + wd:]): bad += 1; print('dirty', nm, idx)
        c = ''.join(map(str, s[n:n + wd]))
        if prev:
            if set(c) != {'0'}: bad += 1; print('select: previous-group element not 0', nm, idx, c)
        a.append(cmap[nm].get(c, 0.0))
    if prev: continue
    if os.environ.get("DBG"): print("ANG", idx, np.round(a, 4))
    lam = np.exp(2j*np.pi*np.array(d['eig_arg_over_2pi'])); U = vdag(*a); checked += 1
    if np.abs(U @ np.diag(lam) @ U.conj().T - element(G, idx)).max() > 1e-7:
        bad += 1; print('NOT DIAGONALIZED', idx, np.round(a, 4))
print(f'{G} {MODE}: {checked} elements checked end-to-end, {bad} failures')
