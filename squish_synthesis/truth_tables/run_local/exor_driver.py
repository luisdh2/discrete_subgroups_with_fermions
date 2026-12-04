"""Heuristic multi-output ESOP minimization with don't cares via ABC &exorcism.
exorcism needs a fully specified function, so don't-care rows are filled several ways (all 0, values of an existing
ESOP, random) and each fill is minimized as a minterm cover; the best verified result (cubes, then literals) is kept.
Usage: python3 exor_driver.py TRUTH.pla OUT.pla [n_random=8] [quality=4] [existing_esop.pla ...]"""
import sys, os, subprocess, random, tempfile
from esop_sat import read_fr, verify
from synth import read_esop
ABC = os.path.expanduser('~/tools/abc/abc')

def all_rows(path):
    n = m = None; rows = []
    for ln in open(path):
        ln = ln.split('#')[0].strip()
        if ln.startswith('.i '): n = int(ln.split()[1])
        elif ln.startswith('.o '): m = int(ln.split()[1])
        elif ln and ln[0] in '01':
            x, y = ln.split(); rows.append((x, y))
    return n, m, rows

def eval_esop(cubes, x, m):
    v = [0]*m
    for a, b in cubes:
        if all(ch == '-' or ch == xi for ch, xi in zip(a, x)):
            v = [vi ^ int(bi) for vi, bi in zip(v, b)]
    return ''.join(map(str, v))

def exorcism(n, m, filled, q, tmp):
    fin, fout = os.path.join(tmp, 'in.pla'), os.path.join(tmp, 'out.pla')
    cubes = [(x, y) for x, y in filled if '1' in y]
    open(fin, 'w').write(f'.i {n}\n.o {m}\n.type esop\n.p {len(cubes)}\n' + ''.join(f'{x} {y}\n' for x, y in cubes) + '.e\n')
    subprocess.run([ABC, '-c', f'&exorcism -Q {q} {fin} {fout}'], capture_output=True, timeout=3600)
    return read_esop(fout)[2]

def main():
    truth, out = sys.argv[1], sys.argv[2]
    nr = int(sys.argv[3]) if len(sys.argv) > 3 else 8; q = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    seeds = sys.argv[5:]
    n, m, rows = all_rows(truth); care = read_fr(truth)[2]
    fills = {'zero': [(x, y.replace('-', '0')) for x, y in rows]}
    for s in seeds:
        if os.path.exists(s):
            c = read_esop(s)[2]
            fills['from:' + os.path.basename(s)] = [(x, y if '-' not in y else eval_esop(c, x, m)) for x, y in rows]
    rng = random.Random(1)
    for r in range(nr):
        fills[f'rand{r}'] = [(x, ''.join(ch if ch != '-' else str(rng.randint(0, 1)) for ch in y)) for x, y in rows]
    best = None; report = []
    with tempfile.TemporaryDirectory() as tmp:
        for name, filled in fills.items():
            cubes = exorcism(n, m, filled, q, tmp)
            verify(n, m, care, cubes)
            lits = sum(ch != '-' for a, _ in cubes for ch in a)
            report.append((len(cubes), lits, name))
            if best is None or (len(cubes), lits) < (len(best), best_l): best, best_l, best_n = cubes, lits, name
    with open(out, 'w') as f:
        f.write(f'# exorcism -Q {q} from {truth}: {len(best)} cubes, {best_l} literals (fill {best_n})\n')
        f.write(f'.i {n}\n.o {m}\n.type esop\n.p {len(best)}\n' + ''.join(f'{a} {b}\n' for a, b in best) + '.e\n')
    print(f'{truth}: exorcism best {len(best)} cubes {best_l} lits ({best_n}); all: {sorted(report)[:4]}', flush=True)

if __name__ == '__main__':
    main()
