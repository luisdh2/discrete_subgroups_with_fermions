"""Compact appendix table of the SU(3) angle-register codes (tab:theta_mappings + tab:phi_all merged into tab:su3codes)
from final/su3_codes.json (code, label, k36 = phi/(pi/36), minimal group).
Usage (from truth_tables): python3 final/su3_codes_table.py > ../paper/publication_draft/table_su3codes.tex
"""
import json
C = json.load(open('final/su3_codes.json'))
CH = ['D27', 'D54', 'S108', 'S216', 'S648']
NAME = {'D27': r'$\Delta(27)$', 'D54': r'$\Delta(54)$', 'S108': r'$\Sigma(36\times3)$', 'S216': r'$\Sigma(72\times3)$',
        'S648': r'$\Sigma(216\times3)$'}
import re
def mlab(l):
    """Angle label as one math expression: arcsec($x$) -> \\mathrm{arcsec}(x), \\frac{a\\pi}{b} -> a\\pi/b."""
    l = l.replace('$', '')
    l = re.sub(r'\\frac\{(\d*)\\pi\}\{(\d+)\}', r'\1\\pi/\2', l)
    l = re.sub(r'arc(sec|tan|cot)', r'\\mathrm{arc\1}', l)
    l = l.replace(' ', '')
    return SAME.get(l, l)
# write each angle once: a^\pm of Eq. (eq:apm), arctan/arccot forms shared by theta_1 and theta_2
SAME = {r'\mathrm{arcsec}(\sqrt{3})': r'\mathrm{arctan}(\sqrt{2})',
        r'\mathrm{arcsec}(\sqrt{3/2})': r'\mathrm{arccot}(\sqrt{2})',
        r'\mathrm{arcsec}(\alpha_1)': r'{a^+}', r'\mathrm{arcsec}(\alpha_2)': r'{a^-}',
        r'\mathrm{arctan}(\sqrt{2+\sqrt{3}})': r'{a^+}', r'\mathrm{arctan}(\sqrt{2-\sqrt{3}})': r'{a^-}',
        r'\mathrm{arctan}(\sqrt{3+\sqrt{3}})': r'\mathrm{arctan}(\alpha_1)',
        r'\mathrm{arctan}(\sqrt{3-\sqrt{3}})': r'\mathrm{arctan}(\alpha_2)'}
REG = {'t1': r'$\theta_1$', 't2': r'$\theta_2$', 't3': r'$\theta_3$', 'p2': r'$\phi_2$', 'p4': r'$\phi_4$', 'p5': r'$\phi_5$'}
print(r"""\begin{table*}
\caption{Codes of the SU(3) angle registers. Each entry $c\mapsto v$ gives the code $c$, written as the decimal value of the register bits, and the angle it stores. The $\phi$ angles are given as the integer $k$ in $\phi=k\pi/36$. Each group uses the entries of its row and of the rows above it for the same angle, and the low-order qubits of each register that these codes need. Here $a^\pm$ is defined in Eq.~\eqref{eq:apm}, $\alpha_{1,2} = \sqrt{3\pm\sqrt{3}}$, $\alpha_{3,4} = \sqrt{6\pm2\sqrt{3}}$, and $\eta_i,\tau_i,\kappa_i$ are defined in Eq.~\eqref{eq:angle_defs}.}
\label{tab:theta_mappings}\label{tab:phi_all}
\centering
\footnotesize
\renewcommand{\arraystretch}{1.15}
\begin{tabular}{clp{0.76\textwidth}}
\hline\hline
Angle & Group & Codes $c\mapsto v$ \\\hline""")
for i, a in enumerate(REG):
    rows = [(G, [x for x in C[a] if x['group'] == G]) for G in CH]
    rows = [(G, xs) for G, xs in rows if xs]
    for j, (G, xs) in enumerate(rows):
        ent = ', '.join(f'${int(x["code"], 2)}\\mapsto{mlab(x["label"])}$' if a[0] == 't' else f'${int(x["code"], 2)}\\mapsto{x["k36"]}$' for x in xs)
        print(f"{REG[a] if j == 0 else ''} & {NAME[G]} & {ent}\\\\" + (r'\hline' if j == len(rows) - 1 and i < len(REG) - 1 else ''))
print(r"""\hline\hline
\end{tabular}
\end{table*}""")
