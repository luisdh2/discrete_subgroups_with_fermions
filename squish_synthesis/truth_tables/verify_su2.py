"""End-to-end physics check of SU(2) theta/beta squish circuits (any code assignment, with don't cares).

Each circuit comes with the table it was synthesized for (SPEC .pla: its own code assignment, '-' rows = don't care).
The code -> angle map is read off SPEC's care rows (element -> code) and the notebook angle of each element; codes SPEC never
uses fire no rotation (angle 0).  For every element g: simulate both circuits, decode (theta, beta), build
U = e^{i beta Z} e^{i theta Y} (notebook convention, alpha dropped) and require U^dag g U = diag(lam) in the notebook order.
'select': elements of the smaller chain group must output 0 and are not checked against g.
Usage: python3 verify_su2.py GROUP MODE TH_QASM TH_SPEC BE_QASM BE_SPEC
"""
import sys, json, re, math
import numpy as np
from scipy.linalg import expm
G, MODE, thq, ths, beq, bes = sys.argv[1:7]
src = open('make_tables_su2.py').read()
exec(src[src.index('I2 = '):src.index('ap, am =')])                     # element()
from synth import simulate
from consolidate import parse
Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.]).astype(complex)
NIN = {'Q8': 3, 'BT': 5, 'BO': 6}[G]
PREV = {'BO': lambda x: x[5] == 0, 'BT': lambda x: x[3:5] == [0, 0]}
data = json.load(open(f'{G}_numeric.json'))
def xbits(idx): return [idx[0], idx[1], idx[2]] + ([idx[3] & 1, idx[3] >> 1] if NIN > 3 else []) + ([idx[4]] if NIN > 5 else [])
def spec(f, k):
    rows = {m[1]: m[2] for m in re.finditer(r'^([01]+) ([01-]+)$', open(f).read(), re.M)}
    cm = {}
    for d in data:
        x = xbits(d['idx']); c = rows[''.join(map(str, x))]
        if '-' in c or (MODE == 'select' and PREV[G](x)): continue
        v = d['angles'][k]
        assert c not in cm or abs(cm[c] - v) < 1e-9, (f, c, cm.get(c), v)
        cm[c] = v
    return cm, len(next(iter(rows.values())))
def spec_or_basis(f, k):                          # SPEC or SPEC:BASIS.json (base-angle code: angle = pi * sum of set bits)
    f, _, bf = f.partition(':')
    if not bf: return spec(f, k)
    import itertools; B = json.load(open(bf))['basis']
    return {''.join(c): math.pi * sum(b for b, ch in zip(B, c) if ch == '1') for c in itertools.product('01', repeat=len(B))}, len(B)
C = {'th': (parse(open(thq).read()), *spec_or_basis(ths, 0)), 'be': (parse(open(beq).read()), *spec_or_basis(bes, 2))}
bad = checked = 0
for d in data:
    x = xbits(d['idx']); prev = MODE == 'select' and PREV[G](x); ang = {}
    for nm, ((nq, gl), cm, w) in C.items():
        s = simulate(nq, gl, x)
        if s[:NIN] != x or any(s[NIN + w:]): bad += 1; print('dirty', nm, d['idx'])
        c = ''.join(map(str, s[NIN:NIN + w]))
        if prev and set(c) != {'0'}: bad += 1; print('select: smaller-group element not 0', nm, d['idx'], c)
        ang[nm] = cm.get(c, 0.0)
    if prev: continue
    g = element(tuple(d['idx'])); lam = np.exp(2j*np.pi*np.array(d['eig_arg_over_2pi']))
    U = expm(1j*Z*ang['be']) @ expm(1j*Y*ang['th']); checked += 1
    if not np.allclose(U.conj().T @ g @ U, np.diag(lam)): bad += 1; print('NOT DIAGONALIZED', d['idx'], ang)
print(f'{G} {MODE}: {checked} elements checked end-to-end, {bad} failures')
