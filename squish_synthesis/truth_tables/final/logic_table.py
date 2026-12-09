"""T-count table for the logic-simplification section: reference workflow (ESOP + caterpillar + PyZX, circuits of the paper's
.pla files, scored with the same quizx/pyzx minimum) vs this work (select tables, same semantics, and full tables used in the costs).
Usage (from truth_tables): python3 final/logic_table.py > ../paper/publication_draft/table_logic_tcounts.tex
"""
import json
E = json.load(open('final/edison_scores.json')); B = {k: v['T'] for k, v in json.load(open('final/best_all.json')).items()}
NAME = {'D27': r'$\Delta(27)$', 'D54': r'$\Delta(54)$', 'S108': r'$\Sigma(36\times3)$', 'S216': r'$\Sigma(72\times3)$',
        'S648': r'$\Sigma(216\times3)$'}
REG = ['t1', 't2', 't3', 'p2', 'p4', 'p5', 'eig']
HDR = [r'$\theta_1$', r'$\theta_2$', r'$\theta_3$', r'$\phi_2$', r'$\phi_4$', r'$\phi_5$', 'eig.']
print(r"""\begin{table}
\caption{T counts of the SU(3) squish circuits. R: workflow of Fig.~\ref{fig:squish-workflow} on the original ``select'' truth tables, which map the elements of the next smaller group to $\ket{0}$. S, F: extended workflow on the select tables and on full tables, in which every element carries its code. Only F circuits stand alone; the resource estimates use F for eig.\ and the base-angle codes of Tab.~\ref{tab:basiscosts} for the angles. $^\dagger$Different input encoding from ours, so not directly comparable.}
\label{tab:logic_tcounts}
\centering
\footnotesize
\setlength{\tabcolsep}{2.5pt}
\begin{tabular}{ll""" + 'c' * len(REG) + r"""|c}
\hline\hline
Group & & """ + ' & '.join(HDR) + r""" & Total\\\hline""")
for G in NAME:
    rows = [('R' + ('$^\\dagger$' if G.startswith('S') else ''), [E.get(f'{G}-{a}') for a in REG])]
    if G != 'D27': rows.append(('S', [B.get(f'{G}-{a}-select') for a in REG]))
    rows.append(('F', [B.get(f'{G}-{a}-full') for a in REG]))
    for i, (w, v) in enumerate(rows):
        tot = sum(v) if None not in v else '--'
        print(f"{NAME[G] if i == 0 else ''} & {w} & " + ' & '.join('--' if x is None else str(x) for x in v) + f" & {tot}\\\\" + (r'\hline' if i == len(rows) - 1 and G != 'S648' else ''))
print(r"""\hline\hline
\end{tabular}
\end{table}""")
