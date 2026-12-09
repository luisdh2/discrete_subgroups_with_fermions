"""Per-group verification table (tab:verification) from final/verify/summary.json (built from lenore's zx_equiv.jsonl and
the row-check logs).  Usage (from truth_tables): python3 final/verify_table.py > ../paper/publication_draft/table_verification.tex"""
import json, collections
st = json.load(open('final/verify/summary.json'))['status']
grp = lambda k: (k.split(':')[1] if k.startswith('basis:') else k).replace('dc-', '').split('-')[0]
T = collections.defaultdict(collections.Counter)
for k, s in st.items(): T[grp(k)][s] += 1
NAME = dict(Q8=r'$\mathbb{Q}_8$', BT=r'$\mathbb{BT}$', BO=r'$\mathbb{BO}$', D27=r'$\Delta(27)$', D54=r'$\Delta(54)$',
            S108=r'$\Sigma(36\times3)$', S216=r'$\Sigma(72\times3)$', S648=r'$\Sigma(216\times3)$')
cols = ('zx-identity', 'rows-statevector', 'rows-zx-scalar')
print(r'\begin{table}')
print(r'\caption{Optimized squish circuits verified against their Toffoli-level circuits, by method: ZX reduction to the identity, state-vector simulation of every input row, or ZX reduction of every amplitude $\langle y|C|x,0\rangle$. All circuits pass.}')
print(r'\label{tab:verification}')
print(r'\begin{tabular}{c|c|ccc}', r'\hline\hline', r'$\mathbb{G}$ & Circuits & Identity & State vector & Amplitude\\\hline', sep='\n')
for g in NAME:
    c = T[g]; print(f"{NAME[g]} & {sum(c.values())} & " + ' & '.join(str(c[x]) for x in cols) + r'\\' + (r'\hline' if g == 'BO' else ''))
tot = collections.Counter(st.values())
print(r'\hline', f"Total & {len(st)} & " + ' & '.join(str(tot[x]) for x in cols) + r'\\', r'\hline\hline', r'\end{tabular}', r'\end{table}', sep='\n')
