"""Fill the 6 S648 elements whose notebook angles came out Null (notebook Which[] without default when theta1=0).
Search theta2 and phi2 (theta1=theta3=phi4=phi5=0 kept from the notebook) so that Vdag^+ g Vdag = diag(notebook eig order)."""
import sys, json, itertools as it
import numpy as np
from scipy.optimize import minimize
sys.argv = sys.argv[:5]
exec(open('validate_diag.py').read().split("for G in groups:")[0])
d = json.load(open('S648_numeric.json'))
cands = sorted({round(v, 10) for nm in ('t2',) for b, v in ang_tables[nm]})
p2c = sorted({v for b, v in ang_tables['p2']})
for x in d:
    if None not in x['angles']: continue
    g = element('S648', tuple(x['idx'])); lam = np.exp(2j*np.pi*np.array(x['eig_arg_over_2pi']))
    sols = []
    for t2 in np.linspace(-np.pi, np.pi, 3601):
        for p2 in [0.0] + p2c:
            a = [0, t2, 0, p2, 0, 0]; U = vdag(*a)
            if np.abs(U@np.diag(lam)@U.conj().T - g).max() < 1e-2: sols.append((t2, p2))
    # refine
    out = []
    for t2, p2 in sols[:50]:
        f = lambda v: np.abs(vdag(0, v[0], 0, v[1], 0, 0)@np.diag(lam)@vdag(0, v[0], 0, v[1], 0, 0).conj().T - g).max()
        r = minimize(f, [t2, p2], method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-14, 'maxiter': 4000})
        if r.fun < 1e-9: out.append(tuple(np.round(r.x, 8)))
    out = sorted(set(out))
    print(x['idx'], 'solutions (theta2, phi2):', out[:6])
    intab = [(t, p) for t, p in out if any(abs(t - v) < 1e-6 for b, v in ang_tables['t2']) and any(abs(p - v) < 1e-6 for b, v in ang_tables['p2'])]
    print('   in paper tables:', intab[:4])
