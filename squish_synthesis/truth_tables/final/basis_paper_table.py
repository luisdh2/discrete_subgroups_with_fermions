"""Table of the base-angle rotation codes (tab:basiscosts) from final/basis_table.json, paper_numbers.json (per value)
and paper_numbers_C.json (base angles where cheaper).
Usage (from truth_tables): python3 final/paper_inputs_C.py && python3 final/patch_paper.py ../paper/publication_draft \
                           && python3 final/basis_paper_table.py > ../paper/publication_draft/table_basis.tex"""
import json
T = json.load(open('final/basis_table.json')); PB = json.load(open('final/paper_numbers.json'))
PC = json.load(open('final/paper_numbers_C.json')); ANC = json.load(open('final/paper_ancillas_C.json'))
NAME = {'Q8': r'$\mathbb{Q}_8$', 'BT': r'$\mathbb{BT}$', 'BO': r'$\mathbb{BO}$', 'D27': r'$\Delta(27)$', 'D54': r'$\Delta(54)$',
        'S108': r'$\Sigma(36\times3)$', 'S216': r'$\Sigma(72\times3)$', 'S648': r'$\Sigma(216\times3)$'}
g = lambda x: f'{round(x, 2):g}'
lin = lambda c: f'${g(c[0])}+{g(c[1])}L$'
print(r"""\begin{table}
\caption{Color diagonalization with base-angle codes. $N_{\neq0}$ is the number of controlled rotations with one flag per nonzero angle value, and $N_B$ the number with base-angle codes, summed over the angles of the group. ``Squish'' is the total T count of the squish circuits and ``Toffoli'' the number of Toffolis for the flags, per value / with base angles. The resulting $\mathfrak{C}_{\mathcal{G}}(\mathbb{G})$ are listed in Tab.~\ref{tab:fermion_costs}. Ancilla is the largest number of clean ancillas of any one squish circuit.}
\label{tab:basiscosts}
\centering
\setlength{\tabcolsep}{2.0pt}
\begin{tabular}{c|ccc|c}
\hline\hline
Group & $N_{\neq0}\to N_B$ & Squish & Toffoli & Ancilla\\\hline""")
for G, d in T.items():
    nz = sum(x['nz'] for x in d.values()); nb = sum(x['nrot'] for x in d.values())
    sqv = sum(x['value_sq'] for x in d.values()); sqb = sum(x['sq'] for x in d.values())
    tv = sum(x['value_tof'] for x in d.values()); tb = sum(x['tof'] for x in d.values())
    print(f"{NAME[G]} & ${nz}\\to{nb}$ & ${sqv}\\to{sqb}$ & ${round(tv)}\\to{round(tb)}$ & {ANC[G]}\\\\" + (r'\hline' if G == 'BO' else ''))
print(r"""\hline\hline
\end{tabular}
\end{table}""")
