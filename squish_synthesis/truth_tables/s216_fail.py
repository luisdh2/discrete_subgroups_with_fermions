import sys, collections, itertools as it
import numpy as np
G = 'S216'; src_ = 'edison'; sys.argv = sys.argv[:5]
exec(open('cands2.py').read().split("print(f'{G} {src_}")[0].replace("G = sys.argv[5]; src_ = sys.argv[6]; sys.argv = sys.argv[:5]", "G='S216'; src_='edison'"))
def x_of(i):
    p, q, r, s, t = i
    b = [p & 1, p >> 1, q >> 1, q & 1, r >> 1, r & 1, s >> 1, s & 1, t, 0]
    return int(''.join(map(str, b)), 2)
fails = [idxs[k] for k in new if x_of(idxs[k]) not in cand[k]]
print('fail count', len(fails))
print('by s:', collections.Counter(i[3] for i in fails), ' by (q,r):', collections.Counter(i[1:3] for i in fails))
print('by p:', collections.Counter(i[0] for i in fails))
# alternative element definitions for the failures
inv = lambda M: M.conj().T
alts = {'wCEV^sX': lambda p,q,r,s: w**p*mp(Cm,q)@mp(Em,r)@mp(Vm,s)@Xm,
        'wCEXV^s': lambda p,q,r,s: w**p*mp(Cm,q)@mp(Em,r)@Xm@mp(Vm,s),
        'wCEV^sX^-1': lambda p,q,r,s: w**p*mp(Cm,q)@mp(Em,r)@mp(Vm,s)@inv(Xm),
        'wCEV^-sX': lambda p,q,r,s: w**p*mp(Cm,q)@mp(Em,r)@mp(inv(Vm),s)@Xm,
        'wXCEV^s': lambda p,q,r,s: w**p*Xm@mp(Cm,q)@mp(Em,r)@mp(Vm,s),
        'wCEX^-1V^s': lambda p,q,r,s: w**p*mp(Cm,q)@mp(Em,r)@inv(Xm)@mp(Vm,s)}
Us = {}
for xi in range(len(X)):
    a = [dec(ang_tables[nm], list(outs[nm][xi])) for nm in ORDER]
    if None not in a: Us[xi] = vdag(*a)
for nmA, f in alts.items():
    ok = 0
    for i in [idxs[k] for k in new]:
        g = f(*i[:4]); U = Us.get(x_of(i))
        if U is not None:
            M = U.conj().T@g@U; ok += np.abs(M-np.diag(np.diag(M))).max() < 1e-7
    print(f'{nmA:12s} {ok}/108')
print('--- non-s=3 failures: idx, Edison codes, decoded vs notebook angles')
nbang = {tuple(d['idx']): d['angles'] for d in data}
for i in fails:
    if i[3] == 3: continue
    xi = x_of(i)
    cs = {nm: ''.join(map(str, outs[nm][xi])) for nm in ORDER}
    a = [dec(ang_tables[nm], list(outs[nm][xi])) for nm in ORDER]
    print(i, cs, ' dec', np.round(a, 4), ' nb', np.round(nbang[i], 4))
