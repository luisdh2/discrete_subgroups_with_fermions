"""quantikz drawing of one color block of the d=3,4 spinor diagonalization, generated from the same structure as
gen_spinor.py (Givens = Z-string . CX . CRy . CX . Z-string; lambda_3 factor = phase gates).
Usage: python3 fig_spinor.py N OUT.tex [LABEL]   (LABEL: one shaded box with that label; standalone; compile with pdflatex from this directory: it \\inputs
../paper/mapping_circuits/circuit_colors.tex; each Givens block is shaded cSpinDiag)"""
import sys, os
N, out = int(sys.argv[1]), sys.argv[2]
COLORS = os.environ.get('COLORS', 'circuit_colors')   # path of circuit_colors.tex (no .tex)
nw = 3*N + 1                                   # wires q(1,1) .. q(4,1): spinor modes of color 1 plus the colors in between
lab = [f'f_{{{k//N+1},{k%N+1}}}' for k in range(nw)]
cols = []                                       # each column: dict wire -> cell
groups = []                                     # (first column index, wire m, wire n, ncols): one shaded Givens block each
def zstring(m, n):
    if n - m < 2: return
    c = {m: f'\\ctrl{{1}}', m+1: f'\\gate[{n-m-1}]{{Z^{{\\otimes {n-m-1}}}}}' if n-m-1 > 1 else '\\control{}'}
    if n-m-1 == 1: c[m] = '\\ctrl{1}'; c[m+1] = '\\control{}'
    cols.append(c)
def givens(lbl, m, n):
    if cols: cols.append({})                     # empty spacer column so neighbouring shaded blocks do not touch
    c0 = len(cols)
    zstring(m, n)
    cols.append({n: f'\\ctrl{{{m-n}}}', m: '\\targ{}'})
    cols.append({m: f'\\ctrl{{{n-m}}}', n: f'\\gate{{R^y(-{lbl})}}'})
    cols.append({n: f'\\ctrl{{{m-n}}}', m: '\\targ{}'})
    zstring(m, n)
    groups.append((c0, m, n, len(cols) - c0))
q = lambda a: (a-1)*N
givens('\\theta_1', q(1), q(2)); givens('\\theta_2', q(1), q(3)); givens('\\theta_3', q(1), q(2)); givens('\\theta_4', q(1), q(4))
cols.append({}); cols.append({q(1): '\\gate{P(\\phi_7/2)}', q(2): '\\gate{P(-\\phi_7/2)}'})
givens('\\theta_5', q(1), q(3)); givens('\\theta_6', q(1), q(2))
GRP = '\\gategroup[{},steps={},style={{cgroup=cWblock,inner xsep=-1pt}},background]{{}}'
ONEBOX = sys.argv[3] if len(sys.argv) > 3 else None   # optional label: one shaded box over the whole circuit (as the W boxes of Figs. 14/16)
if ONEBOX:
    G1 = '\\gategroup[{},steps={},style={{cgroup=cWblock,inner ysep=0pt}},background,label style=cglabel]{{{{${}$}}}}'
    cols[0][0] = cols[0].get(0, '') + G1.format(nw, len(cols), ONEBOX)
else:
  for c0, m, n, k in groups:                      # background shading only: gate content unchanged
    cols[c0][m] = cols[c0].get(m, '') + GRP.format(n - m + 1, k)
rows = []
for w in range(nw):
    cells = [f'\\lstick{{$\\ket{{}}_{{{lab[w]}}}$}}']
    for c in cols: cells.append(c.get(w, ''))
    cells.append('')
    rows.append(cells[0] + ' &[0.2cm] ' + ' & '.join(cells[1:-1]) + ' &[0.2cm] ')   # short wire stubs outside the shaded group
body = ' \\\\\n'.join(rows)
open(out, 'w').write(r"""\documentclass[border=2pt]{standalone}
\usepackage{latexsym,amsmath,amssymb,lmodern}
\usepackage{tikz}\usetikzlibrary{quantikz2}
\input{""" + COLORS + r"""}
\begin{document}
\begin{quantikz}[row sep={0.55cm,between origins}, column sep=0.18cm]
""" + body + r"""
\end{quantikz}
\end{document}
""")
