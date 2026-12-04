"""quantikz drawing of one color block of the d=3,4 spinor diagonalization, generated from the same structure as
gen_spinor.py (Givens = Z-string . CX . CRy . CX . Z-string; lambda_3 factor = phase gates).
Usage: python3 fig_spinor.py N OUT.tex   (standalone; compile with pdflatex)"""
import sys
N, out = int(sys.argv[1]), sys.argv[2]
nw = 3*N + 1                                   # wires q(1,1) .. q(4,1): spinor modes of color 1 plus the colors in between
lab = [f'f_{{{k//N+1},{k%N+1}}}' for k in range(nw)]
cols = []                                       # each column: dict wire -> cell
def zstring(m, n):
    if n - m < 2: return
    c = {m: f'\\ctrl{{1}}', m+1: f'\\gate[{n-m-1}]{{Z^{{\\otimes {n-m-1}}}}}' if n-m-1 > 1 else '\\control{}'}
    if n-m-1 == 1: c[m] = '\\ctrl{1}'; c[m+1] = '\\control{}'
    cols.append(c)
def givens(lbl, m, n):
    zstring(m, n)
    cols.append({n: f'\\ctrl{{{m-n}}}', m: '\\targ{}'})
    cols.append({m: f'\\ctrl{{{n-m}}}', n: f'\\gate{{R_Y(-{lbl})}}'})
    cols.append({n: f'\\ctrl{{{m-n}}}', m: '\\targ{}'})
    zstring(m, n)
q = lambda a: (a-1)*N
givens('\\theta_1', q(1), q(2)); givens('\\theta_2', q(1), q(3)); givens('\\theta_3', q(1), q(2)); givens('\\theta_4', q(1), q(4))
cols.append({q(1): '\\gate{P(\\phi_7/2)}', q(2): '\\gate{P(-\\phi_7/2)}'})
givens('\\theta_5', q(1), q(3)); givens('\\theta_6', q(1), q(2))
rows = []
for w in range(nw):
    cells = [f'\\lstick{{${lab[w]}$}}']
    for c in cols: cells.append(c.get(w, ''))
    cells.append('')
    rows.append(' & '.join(cells))
body = ' \\\\\n'.join(rows)
open(out, 'w').write(r"""\documentclass[border=2pt]{standalone}
\usepackage{tikz}\usetikzlibrary{quantikz2}
\begin{document}
\begin{quantikz}[row sep={0.55cm,between origins}, column sep=0.18cm]
""" + body + r"""
\end{quantikz}
\end{document}
""")
