"""LaTeX appendix table of the register relabelings used by the optimized squish circuits (final/code_perms.json).
Codes are printed as decimal values of the register bits.
A group's circuit uses the w low-order qubits of each register (w = width of run_local/pla/<table>.pla outputs).
Usage (from truth_tables): python3 final/relabel_table.py PAPER_DRAFT_DIR > PAPER_DRAFT_DIR/appendix_relabel.tex
"""
import json, re, sys, os
D = sys.argv[1]; P = json.load(open('final/code_perms.json'))
CH = ['D27', 'D54', 'S108', 'S216', 'S648']
NAME = {'Q8': r'$\mathbb{Q}_8$', 'BT': r'$\mathbb{BT}$', 'BO': r'$\mathbb{BO}$', 'D27': r'$\Delta(27)$', 'D54': r'$\Delta(54)$',
        'S108': r'$\Sigma(36\times3)$', 'S216': r'$\Sigma(72\times3)$', 'S648': r'$\Sigma(216\times3)$'}
REG = {'t1': r'$\theta_1$', 't2': r'$\theta_2$', 't3': r'$\theta_3$', 'p2': r'$\phi_2$', 'p4': r'$\phi_4$', 'p5': r'$\phi_5$',
       'th': r'$p$', 'be': r'$q$', 'eig': 'eig.'}
rows = []
for k, v in P.items():
    G, a = k.split('-')[0], k.split('-')[1]
    ch = sorted((o, n) for o, n in v['perm'].items() if o != n)
    if not ch: continue
    ent = [rf'${int(o, 2)}\to{int(n, 2)}$' for o, n in sorted(ch, key=lambda t: int(t[0], 2))]
    rows.append((CH.index(G) if G in CH else -1, G, a, ent))
rows.sort(key=lambda r: (r[0], r[1], list(REG).index(r[2])))
print(r"""\begin{table}
\caption{Register relabelings used by the optimized squish circuits of Tabs.~\ref{tab:su2squishcosts}, \ref{tab:su3squishcosts}, \ref{tab:su2hopsquishcosts}, and \ref{tab:su3hopsquishcosts}. Each entry $c\to c'$ gives a code $c$ of Tabs.~\ref{tab:pregister_su2}, \ref{tab:qregister_su2}, and \ref{tab:theta_mappings} (or of the eigenvalue tables in Sec.~\ref{sec:hopping}) and the code $c'$ used by the circuit for the same value, both as the decimal value of the register bits. Only the codes that change are listed, and every register not listed uses the codes of those tables. The relabeling is one-to-one on the codes the circuit must produce. A code that occurs only on elements whose diagonalization does not depend on that angle (such as the diagonal elements) is left free, so a new code $c'$ may coincide with such a free code.}
\label{tab:relabel}
\centering
\footnotesize
\begin{tabular}{llp{0.62\columnwidth}}
\hline\hline
Group & Reg. & Relabeling \\\hline""")
for _, G, a, ent in rows:
    print(f"{NAME[G]} & {REG[a]} & {', '.join(ent)}\\\\")
print(r"""\hline\hline
\end{tabular}
\end{table}""")
