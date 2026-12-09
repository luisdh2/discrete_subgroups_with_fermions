"""Idempotent: write the current numbers (paper_inputs_B.json -> paper_numbers.py, paper_squish_table.json, paper_ancillas.json)
into the paper .tex files.  Equations are found by their left-hand side, table rows by group name inside the labeled table.
Usage (from truth_tables): python3 final/paper_inputs_B.py && python3 final/paper_inputs_C.py && python3 final/patch_paper.py PAPER_DRAFT_DIR
"""
import json, sys, subprocess, re, os
D = sys.argv[1]
subprocess.run([sys.executable, 'final/paper_numbers.py', 'final/paper_inputs_B.json'], check=True, capture_output=True)
PN = json.load(open('final/paper_numbers.json')); INP = json.load(open('final/paper_inputs_B.json'))
# resource section (C^G column, staggered link costs): base-angle codes where cheaper (paper_inputs_C.py)
subprocess.run([sys.executable, 'final/paper_numbers.py', 'final/paper_inputs_C.json', 'final/paper_numbers_C.json'], check=True, capture_output=True)
PNC = json.load(open('final/paper_numbers_C.json'))
TAB = json.load(open('final/paper_squish_table.json')); ANC = json.load(open('final/paper_ancillas.json'))
NAME = {'Q8': r'\mathbb{Q}_8', 'BT': r'\mathbb{BT}', 'BO': r'\mathbb{BO}', 'D27': r'\Delta(27)', 'D54': r'\Delta(54)',
        'S108': r'\Sigma(36\times3)', 'S216': r'\Sigma(72\times3)', 'S648': r'\Sigma(216\times3)'}
SU2 = ['Q8', 'BT', 'BO']; SU3 = ['D27', 'D54', 'S108', 'S216', 'S648']; A3 = ['t1', 't2', 't3', 'p2', 'p4', 'p5']
g = lambda x: f'{round(x, 2):g}'
L = r'\log_2(1/\varepsilon)'
files = {}
def get(f):
    if f not in files: files[f] = open(os.path.join(D, f)).read()
    return files[f]
def set_eq(f, key, rhs):
    s = get(f); lines = s.split('\n'); hit = [i for i, l in enumerate(lines) if key in l and not l.lstrip().startswith('%')]
    assert len(hit) == 1, (f, key, len(hit))
    l = lines[hit[0]]; k = l.index(key) + len(key); rest = l[k:]
    m = re.match(r'^(\s*(?:=\s*&|&\s*=|=)\s*)(.*?)(\s*\\notag\\\\\s*|\.\s*|\s*)$', rest)
    assert m, (key, rest)
    lines[hit[0]] = l[:k] + m[1] + rhs + m[3]; files[f] = '\n'.join(lines)
def set_row(f, label, name, cells):
    s = get(f); i = s.index(r'\label{' + label + '}'); a = s.rindex(r'\begin{table', 0, i); b = s.index(r'\end{table', i)
    block = s[a:b]; pat = re.compile(r'^(\s*)\$' + re.escape(name) + r'\$\s*&.*?\\\\(.*)$', re.M)
    ms = list(pat.finditer(block)); assert len(ms) == 1, (label, name, len(ms))
    m = ms[0]; new = m[1] + '$' + name + '$ & ' + ' & '.join(map(str, cells)) + '\\\\' + m[2]
    files[f] = s[:a] + block[:m.start()] + new + block[m.end():] + s[b:]
lin = lambda c, sep=' + ': f'{g(c[0])}{sep}{g(c[1])}'
# SU(2)
f = 'section_su2_diag.tex'
for G in SU2:
    set_eq(f, rf'\mathfrak{{C}}_{{\rm squish}}({NAME[G]})', f"{{{INP[G]['sq']}}}")
    set_eq(f, rf'\mathfrak{{C}}_{{\rm rot}}({NAME[G]})', f"{g(INP[G]['rz'] * 9.2 + 7 * INP[G]['tof'])} + {{{g(INP[G]['rz'] * 1.15)}}} {L}")
    set_eq(f, rf'\mathfrak{{C}}_{{\mathcal{{G}}}}({NAME[G]})', f"{lin(PN[G]['CG'])} {L}")
    set_row(f, 'tab:su2squishcosts', NAME[G], [TAB[G]['th'], TAB[G]['be'], INP[G]['sq'], ANC[G]['color']])
# SU(3)
f = 'section_su3_diag.tex'
for G in SU3:
    set_eq(f, rf'\mathfrak{{C}}_{{\rm squish}}({NAME[G]})', f"{{{INP[G]['sq']}}}")
    set_eq(f, rf'\mathfrak{{C}}_{{\rm rot}}({NAME[G]})', f"{g(INP[G]['rz'] * 9.2)} + {g(INP[G]['rz'] * 1.15)}{L}")
    set_eq(f, rf'\mathfrak{{C}}_{{\mathcal{{G}}}}({NAME[G]})', f"{lin(PN[G]['CG'])}{L}")
    set_row(f, 'tab:su3squishcosts', NAME[G], [TAB[G][a] for a in A3] + [INP[G]['sq'], ANC[G]['color']])
    set_row(f, 'tab:su3flagcomp', NAME[G], [TAB[G]['flags'][a] for a in A3] + [round(INP[G]['tof'])])
# hopping
f = 'section_hopping.tex'
for G in SU2:
    set_eq(f, rf'\mathfrak{{C}}_{{\rm hop}}({NAME[G]})', f"{lin(PN[G]['hop'], '+')}{L}")
    set_row(f, 'tab:su2hopsquishcosts', NAME[G], [INP[G]['hsq'], ANC[G]['eig']])
for G in SU3:
    set_eq(f, rf'\mathfrak{{C}}_{{\rm hop}}({NAME[G]})', f"{lin(PN[G]['hop'])}{L}")
    set_row(f, 'tab:su3hopsquishcosts', NAME[G], [INP[G]['hsq'], ANC[G]['eig']])
# resources
f = 'section_resources.tex'
for G in SU2 + SU3:
    set_eq(f, rf'\mathfrak{{C}}^{{S}}({NAME[G]})', f"{lin(PNC[G]['stag'])}{L}")
    s = get(f); m = re.search(r'(\$' + re.escape(NAME[G]) + r'\$\s*&)\s*[\d.]+\s*\+\s*[\d.]+(\$\\log_2\(1/\\varepsilon\)\$\s*&\s*\$\d+\\lfloor \(d-1\)/2\\rfloor \+ \d+\$\s*&\$)[\d.]+\+[\d.]+(\\log)', s)
    assert m, G
    files[f] = s[:m.start()] + m[1] + ' ' + lin(PNC[G]['CG'], '+') + m[2] + lin(PNC[G]['hop'], '+') + m[3] + s[m.end():]
for f, t in files.items(): open(os.path.join(D, f), 'w').write(t)
print('patched', list(files))
