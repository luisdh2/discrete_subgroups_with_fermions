"""Cross-check the three sources for the SU(3) squish maps, element by element:
  (1) Luis's notebook (euler_angles.nb -> <G>_numeric.json): per-element Euler angles and ordered eigenvalues
  (2) the paper's register tables (su3map_codes_source.tex, the original appendix code tables, for angles, section_hopping.tex for eigenvalues)
  (3) Luis's hand polynomials (binary_polynomials.py, parsed statically) and Edison's minimized ESOPs (.pla)

Builds the truth table (1)+(2) -> element -> register bits, then finds the input-bit layout under which
(3) agrees best, and reports agreement per angle.

Usage: python3 check_tables.py PAPER_DIR PLA_DIR LUIS_POLY_FILE HELPER(luis_vs_edison.py)
"""
import sys, re, json, math, itertools as it
import numpy as np

paper, pla_dir, luis_file, helper = sys.argv[1:5]
src = open(helper).read().split("ANG = static_get_angles")[0]
sys.argv = [helper, luis_file, pla_dir]
exec(src)                       # static_get_angles, parse, evalp, read_pla, eval_pla
ANG = static_get_angles(luis_file)

# ---------- LaTeX value -> number ----------
s3 = math.sqrt(3)
CONST = {
    r'\alpha_1': math.sqrt(3 + s3), r'\alpha_2': math.sqrt(3 - s3),
    r'\alpha_3': math.sqrt(6 + 2*s3), r'\alpha_4': math.sqrt(6 - 2*s3),
}
eta = [math.acos(2*math.sin(2*math.pi/9)/math.sqrt(9 + 6*s3*math.cos(math.pi/18))),
       math.acos(2*math.cos(math.pi/18)/math.sqrt(9 - 6*s3*math.sin(math.pi/9))),
       math.acos(2*math.cos(math.pi/18)/math.sqrt(9 + 6*s3*math.cos(math.pi/18)))]
tau = [math.atan(2*math.cos(2**i*math.pi/9)) for i in range(3)]
kap = [math.atan(1/(2*math.cos(2**i*math.pi/9))) for i in range(3)]


def latex_value(v):
    v = v.strip().strip('$').strip()
    t = v.replace('$', '')
    for i in range(3):
        t = t.replace(rf'\eta_{i+1}', f'({eta[i]})').replace(rf'\tau_{i+1}', f'({tau[i]})').replace(rf'\kappa_{i+1}', f'({kap[i]})')
    for k, val in CONST.items():
        t = t.replace(k, f'({val})')
    t = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
    t = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', t)
    t = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', t)
    t = t.replace(r'\pi', '*pi').replace('(*pi', '(pi').replace('-*pi', '-pi')
    t = re.sub(r'^\*pi', 'pi', t)
    t = re.sub(r'(\d)\s*\*?pi', r'\1*pi', t)
    t = t.replace('arcsec', 'asec').replace('arccot', 'acot').replace('arctan', 'atan')
    env = dict(pi=math.pi, sqrt=math.sqrt, atan=math.atan, asec=lambda x: math.acos(1/x),
               acot=lambda x: math.atan(1/x))
    return eval(t, {'__builtins__': {}}, env)


def tau_or(v):
    return [x for x in tau + kap + eta if abs(x - v) < 1e-3][0]


def parse_angle_tables(path):
    txt = open(path).read()
    tables = {}
    for blk in re.split(r'\\begin\{tabular\}\{ccc\}', txt)[1:]:
        blk = blk.split(r'\end{tabular}')[0]
        hdr = re.search(r'state\s*&\s*\$\\(theta|phi)_(\d)\$', blk)
        if not hdr: continue
        name = ('t' if hdr.group(1) == 'theta' else 'p') + hdr.group(2)
        rows = []
        for m in re.finditer(r'\\ket\{([01]+)\}\$?\s*&\s*([^&]+?)\s*&', blk):
            try:
                rows.append((m.group(1), latex_value(m.group(2))))
            except Exception as e:
                print('  could not parse', name, m.group(2), e)
        tables[name] = rows
    return tables


def parse_eig_table(path):
    txt = open(path).read().split(r'\label{tab:su3mapeigenvalues}')[1].split(r'\end{tabular}')[0]
    w3 = 1/3
    rows = []
    for m in re.finditer(r'\\ket\{([01]+)\}\$\s*&\s*\$(.*?)\$\s*\\\\', txt):
        body = m.group(2).replace(r'\left', '').replace(r'\right', '').replace(chr(92), '').replace(' ', '')
        tok = re.compile(r'-?e\^\{-?frac\{\d*ipi\}\{\d+\}\}|-?omega_\{18\}(?:\^\{-?\d+\})?|-?omega_3(?:\^\{-1\}|\^2)?|-?i|-?1')
        parts = tok.findall(body)
        vals = []
        for p in parts:
            sign = 0.0
            if p.startswith('-'): sign = 0.5; p = p[1:]
            if p == '1': a = 0.0
            elif p == 'i': a = 0.25
            elif p == 'omega_3': a = w3
            elif p == 'omega_3^2': a = 2*w3
            elif p in ('omega_3^{-1}','omega_3^{-1'): a = -w3
            elif p.startswith('omega_{18}'):   # omega_18 = e^{i pi/9}
                mm = re.fullmatch(r'omega_\{18\}(?:\^\{(-?\d+)\})?', p); a = int(mm.group(1) or 1) / 18
            else:
                mm = re.fullmatch(r'e\^\{(-?)frac\{(\d*)ipi\}\{(\d+)\}\}', p)
                if not mm: raise ValueError(p)
                k = int(mm.group(2) or 1); a = (-1 if mm.group(1) else 1)*k/(2*int(mm.group(3)))
            vals.append(round(((a + sign) % 1)*36) % 36)
        rows.append((m.group(1), tuple(vals)))
    return rows


ang_tables = parse_angle_tables('su3map_codes_source.tex')  # original appendix code tables (paper now prints a compact form)
eig_table = parse_eig_table(f'{paper}/section_hopping.tex')
import os
if os.environ.get('T3FIX') and sum(b == '0100' for b, v in ang_tables['t3']) > 1:   # old paper theta_3 table listed |0100> twice (1.2199 and 0.6319); fixed in the paper since
    c12, c06 = os.environ['T3FIX'].split(',')
    dup = {round(v, 4): v for b, v in ang_tables['t3'] if b == '0100'}
    ang_tables['t3'] = [(b, v) for b, v in ang_tables['t3'] if b != '0100'] + [(c12, dup[1.2199]), (c06, dup[0.6319])]
print('paper tables:', {k: len(v) for k, v in ang_tables.items()}, 'eig rows:', len(eig_table))

ORDER = ['t1', 't2', 't3', 'p2', 'p4', 'p5']
FIELDS = {'D27': [3, 3, 3], 'D54': [3, 3, 3, 2], 'S108': [3, 3, 3, 4], 'S216': [3, 3, 3, 4, 2], 'S648': [3, 3, 3, 4, 2, 3]}


def code_for(name, value, G):
    hits = [b for b, v in ang_tables[name] if abs(v - value) < 1e-7]
    return hits


def layouts(G):
    sizes = FIELDS[G]
    widths = [1 if k == 2 else 2 for k in sizes]
    for forder in it.permutations(range(len(sizes))):
        for msb in (False, True):
            for rev in (False, True):
                yield forder, msb, rev, widths


def encode(idx, layout):
    forder, msb, rev, widths = layout
    bits = []
    for f in forder:
        b = [(idx[f] >> j) & 1 for j in range(widths[f])]
        bits += b[::-1] if msb else b
    return bits[::-1] if rev else bits


report = []
for G in ['D27', 'D54', 'S108', 'S216', 'S648']:
    try:
        data = json.load(open(f'{G}_numeric.json'))
    except FileNotFoundError:
        print(G, ': notebook export not available yet'); continue
    idxs = [tuple(d['idx']) for d in data]
    # ---- truth table from notebook + paper tables
    tt = {}; missing = {}
    for name_i, name in enumerate(ORDER):
        col = []
        for d in data:
            v = d['angles'][name_i]
            hits = code_for(name, v, G)
            if not hits:
                missing.setdefault(name, set()).add(round(v, 6)); col.append(None)
            else:
                col.append(hits[0])
        tt[name] = col
    eig_col = []
    eig_missing = set()
    for d in data:
        key = tuple(round((a % 1)*36) % 36 for a in d['eig_arg_over_2pi'])
        hits = [b for b, k in eig_table if k == key]
        if not hits: eig_missing.add(key); eig_col.append(None)
        else: eig_col.append(hits[0])
    tt['eig'] = eig_col
    for name in ORDER:
        if name in missing:
            print(f'{G} {name}: notebook angle values NOT in paper table: {sorted(missing[name])}')
    if eig_missing: print(f'{G} eig: notebook eigen-orderings NOT in paper table (units of 2pi/36): {sorted(eig_missing)}')

    # ---- compare to Luis polys and Edison pla, per angle
    luis_ang = ANG[G][False]; luis_eig = ANG[G][True]
    nin = min(q for _, q in luis_ang)
    # split Luis outputs per angle using the pla output counts (same counts as verified earlier)
    counts = {}
    for name in ORDER + ['eig']:
        n, m, cubes = read_pla(f'{pla_dir}/{G}-{name}.pla'); counts[name] = (n, m, cubes)
    luis_split = {}; pos = 0
    for name in ORDER:
        m = counts[name][1]; luis_split[name] = [parse(p) for p, _ in luis_ang[pos:pos+m]]; pos += m
    luis_split['eig'] = [parse(p) for p, _ in luis_eig]

    for name in ORDER + ['eig']:
        n, m, cubes = counts[name]
        target = tt[name]
        known = [i for i, c in enumerate(target) if c is not None]
        best = {}
        for src_name in ('Luis', 'Edison'):
            bestscore = (-1, None)
            for lay in layouts(G):
                X = np.array([encode(idxs[i], lay) for i in known], bool)
                if src_name == 'Luis':
                    X = np.concatenate([X, np.zeros((len(X), max(0, nin - X.shape[1])), bool)], 1)[:, :nin]
                    out = np.array([evalp(P, X) for P in luis_split[name]]).T
                else:
                    X = np.concatenate([X, np.zeros((len(X), max(0, n - X.shape[1])), bool)], 1)[:, :n]
                    out = eval_pla(m, cubes, X)
                for oo in ('as-is', 'reversed'):
                    o = out if oo == 'as-is' else out[:, ::-1]
                    # compare against the low m bits of the paper code (paper codes are wider; larger-group bits)
                    T = np.array([[int(ch) for ch in target[i][-m:]] for i in known], bool)
                    score = int((o == T).all(1).sum())
                    if score > bestscore[0]: bestscore = (score, (lay[0], lay[1], lay[2], oo))
            best[src_name] = bestscore
        line = (f'{G:5s} {name:3s} elements with a paper code: {len(known):3d}/{len(idxs)}  '
                f'Luis matches {best["Luis"][0]:3d}  Edison matches {best["Edison"][0]:3d}   '
                f'(best layouts: Luis {best["Luis"][1]}, Edison {best["Edison"][1]})')
        print(line); report.append(line)
