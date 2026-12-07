"""Comparison table: our best verified T-counts vs Edison (SU(3) only; same scoring: min of quizx and pyzx full) vs the paper.
Reads final/best_all.json and final/edison_scores.json (written by collect_best.py).  Writes final/comparison.md.
Edison's circuits implement the paper's polynomials = the 'select' tables (for Q8/D27, the first group of each chain,
select = full).  Paper numbers are per-group totals (color squish = sum over angles; eig = hopping squish); the paper's eig
values for D54/S108/S216 were later overwritten with Edison's ZX values, the originals (392/469/616) are used here.
"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = {k: v['T'] for k, v in json.load(open('best_all.json')).items()}
E = json.load(open('edison_scores.json'))
PAPER = {'Q8': (28, 77), 'BT': (189, 84), 'BO': (917, 434), 'D27': (427, 28), 'D54': (2023, 392),
         'S108': (7854, 469), 'S216': (12789, 616), 'S648': (89194, 13615)}
SU2 = ['Q8', 'BT', 'BO']; SU3 = ['D27', 'D54', 'S108', 'S216', 'S648']
FIRST = {'Q8', 'D27'}

def ours(g, a, m):
    if g in FIRST: m = 'full'
    return B.get(f'{g}-{a}-{m}')

def tot(xs): return None if any(x is None for x in xs) else sum(xs)
def f(x): return '–' if x is None else str(x)

L = ['# Squish T-counts: ours vs Edison vs paper', '',
     'Ours = best verified circuit per table (quizx `opt --full`, or pyzx full_reduce+full_optimize where it was lower).',
     'Every set of angle circuits below passed the end-to-end physics check (decoded angles diagonalize every element).',
     'Edison = his merged circuits (paper polynomials, select tables), rescored the same way. His SU(2) values are dropped (unverifiable).',
     'Paper = per-group totals as printed (eig: original paper values, before Edison\'s ZX numbers were pasted in).', '']
L += ['## Per-angle', '', '| table | ours full | ours select | Edison | paper (group total) |', '|---|---|---|---|---|']
for g in SU2 + SU3:
    angles = ['th', 'be'] if g in SU2 else ['t1', 't2', 't3', 'p2', 'p4', 'p5']
    for a in angles + ['eig']:
        L.append(f'| {g}-{a} | {f(ours(g, a, "full"))} | {f(ours(g, a, "select"))} | {f(E.get(f"{g}-{a}")) if g in SU3 else "dropped"} | |')
    L.append(f'| **{g} color total** | **{f(tot([ours(g, a, "full") for a in angles]))}** | **{f(tot([ours(g, a, "select") for a in angles]))}** | '
             f'**{f(tot([E.get(f"{g}-{a}") for a in angles])) if g in SU3 else "dropped"}** | **{PAPER[g][0]}** |')
    L.append(f'| **{g} eig** | **{f(ours(g, "eig", "full"))}** | **{f(ours(g, "eig", "select"))}** | '
             f'**{f(E.get(f"{g}-eig")) if g in SU3 else "dropped"}** | **{PAPER[g][1]}** |')
L += ['', '## Summary (color squish total / eig squish)', '', '| group | ours full | ours select | Edison | paper | select vs paper |', '|---|---|---|---|---|---|']
for g in SU2 + SU3:
    angles = ['th', 'be'] if g in SU2 else ['t1', 't2', 't3', 'p2', 'p4', 'p5']
    of, os_ = tot([ours(g, a, 'full') for a in angles]), tot([ours(g, a, 'select') for a in angles])
    ed = tot([E.get(f'{g}-{a}') for a in angles]) if g in SU3 else None
    L.append(f'| {g} | {f(of)} / {f(ours(g, "eig", "full"))} | {f(os_)} / {f(ours(g, "eig", "select"))} | '
             f'{(f(ed) + " / " + f(E.get(g + "-eig"))) if g in SU3 else "dropped"} | {PAPER[g][0]} / {PAPER[g][1]} | '
             f'{PAPER[g][0] / os_:.1f}x / {PAPER[g][1] / ours(g, "eig", "select"):.1f}x |')
open('comparison.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
