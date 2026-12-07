"""Layout-free inversion of Edison's .pla circuits.
For every input bitstring x of G's circuits, decode the 6 angle codes (paper tables) -> Vdag(x), and the eig code
-> ordered eigenvalues lam(x).  Then g(x) = Vdag diag(lam) Vdag^+ is fully determined; look it up in G.
Also report the set of G elements that Vdag(x) diagonalizes (without eig).  This reveals Edison's input encoding
without assuming any field layout.
Usage: python3 reconstruct.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER GROUP"""
import sys, json, collections, itertools as it
import numpy as np
G = sys.argv[5]
sys.argv = sys.argv[:5]
src = open('validate_diag.py').read().split("for G in groups:")[0]
exec(src)

data = json.load(open(f'{G}_numeric.json'))
idxs = [tuple(d['idx']) for d in data]
gs = np.array([element(G, i) for i in idxs])

def dec(table, bits):
    m = len(bits); key = ''.join(map(str, bits))
    c = [v for b, v in table if b[-m:] == key and set(b[:-m]) <= {'0'}]
    return c[0] if c else None

plas = {nm: read_pla(f'{pla_dir}/{G}-{nm}.pla') for nm in ORDER + ['eig']}
n = plas['t1'][0]
X = np.array(list(it.product([0, 1], repeat=n)), bool)
outs = {nm: eval_pla(m, cubes, X).astype(int) for nm, (nn, m, cubes) in plas.items()}

def lookup(g):
    d = np.abs(gs - g[None]).reshape(len(gs), -1).max(1)
    k = int(d.argmin()); return k if d[k] < 1e-6 else None

res = {}
for xi, x in enumerate(X):
    a = [dec(ang_tables[nm], list(outs[nm][xi])) for nm in ORDER]
    e = dec(eig_table, list(outs['eig'][xi]))
    U = vdag(*a) if None not in a else None
    diagd = [] if U is None else [k for k, g in enumerate(gs) if is_diag(g, a)]
    hit = None
    if U is not None and e is not None:
        lam = np.exp(2j*np.pi*np.array(e)/36)
        hit = lookup(U@np.diag(lam)@U.conj().T)
    res[''.join(map(str, x.astype(int)))] = (a is not None and None not in a, e, diagd, hit)

hits = {k: v[3] for k, v in res.items() if v[3] is not None}
print(f'{G}: {len(X)} inputs; angle-decodable {sum(v[0] for v in res.values())}; '
      f'g(x) in group for {len(hits)} inputs, {len(set(hits.values()))} distinct elements')
cnt = collections.Counter(len(set(v[2])) for v in res.values())
print('  #elements diagonalized by Vdag(x):', dict(sorted(cnt.items())))
for k in sorted(res)[:0]: pass
# show mapping input -> element index tuple for hits
by = collections.defaultdict(list)
for k, h in hits.items(): by[idxs[h]].append(k)
json.dump({' '.join(map(str, i)): v for i, v in by.items()}, open(f'/tmp/claude-1000/-home-hlamm-Desktop-QC-fermion-primitives/7a19dc61-65d6-40e8-b04e-63329faf95db/scratchpad/recon_{G}.json', 'w'), indent=0)
for i in sorted(by)[:60]: print('  ', i, by[i])
