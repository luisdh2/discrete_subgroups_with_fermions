"""Quantikz sources of the SU(2) eigenvalue squish circuits exactly as costed in Tab. X: the Clifford+T circuits after
the ZX reduction (final/best/NAME.zx.qasm for consolidation picks, final/stage/<dir>/best.pz.qasm for the pyzx picks).
Wires as in su2_eig_costed_figs.py: q[0..n-1] = x_1..x_n, then the m eigenvalue bits (q[n+m-1] = a_1), then clean ancillas.
Gates: rz(k pi/4) drawn as the phase gate T^k (T, S, ST, Z, ZT, S^dag, T^dag; equal to rz up to a global phase),
h, x (drawn as a NOT, i.e. a lone target), z, cx, cz (two dots).
Checks (statevector, numpy): for every input x the drawn circuit maps |x,0,0> to |x, f(x), 0> with one common phase for
all x, where f is computed from the Toffoli-level circuit (final/best/NAME.qasm or stage/<dir>/best.qasm); T count of the
drawn circuit = Tab. X value in best_all.json.
Usage (from truth_tables): python3 final/polycheck/su2_eig_zx_figs.py OUTDIR [WIDTH]   (WIDTH = columns per row block)"""
import sys, os, re, json, itertools as it
import numpy as np
T = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = sys.argv[1]
WIDTH = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 48
ROWSEP = os.environ.get('ROWSEP', '0.38cm')      # vertical wire spacing
QWIDTH = int(os.environ.get('QWIDTH', '17'))     # gate columns per row block for Q8 (large = one row)
GAP = os.environ.get('GAP', '')                  # e.g. 0.2cm: wire stubs outside the gate group (left and right)
best = json.load(open(os.path.join(T, 'final/best_all.json')))
NIN = {'Q8': 3, 'BT': 5, 'BO': 6}
PH = {1: 'T', 2: 'S', 3: 'ST', 4: 'Z', 5: 'ZT', 6: 'S^\\dagger', 7: 'T^\\dagger'}

def paths(name):
    b = best[name]
    if not os.path.isdir(os.path.join(T, 'final/stage')):   # squish_synthesis layout: circuits/NAME/
        C = os.path.join(os.path.dirname(T), 'circuits', name)
        zx = os.path.join(C, 'clifford_t_pyzx.qasm')
        return (zx if os.path.exists(zx) else os.path.join(C, 'clifford_t.qasm')), os.path.join(C, 'toffoli.qasm')
    if b['src'] == 'consolidation':
        return os.path.join(T, 'final/best', name + '.zx.qasm'), os.path.join(T, 'final/best', name + '.qasm')
    d = os.path.dirname(os.path.join(T, 'final/stage', b['src']))
    # Drawn from the pyzx output of the costed Toffoli circuit. Where best_all.json has no 'how' the costed Clifford+T
    # file is the quizx output best.qz.qasm (same T count; it keeps raw H-CZ-H and swap gates, so it is not drawn).
    # The T-count assert below checks that the drawn circuit has the costed T count. For Q8 this applies to Q8-be-full.
    return os.path.join(d, 'best.pz.qasm'), os.path.join(d, 'best.qasm')

def parse(f):
    txt = open(f).read(); n = int(re.search(r'qreg q\[(\d+)\]', txt).group(1)); g = []
    for l in txt.splitlines():
        l = l.strip()
        if not l or l.startswith(('OPENQASM', 'include', 'qreg', '//')): continue
        m = re.match(r'([a-z]+)(?:\(([^)]*)\))? (.*);', l)
        k, arg, qs = m.group(1), m.group(2), [int(a) for a in re.findall(r'q\[(\d+)\]', m.group(3))]
        if k == 'rz':
            v = eval(arg, {'pi': np.pi}) / (np.pi / 4); e = round(v) % 8
            assert abs(v - round(v)) < 1e-9, l
            if e: g.append(('ph', e, qs[0]))
        elif k in ('h', 'x', 'z'): g.append((k, qs[0]))
        elif k in ('cx', 'cz', 'ccx'): g.append((k, *qs))
        else: raise ValueError(l)
    return n, g

def run(n, g, bits):
    psi = np.zeros((2,) * n, complex); psi[tuple(bits)] = 1
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    for gt in g:
        k = gt[0]
        if k == 'ph': psi = apply1(psi, np.diag([1, np.exp(1j * np.pi * gt[1] / 4)]), gt[2])
        elif k == 'h': psi = apply1(psi, H, gt[1])
        elif k == 'x': psi = np.flip(psi, gt[1])
        elif k == 'z': psi = apply1(psi, np.diag([1, -1]), gt[1])
        elif k == 'cz':
            idx = [slice(None)] * n; idx[gt[1]] = 1; idx[gt[2]] = 1; psi[tuple(idx)] *= -1
        elif k in ('cx', 'ccx'):
            idx = [slice(None)] * n
            for c in gt[1:-1]: idx[c] = 1
            t = gt[-1]; sub = psi[tuple(idx)]; ax = t - sum(1 for c in gt[1:-1] if c < t)
            psi[tuple(idx)] = np.flip(sub, ax)
    return psi

def apply1(psi, U, q):
    return np.moveaxis(np.tensordot(U, psi, axes=([1], [q])), 0, q)

def build(G):
    n = NIN[G]; zxf, tf = paths(f'{G}-eig-full')
    nq, g = parse(zxf); nq2, gt = parse(tf); assert nq == nq2
    tcount = sum(1 for x in g if x[0] == 'ph' and x[1] % 2)
    assert tcount == best[f'{G}-eig-full']['T'], (G, tcount)
    spec = [l.split('#')[0].split() for l in open(os.path.join(T, 'pla', f'{G}-eig-full.pla'))]
    m = int(next(s[1] for s in spec if s and s[0] == '.o'))
    phase = None
    for x in it.product((0, 1), repeat=n):
        ref = run(nq, gt, list(x) + [0] * (nq - n)); out = run(nq, g, list(x) + [0] * (nq - n))
        i = np.unravel_index(np.argmax(abs(ref)), ref.shape)
        assert abs(abs(ref[i]) - 1) < 1e-9 and not any(i[n + m:]) and list(i[:n]) == list(x), (G, x, 'toffoli ref')
        assert abs(abs(out[i]) - 1) < 1e-6, (G, x, 'zx output differs')
        ph = out[i] / ref[i]
        if phase is None: phase = ph
        assert abs(ph - phase) < 1e-6, (G, x, 'relative phase')
    rows = [f'x{i}' for i in range(1, n + 1)] + [f'a{i}' for i in range(1, m + 1)] + [f's{i}' for i in range(1, nq - n - m + 1)]
    def mp(q):
        if q < n: return q
        if q < n + m: return rows.index(f'a{n + m - q}')
        return rows.index(f's{q - n - m + 1}')
    dg = [(x[0], x[1], mp(x[2])) if x[0] == 'ph' else (x[0], *[mp(q) for q in x[1:]]) for x in g]
    counts = {k: sum(1 for x in g if x[0] == k) for k in ('cx', 'cz', 'h', 'x', 'z', 'ph')}
    return rows, dg, dict(T=tcount, anc=nq - n - m, gates=len(g), **counts), n, m

def wires(gt):
    return [gt[2]] if gt[0] == 'ph' else list(gt[1:])

def columns(gates, nrows):
    last = [-1] * nrows; occ = []; out = []
    for g in gates:
        w = wires(g); lo, hi = min(w), max(w)
        c = max(last[x] for x in w) + 1
        while c < len(occ) and any(not (hi < a or lo > b) for a, b in occ[c]): c += 1
        while len(occ) <= c: occ.append([])
        occ[c].append((lo, hi)); out.append((c, g))
        for x in w: last[x] = c
    return out, len(occ)

def quantikz(G, rows, dg, n, m, width):
    placed, nc = columns(dg, len(rows))
    cells = [[''] * nc for _ in rows]
    for c, g in placed:
        k = g[0]
        if k == 'ph': cells[g[2]][c] = f'\\gate{{{PH[g[1]]}}}'
        elif k == 'h': cells[g[1]][c] = '\\gate{H}'
        elif k == 'z': cells[g[1]][c] = '\\gate{Z}'
        elif k == 'x': cells[g[1]][c] = '\\targ{}'
        elif k == 'cx':
            a, t = g[1], g[2]
            cells[a][c] = f'\\ctrl{{{t - a}}}'; cells[t][c] = '\\targ{}'
        elif k == 'cz':
            a, b = sorted(g[1:]); cells[a][c] = f'\\ctrl{{{b - a}}}'; cells[b][c] = '\\control{}'
    name = {'Q8': r'\mathbb{Q}_8', 'BT': r'\mathbb{BT}', 'BO': r'\mathbb{BO}'}[G]
    heads = []
    for r in rows:
        k, j = r[0], int(r[1:])
        lead = {('x', 1): f'\\lstick[{n}]{{${name}$}} ', ('a', 1): f'\\lstick[{m}]{{$a$}} '}.get((k, j), '')
        ket = f'$\\ket{{x_{j}}}$' if k == 'x' else f'$\\ket{{0}}_{{{k}_{j}}}$'
        heads.append(lead + f'\\midstick{{{ket}}}')
    short = [f'\\midstick{{$x_{r[1:]}$}}' if r[0] == 'x' else f'\\midstick{{${r[0]}_{r[1:]}$}}' for r in rows]
    nblk = -(-nc // width); width = -(-nc // nblk)
    blocks = []
    for b in range(nblk):
        lo, hi = b * width, min(nc, (b + 1) * width)
        cs = [row[lo:hi] for row in cells]
        cs[0][0] += f'\\gategroup[{len(rows)},steps={hi - lo},style={{cgroup=cSquish}},background]{{}}'
        hd = heads if b == 0 else short
        sep = f' &[{GAP}] ' if GAP else ' & '
        body = ' \\\\\n'.join('  ' + h + sep + ' & '.join(c) + sep for h, c in zip(hd, cs))
        blocks.append('\\begin{quantikz}[classical gap=0.08cm,row sep={'+ROWSEP+',between origins},column sep=0.12cm]\n' + body + '\n\\end{quantikz}')
    return ('\\documentclass[border=2pt]{standalone}\n\\usepackage{latexsym,amsmath,amssymb,amsthm,lmodern}\n\\usepackage{tikz}\n'
            '\\usetikzlibrary{quantikz2}\n\\input{circuit_colors}\n% generated by truth_tables/final/polycheck/su2_eig_zx_figs.py\n'
            '\\begin{document}\n\\begin{tabular}{@{}l@{}}\n' + ' \\\\[6pt]\n'.join(blocks) + '\n\\end{tabular}\n\\end{document}\n'), nc, nblk

if __name__ == '__main__':
    for G in ('Q8', 'BT', 'BO'):
        rows, dg, stats, n, m = build(G)
        w = {'Q8': QWIDTH}.get(G, WIDTH)
        src, nc, nb = quantikz(G, rows, dg, n, m, w)
        open(os.path.join(OUT, f'{G}_eig_squish_costed.tex'), 'w').write(src)
        print(G, 'rows', len(rows), 'columns', nc, 'blocks', nb, json.dumps(stats))
