"""Write the step-1 numbers (paper_inputs_B.json -> paper_numbers.py) into the paper .tex files.  Exact-string edits, each asserted.
Usage (from truth_tables): python3 final/patch_paper_B.py PAPER_DRAFT_DIR
"""
import json, sys, subprocess, re, os
D = sys.argv[1]
subprocess.run([sys.executable, 'final/paper_numbers.py', 'final/paper_inputs_B.json'], check=True, capture_output=True)
PN = json.load(open('final/paper_numbers.json')); INP = json.load(open('final/paper_inputs_B.json')); TAB = json.load(open('final/paper_squish_table.json'))
OLD = {}; exec(open('final/paper_numbers.py').read().split('inp = json.load')[0], OLD); OLDIN = OLD['INPUTS']
ANC = json.load(open('final/paper_ancillas.json'))
def g(x): return f'{round(x, 2):g}'
def lin(c, sep=' + '): return f'{g(c[0])}{sep}{g(c[1])}'
NAME = {'Q8': r'\mathbb{Q}_8', 'BT': r'\mathbb{BT}', 'BO': r'\mathbb{BO}', 'D27': r'\Delta(27)', 'D54': r'\Delta(54)',
        'S108': r'\Sigma(36\times3)', 'S216': r'\Sigma(72\times3)', 'S648': r'\Sigma(216\times3)'}
SU2 = ['Q8', 'BT', 'BO']; SU3 = ['D27', 'D54', 'S108', 'S216', 'S648']
RATE = {'D27': [4, 4, 4, 8, 6, 8], 'D54': [4, 4, 4, 10, 10, 10], 'S108': [6, 6, 6, 10, 12, 10], 'S216': [6, 6, 6, 10, 12, 10],
        'S648': [8, 10, 8, 10, 12, 10]}
A3 = ['t1', 't2', 't3', 'p2', 'p4', 'p5']
files = {}
def rep(f, old, new, count=1):
    if f not in files: files[f] = open(os.path.join(D, f)).read()
    n = files[f].count(old)
    assert n == count, (f, old[:80], n)
    files[f] = files[f].replace(old, new)
def oldlin(c): return c

# ---------- SU(2) color ----------
f = 'section_su2_diag.tex'
rep(f, r"The total number of CNOTs and multicontrolled CNOTs for each of the compression circuits is provided in Tab. \ref{tab:su2squishcosts}. These circuit representations are written primarily for clarity rather than optimality of circuit depth or qubit count. As such, any resource estimates should be taken as a soft upper bound on the number of qubits and non-Clifford operations to implement these processes.",
    r"These circuits are written for clarity. The circuits we cost are the optimized versions of Sec.~\ref{sec:logic-simplification}, which may permute the codes of each register; the T counts and ancilla counts are given in Tab.~\ref{tab:su2squishcosts}. Each optimized circuit was checked against its truth table on every input.")
rows = '\n'.join(f"${NAME[G]}$ & {TAB[G]['th']} & {TAB[G]['be']} & {INP[G]['sq']} & {ANC[G]['color']}\\\\" for G in SU2)
rep(f, r"""\begin{tabular}{cccccccc}
\hline\hline 
Group & CX & C$^2$X & C$^3$X & C$^4$X & C$^5$X & C$^6$X & Ancilla\\\hline
$\mathbb{Q}_8$ & 1 & 2 & 1 & 0 & 0 & 0 & 4\\
$\mathbb{BT}$ & 11 & 11 & 1 & 2 & 1 & 0 & 6\\
$\mathbb{BO}$ & 10 & 15 & 14 & 11 & 6 & 1& 6\\\hline\hline 
\end{tabular}""", "\\begin{tabular}{ccc|cc}\n\\hline\\hline \nGroup & $U_{p,\\rm{squish}}$ & $U_{q,\\rm{squish}}$ & Total T & Ancilla\\\\\\hline\n" + rows[:-2] + "\\\\\\hline\\hline \n\\end{tabular}")
rep(f, r"\caption{Gate costs for the $U_{p,\rm{squish}}$ and $U_{q,\rm{squish}}$ operations for the SU(2) finite groups $\mathbb{Q}_8$, $\mathbb{BT}$, and $\mathbb{BO}$.}",
    r"\caption{T counts of the optimized $U_{p,\rm{squish}}$ and $U_{q,\rm{squish}}$ circuits for the SU(2) finite groups $\mathbb{Q}_8$, $\mathbb{BT}$, and $\mathbb{BO}$. Ancilla is the largest number of clean ancillas used by either circuit.}")
rep(f, r"""    \mathcal{C}_T(\rm{Squish}; \mathbb{Q}_8) =& {28}\notag\\
    \mathcal{C}_T(\rm{Squish}; \mathbb{BT}) =& {189}\notag\\
    \mathcal{C}_T(\rm{Squish}; \mathbb{BO}) =& {917}.""",
    f"""    \\mathcal{{C}}_T(\\rm{{Squish}}; \\mathbb{{Q}}_8) =& {{{INP['Q8']['sq']}}}\\notag\\\\
    \\mathcal{{C}}_T(\\rm{{Squish}}; \\mathbb{{BT}}) =& {{{INP['BT']['sq']}}}\\notag\\\\
    \\mathcal{{C}}_T(\\rm{{Squish}}; \\mathbb{{BO}}) =& {{{INP['BO']['sq']}}}.""")
nrot = {G: INP[G]['rz'] // 4 for G in SU2}
rep(f, r"Each of the controlled rotations (on one ancilla) requires 4 $R^z$ rotations to implement. This means that",
    f"Each of the controlled rotations (on one ancilla) requires 4 $R^z$ rotations to implement. The null angle $\\theta_g=\\beta_g=0$ needs no rotation, so $\\mathbb{{Q}}_8$, $\\mathbb{{BT}}$, and $\\mathbb{{BO}}$ need {nrot['Q8']}, {nrot['BT']}, and {nrot['BO']} controlled rotations. In addition,")
rot2 = {G: (INP[G]['rz'] * 9.2 + 7 * INP[G]['tof'], INP[G]['rz'] * 1.15) for G in SU2}
rep(f, r"""    \mathcal{C}_T(Rot.; \mathbb{Q}_8) = & 327.6 + {32.2} \log_2(1/\varepsilon) \notag\\
    \mathcal{C}_T(Rot.; \mathbb{BT}) = & 786.4 + {59.8} \log_2(1/\varepsilon) \notag\\
    \mathcal{C}_T(Rot.; \mathbb{BO}) = & 944 + {69} \log_2(1/\varepsilon).""",
    '\n'.join(f"    \\mathcal{{C}}_T(Rot.; {NAME[G]}) = & {g(rot2[G][0])} + {{{g(rot2[G][1])}}} \\log_2(1/\\varepsilon)" + (" \\notag\\\\" if G != 'BO' else ".") for G in SU2))
rep(f, r"""    \mathcal{C}_T(C_V; \mathbb{Q}_8) = & 355.6 + 32.2 \log_2(1/\varepsilon)\notag\\
    \mathcal{C}_T(C_V; \mathbb{BT}) = & 975.4 + 59.8 \log_2(1/\varepsilon)\notag\\
    \mathcal{C}_T(C_V; \mathbb{BO}) = & 1861 + 69 \log_2(1/\varepsilon)""",
    '\n'.join(f"    \\mathcal{{C}}_T(C_V; {NAME[G]}) = & {g(PN[G]['CG'][0])} + {g(PN[G]['CG'][1])} \\log_2(1/\\varepsilon)" + ("\\notag\\\\" if G != 'BO' else "") for G in SU2))

# ---------- SU(3) color ----------
f = 'section_su3_diag.tex'
rep(f, r"However, we provide a high level summary of the resource requirements in terms of C$^n$X in Tab. \ref{tab:su3squishcosts}.",
    r"The T counts of the optimized circuits (Sec.~\ref{sec:logic-simplification}; codes may be permuted per register, and each circuit was checked against its truth table on every input) are given in Tab.~\ref{tab:su3squishcosts}.")
rep(f, r"""    \mathcal{C}_T(\rm{Squish}; \Delta(27)) = &{427}\notag\\
    \mathcal{C}_T(\rm{Squish}; \Delta(54)) = &{2023}\notag\\
    \mathcal{C}_T(\rm{Squish}; \Sigma(36\times3)) =& {7854}  \notag\\
    \mathcal{C}_T(\rm{Squish}; \Sigma(72\times 3)) = &{12789}\notag\\
    \mathcal{C}_T(\rm{Squish}; \Sigma(216\times3)) = & {89194}.""",
    '\n'.join(f"    \\mathcal{{C}}_T(\\rm{{Squish}}; {NAME[G]}) = &{{{INP[G]['sq']}}}" + ("\\notag\\\\" if G != 'S648' else ".") for G in SU3))
rep(f, r"\caption{Gate costs for the $U_{p,\rm{squish}}$ and $U_{q,\rm{squish}}$ operations for the SU(3) finite groups.}",
    r"\caption{T counts of the optimized squish circuits for each SU(3) angle register. Ancilla is the largest number of clean ancillas used by any one circuit.}")
rows = '\n'.join(f"${NAME[G]}$ & " + ' & '.join(str(TAB[G][a]) for a in A3) + f" & {INP[G]['sq']} & {ANC[G]['color']}\\\\" for G in SU3)
rep(f, r"""\begin{tabular}{cccccccccc}
\hline\hline 
Group & CX & C$^2$X & C$^3$X & C$^4$X & C$^5$X & C$^6$X & C$^7$X & C$^8$X & Ancilla\\\hline
$\Delta(27)$ & 47 & 15 & 23 & 0 & 0 & 0 & 0 & 0 & 16\\
$\Delta(54)$ & 57 & 1 & 15 & 58 & 3 & 1 & 0 & 0 & 20\\
$\Sigma(3 \times 36)$ & 38 & 0 & 10 & 60 & 90 & 29 & 9 & 0 & 24\\
$\Sigma(3 \times 72)$ & 360 & 3 & 12 & 73 & 123 & 95 & 1 & 0 & 24\\
$\Sigma(3 \times 216)$ & 1060 & 0 & 0 & 44 & 196 & 656 & 613 & 1 & 29\\\hline\hline 
\end{tabular}""", "\\begin{tabular}{ccccccc|cc}\n\\hline\\hline \nGroup & $\\theta_1$ & $\\theta_2$ & $\\theta_3$ & $\\phi_2$ & $\\phi_4$ & $\\phi_5$ & Total T & Ancilla\\\\\\hline\n" + rows[:-2] + "\\\\\\hline\\hline \n\\end{tabular}")
nz3 = {G: INP[G]['rz'] // 2 for G in SU3}
rep(f, r"The increase in the number of rotations, $6 N_{\rm{angles}}$, is not too problematic",
    r"Each nonzero angle value needs two $R^z$ rotations; the zero angle needs none, so the number of rotations is $2N_{\neq0}$ with $N_{\neq0}$ the number of nonzero values (last column of Tab.~\ref{tab:su3gaugerots}). This is not too problematic")
rep(f, r"""    \mathfrak{C}_T(\rm{rot.}; \Delta(27)) =& 644 + 80.5\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{rot.}; \Delta(54)) =& 1196 + 149.5\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{rot.}; \Sigma(36\times3)) =& 1508.8 + 188.6\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{rot.}; \Sigma(72\times3)) =& 1692.8 + 211.6\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{rot.}; \Sigma(216\times3)) =& 2557.6 + 319.7\log_2(1/\varepsilon).""",
    '\n'.join(f"    \\mathfrak{{C}}_T(\\rm{{rot.}}; {NAME[G]}) =& {g(INP[G]['rz'] * 9.2)} + {g(INP[G]['rz'] * 1.15)}\\log_2(1/\\varepsilon)" + ("\\notag\\\\" if G != 'S648' else ".") for G in SU3))
rep(f, r"""    \mathfrak{C}_T(\rm{\mathcal{G}}; \Delta(27)) =& 2667 + 80.5\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{\mathcal{G}}; \Delta(54)) =& 7349 + 149.5\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{\mathcal{G}}; \Sigma(36\times3)) =& 14808.8 + 188.6\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{\mathcal{G}}; \Sigma(72\times3)) =& 20725.8 + 211.6\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{\mathcal{G}}; \Sigma(216\times3)) =& 101565.6 + 319.7\log_2(1/\varepsilon).""",
    '\n'.join(f"    \\mathfrak{{C}}_T(\\rm{{\\mathcal{{G}}}}; {NAME[G]}) =& {lin(PN[G]['CG'], ' + ')}\\log_2(1/\\varepsilon)" + ("\\notag\\\\" if G != 'S648' else ".") for G in SU3))
# gaugerots: add N_{\neq 0} column
rep(f, r"\begin{tabular}{cccccccc}" + "\n" + r"\hline\hline Group & $N_{\theta_1}$ & $N_{\theta_2}$ & $N_{\theta_3}$ & $N_{\phi_2}$ & $N_{\phi_4}$ & $N_{\phi_5}$ & $N_{\rm{angles}}$ \\\hline",
    r"\begin{tabular}{ccccccccc}" + "\n" + r"\hline\hline Group & $N_{\theta_1}$ & $N_{\theta_2}$ & $N_{\theta_3}$ & $N_{\phi_2}$ & $N_{\phi_4}$ & $N_{\phi_5}$ & $N_{\rm{angles}}$ & $N_{\neq0}$ \\\hline")
for G, old in [('D27', r"$\Delta(27)$ & 3 & 3 & 3&10&8&8&35\\"), ('D54', r"$\Delta(54)$ & 4 & 3& 3&22&18&15&65\\"),
               ('S108', r"$\Sigma(36 \times3)$ & 8& 7&7&22&23&15&82\\"), ('S216', r"$\Sigma(72\times 3)$ & 8& 7&7&25&30&15&92\\"),
               ('S648', r"$\Sigma(216\times 3)$ & 13&19&15&30&34&28&139\\")]:
    rep(f, old, old[:-2] + f"&{nz3[G]}\\\\")
# flag table: nonzero values only
for G, old in [('D27', "$\\Delta(27)$ & 12 & 12&12&80&48&64&228 \\\\"), ('D54', "$\\Delta(54)$ & 16 & 12&12&220&180&150&590 \\\\"),
               ('S108', "$\\Sigma(36\\times3)$ & 48&42&42&220&276&150&778 \\\\"), ('S216', "$\\Sigma(72\\times3)$ & 48&42&42&250&360&150&892 \\\\"),
               ('S648', "$\\Sigma(216\\times3)$& 104&190&120&300&408&280&1402 \\\\")]:
    v = [TAB[G]['nz'][a] * RATE[G][i] for i, a in enumerate(A3)]
    assert sum(v) == INP[G]['tof'], (G, v, INP[G]['tof'])
    rep(f, old, f"${NAME[G]}$ & " + ' & '.join(map(str, v)) + f" & {sum(v)} \\\\")
rep(f, r"\caption{Toffoli costs for computing the flag checks for the rotations that comprise the SU(3) diagonalizing rotations.}",
    r"\caption{Toffoli costs for computing the flag checks for the rotations that comprise the SU(3) diagonalizing rotations.}")

# ---------- hopping ----------
f = 'section_hopping.tex'
rep(f, r"Each of the squish circuits can be represented exactly using a finite number of T gates. The total number of multicontrolled CNOTs for each circuit is provided in Tab. \ref{tab:su2hopsquishcosts}. ",
    r"Each of the squish circuits can be represented exactly using a finite number of T gates. The T counts of the optimized circuits (Sec.~\ref{sec:logic-simplification}) are given in Tab.~\ref{tab:su2hopsquishcosts}. ")
rep(f, r"""    \begin{tabular}{ccccccc|c}
    \hline\hline 
    Group & CX & CCX & C$^3$X & C$^4$X & C$^5$X&C$^6$X&T gates\\
    \hline
    $\mathbb{Q}_8$ & 1 & 2 & 3 & 0 & 0&0& 77\\
    $\mathbb{BT}$ & 3 & 2 & 1 & 0 & 1& 0&84\\
    $\mathbb{BO}$ & 2 & 1 & 9 & 5 & 0 & 1 & 434\\\hline\hline 
    \end{tabular}""", "    \\begin{tabular}{ccc}\n    \\hline\\hline \n    Group & T gates & Ancilla\\\\\n    \\hline\n" +
    '\n'.join(f"    ${NAME[G]}$ & {INP[G]['hsq']} & {ANC[G]['eig']}\\\\" + ("\\hline\\hline " if G == 'BO' else '') for G in SU2) + "\n    \\end{tabular}")
rep(f, r"Additionally, we can identify the resource costs in terms of the number of C$^n$X gates necessary to compute this squish operation. A summary is provided in Tab. \ref{tab:su3hopsquishcosts}.",
    r"The T counts of the optimized circuits (Sec.~\ref{sec:logic-simplification}) are given in Tab.~\ref{tab:su3hopsquishcosts}.")
rep(f, r"""\begin{tabular}{cccccccc|c}
\hline\hline 
Group & CX & CCX & C$^3$X & C$^4$X & C$^5$X & C$^6$X & C$^7$X & T gates\\\hline
$\Delta(27)$ & 4 & 0 & 2 & 0 & 0 & 0 & 0 & 28\\
$\Delta(54)$ & 5 & 0 & 0 & 14 & 0 & 0 & 0 & 198\\%392\\
$\Sigma(3 \times 36)$ & 8 & 1 & 1 & 1 & 10 & 0 & 0 & 136\\%469\\
$\Sigma(3 \times 72)$ & 10 & 0 & 2 & 9 & 8 & 0 & 0 & 372\\%616\\
$\Sigma(3 \times 216)$ & 132 & 1 & 2 & 14 & 63 & 107 & 65 & 13615\\\hline\hline 
\end{tabular}""", "\\begin{tabular}{ccc}\n\\hline\\hline \nGroup & T gates & Ancilla\\\\\\hline\n" +
    '\n'.join(f"${NAME[G]}$ & {INP[G]['hsq']} & {ANC[G]['eig']}\\\\" + ("\\hline\\hline " if G == 'S648' else '') for G in SU3) + "\n\\end{tabular}")
rep(f, r"""    \mathfrak{C}_T(\rm{Hop.}; \mathbb{Q}_8) &=386.8+26.7\log_2(1/\varepsilon) \notag\\
    \mathfrak{C}_T(\rm{Hop.}; \mathbb{BT}) &=556+44.5\log_2(1/\varepsilon) \notag\\
    \mathfrak{C}_T(\rm{Hop.}; \mathbb{BO}) &=1954.4+124.6\log_2(1/\varepsilon)""",
    '\n'.join(f"    \\mathfrak{{C}}_T(\\rm{{Hop.}}; {NAME[G]}) &={lin(PN[G]['hop'], '+')}\\log_2(1/\\varepsilon)" + (" \\notag\\\\" if G != 'BO' else "") for G in SU2))
rep(f, r"""    \mathfrak{C}_T(\rm{hop.}; \Delta(27)) &= 1099.2 + 106.8\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{hop.}; \Delta(54)) &= 2417.6+186.9\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{hop.}; \Sigma(36\times3)) &=4000 + 267\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{hop.}; \Sigma(72\times3)) &= 4472+267\log_2(1/\varepsilon)\notag\\
    \mathfrak{C}_T(\rm{hop.}; \Sigma(216\times3)) &= 35431.6+ 587.4\log_2(1/\varepsilon)""",
    '\n'.join(f"    \\mathfrak{{C}}_T(\\rm{{hop.}}; {NAME[G]}) &= {lin(PN[G]['hop'], ' + ')}\\log_2(1/\\varepsilon)" + ("\\notag\\\\" if G != 'S648' else "") for G in SU3))

# ---------- resources ----------
f = 'section_resources.tex'
OLDPN = {}
for G in SU2 + SU3:
    p = OLDIN[G]; rot = (p['rz'] * 9.2 + 7 * p['tof'], p['rz'] * 1.15); cg = (rot[0] + p['sq'], rot[1])
    hop = (p['k'] * 38.8 + 2 * (p['hsq'] + p['hflagT']), p['k'] * 4.45); OLDPN[G] = dict(CG=cg, hop=hop, stag=(2 * cg[0] + hop[0], 2 * cg[1] + hop[1]))
for G in SU2 + SU3:
    o, n = OLDPN[G]['stag'], PN[G]['stag']
    s = files.setdefault(f, open(os.path.join(D, f)).read())
    m = re.search(r'(\\mathfrak\{C\}_T\^S\(' + re.escape(NAME[G]).replace(r'\\times', r'\\times') + r'\) = &\s*)([\d.]+) \+ ([\d.]+)\\log', s)
    assert m and abs(float(m[2]) - o[0]) < 0.5 and abs(float(m[3]) - o[1]) < 0.06, (G, m and m.groups(), o)
    files[f] = s[:m.start(2)] + f"{g(n[0])} + {g(n[1])}" + s[m.end(3):]
    s = files[f]
    m = re.search(r'\$' + re.escape(NAME[G]) + r'\$\s*&\s*([\d.]+)\s*\+\s*([\d.]+)\$\\log_2\(1/\\varepsilon\)\$\s*&(\s*\$\d+\\lfloor \(d-1\)/2\\rfloor \+ \d+\$\s*)&\$([\d.]+)\+([\d.]+)\\log', s)
    assert m, G
    files[f] = s[:m.start(1)] + f"{g(PN[G]['CG'][0])}+{g(PN[G]['CG'][1])}$\\log_2(1/\\varepsilon)$ &{m[3]}&${g(PN[G]['hop'][0])}+{g(PN[G]['hop'][1])}\\log" + s[m.end(5) + 4:]
for f, t in files.items(): open(os.path.join(D, f), 'w').write(t)
print('patched', list(files))
