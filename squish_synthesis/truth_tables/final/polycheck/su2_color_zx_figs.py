"""Quantikz source of the SU(2) color squish circuit exactly as costed in Eq. (eq:su2_color_sqcosts): the theta and beta
circuits after the ZX reduction (Clifford+T), drawn on one set of wires. Only Q8 is drawn by default; the BT and BO circuits
(229 and 871 gates) are in the repository as qasm, and can be drawn with the group names as extra arguments.
Files: consolidation picks final/best/NAME.zx.qasm, staged picks final/stage/<dir>/best.pz.qasm (Toffoli-level reference:
final/best/NAME.qasm or final/stage/<dir>/best.qasm).
Wires as in su2_costed_figs.py: q[0..n-1] = x_1..x_n, then the w output bits (q[n+w-1] = p_1/q_1, the code LSB), then
clean ancillas shared by the two circuits. Gate conventions as in su2_eig_zx_figs.py.
Checks (statevector): per register and for the merged drawing, every input |x,0,0> goes to |x, f(x), 0> with one common
phase, f taken from the Toffoli-level circuit; the T count of each register equals best_all.json.
Usage (from truth_tables): python3 final/polycheck/su2_color_zx_figs.py OUTDIR [G ...]"""
import sys, os, json, itertools as it
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from su2_eig_zx_figs import paths, parse, run, columns, PH, best, NIN, T

OUT = sys.argv[1]
GROUPS = sys.argv[2:] or ['Q8']
ROWSEP = os.environ.get('ROWSEP', '0.38cm')      # vertical wire spacing
QWIDTH = int(os.environ.get('QWIDTH', '20'))     # gate columns per row block for Q8 (large = one row)
W = {'Q8': 2, 'BT': 3, 'BO': 3}

def check(nq, gz, gt, n, w, tag):
    phase = None; f = {}
    for x in it.product((0, 1), repeat=n):
        ref = run(nq, gt, list(x) + [0] * (nq - n)); out = run(nq, gz, list(x) + [0] * (nq - n))
        i = np.unravel_index(np.argmax(abs(ref)), ref.shape)
        assert abs(abs(ref[i]) - 1) < 1e-9 and list(i[:n]) == list(x) and not any(i[n + w:]), (tag, x, 'toffoli ref')
        assert abs(abs(out[i]) - 1) < 1e-6, (tag, x, 'zx output differs')
        ph = out[i] / ref[i]; phase = ph if phase is None else phase
        assert abs(ph - phase) < 1e-6, (tag, x, 'relative phase')
        f[x] = i[n:n + w]
    return f

def build(G):
    n = NIN[G]; w = W[G]; regs = []; anc = 0; stats = {}
    for r, lab in (('th', 'p'), ('be', 'q')):
        name = f'{G}-{r}-full'; zf, tf = paths(name)
        nq, gz = parse(zf); nq2, gt = parse(tf); assert nq == nq2, name
        tc = sum(1 for g in gz if g[0] == 'ph' and g[1] % 2); assert tc == best[name]['T'], (name, tc)
        f = check(nq, gz, gt, n, w, name)
        regs.append((lab, nq, gz, f)); anc = max(anc, nq - n - w)
        stats[r] = dict(T=tc, gates=len(gz), anc=nq - n - w, src=os.path.relpath(zf, T))
    rows = [f'x{i}' for i in range(1, n + 1)] + [f'p{i}' for i in range(1, w + 1)] + [f'q{i}' for i in range(1, w + 1)] + \
           [f's{i}' for i in range(1, anc + 1)]
    dg = []
    for lab, nq, gz, f in regs:
        def mp(q):
            if q < n: return q
            if q < n + w: return rows.index(f'{lab}{n + w - q}')
            return rows.index(f's{q - n - w + 1}')
        dg += [(g[0], g[1], mp(g[2])) if g[0] == 'ph' else (g[0], *[mp(q) for q in g[1:]]) for g in gz]
    # merged drawing: same map on the row layout, one common phase
    N = len(rows); phase = None
    for x in it.product((0, 1), repeat=n):
        out = run(N, dg, list(x) + [0] * (N - n))
        want = [0] * N; want[:n] = x
        for lab, nq, gz, f in regs:
            for q in range(n, n + w): want[rows.index(f'{lab}{n + w - q}')] = f[x][q - n]
        a = out[tuple(want)]; assert abs(abs(a) - 1) < 1e-6, (G, x, 'merged')
        phase = a if phase is None else phase; assert abs(a - phase) < 1e-6, (G, x, 'merged phase')
    return rows, dg, stats

def quantikz(G, rows, dg, width):
    placed, nc = columns(dg, len(rows))
    cells = [[''] * nc for _ in rows]
    for c, g in placed:
        k = g[0]
        if k == 'ph': cells[g[2]][c] = f'\\gate{{{PH[g[1]]}}}'
        elif k in ('h', 'z'): cells[g[1]][c] = f'\\gate{{{k.upper()}}}'
        elif k == 'x': cells[g[1]][c] = '\\targ{}'
        elif k == 'cx': cells[g[1]][c] = f'\\ctrl{{{g[2] - g[1]}}}'; cells[g[2]][c] = '\\targ{}'
        elif k == 'cz':
            a, b = sorted(g[1:]); cells[a][c] = f'\\ctrl{{{b - a}}}'; cells[b][c] = '\\control{}'
    n = NIN[G]; w = W[G]; name = {'Q8': r'\mathbb{Q}_8', 'BT': r'\mathbb{BT}', 'BO': r'\mathbb{BO}'}[G]
    heads, short = [], []
    for r in rows:
        k, j = r[0], int(r[1:])
        lead = {('x', 1): f'\\lstick[{n}]{{${name}$}} ', ('p', 1): f'\\lstick[{w}]{{$\\theta$}} ',
                ('q', 1): f'\\lstick[{w}]{{$\\beta$}} '}.get((k, j), '')
        ket = f'$\\ket{{x_{j}}}$' if k == 'x' else f'$\\ket{{0}}_{{{k}_{j}}}$'
        heads.append(lead + f'\\midstick{{{ket}}}'); short.append(f'\\midstick{{${k}_{j}$}}')
    nblk = -(-nc // width); width = -(-nc // nblk); blocks = []
    for b in range(nblk):
        lo, hi = b * width, min(nc, (b + 1) * width)
        cs = [row[lo:hi] for row in cells]
        cs[0][0] += f'\\gategroup[{len(rows)},steps={hi - lo},style={{cgroup=cSquish}},background]{{}}'
        hd = heads if b == 0 else short
        body = ' \\\\\n'.join('  ' + h + ' & ' + ' & '.join(c) + ' & ' for h, c in zip(hd, cs))
        blocks.append('\\begin{quantikz}[classical gap=0.08cm,row sep={'+ROWSEP+',between origins},column sep=0.12cm]\n' + body + '\n\\end{quantikz}')
    return ('\\documentclass[border=2pt]{standalone}\n\\usepackage{latexsym,amsmath,amssymb,amsthm,lmodern}\n\\usepackage{tikz}\n'
            '\\usetikzlibrary{quantikz2}\n\\input{circuit_colors}\n% generated by truth_tables/final/polycheck/su2_color_zx_figs.py\n'
            '\\begin{document}\n\\begin{tabular}{@{}l@{}}\n' + ' \\\\[6pt]\n'.join(blocks) + '\n\\end{tabular}\n\\end{document}\n'), nc, nblk

for G in GROUPS:
    rows, dg, stats = build(G)
    src, nc, nb = quantikz(G, rows, dg, {'Q8': QWIDTH}.get(G, 48))
    open(os.path.join(OUT, f'{G}_squish_costed.tex'), 'w').write(src)
    print(G, 'rows', len(rows), 'columns', nc, 'blocks', nb, json.dumps(stats))
