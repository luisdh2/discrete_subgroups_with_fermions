"""Compare Luis's hand-written binary polynomials with Edison's minimized ESOP .pla files.
Luis's binary_polynomials.py is read statically with `ast` (string literals only); it is never executed."""
import sys, re, ast
import numpy as np

luis_file, pla_dir = sys.argv[1], sys.argv[2]


def static_get_angles(path):
    tree = ast.parse(open(path).read())
    fn = [n for n in tree.body if isinstance(n, ast.FunctionDef)][0]
    res = {}

    def walk_branch(stmts):
        strs, out = {}, {}
        for st in stmts:
            if isinstance(st, ast.Assign) and isinstance(st.value, ast.Constant) and isinstance(st.value.value, str):
                strs[st.targets[0].id] = st.value.value
            if isinstance(st, ast.If) and isinstance(st.test, ast.Name) and st.test.id == 'eig':
                for flag, body in ((True, st.body), (False, st.orelse)):
                    for b in body:
                        if isinstance(b, ast.Assign) and b.targets[0].id == 'angles':
                            out[flag] = [(strs[e.elts[0].id], e.elts[1].value) for e in b.value.elts]
        return out

    node = [n for n in fn.body if isinstance(n, ast.If)][0]
    while isinstance(node, ast.If):
        if isinstance(node.test, ast.Compare):
            res[node.test.comparators[0].value] = walk_branch(node.body)
        node = node.orelse[0] if node.orelse and isinstance(node.orelse[0], ast.If) else None
    return res


TOK = re.compile(r'\\bar\{x\}_(\{\d+\}|\d)|x_(\{\d+\}|\d)|\(|\)|1')


def parse(poly):
    s = poly.replace('& = &', '').replace(r'& \oplus &', '\\\\').replace('\n', ' ')
    terms = [t.strip() for t in s.split('\\\\') if t.strip()]
    idx = lambda g: int(g.strip('{}')) - 1
    parsed = []
    for t in terms:
        toks = list(TOK.finditer(t))
        factors, i = [], 0
        while i < len(toks):
            g = toks[i].group(0)
            if g == '(':
                j, summ = i + 1, []
                while toks[j].group(0) != ')':
                    m = toks[j]; gg = m.group(0)
                    summ.append(('1',) if gg == '1' else ('x', idx(m.group(2))) if gg.startswith('x_') else ('nx', idx(m.group(1))))
                    j += 1
                factors.append(('sum', summ)); i = j + 1; continue
            m = toks[i]
            factors.append(('1',) if g == '1' else ('x', idx(m.group(2))) if g.startswith('x_') else ('nx', idx(m.group(1))))
            i += 1
        parsed.append(factors)
    return parsed


def lit(f, X):
    return np.ones(len(X), bool) if f[0] == '1' else X[:, f[1]].copy() if f[0] == 'x' else ~X[:, f[1]]


def evalp(P, X):
    out = np.zeros(len(X), bool)
    for factors in P:
        t = np.ones(len(X), bool)
        for f in factors:
            if f[0] == 'sum':
                v = np.zeros(len(X), bool)
                for s in f[1]:
                    v ^= lit(s, X)
                t &= v
            else:
                t &= lit(f, X)
        out ^= t
    return out


def read_pla(f):
    n = m = None; cubes = []
    for l in open(f):
        l = l.strip()
        if l.startswith('.i '): n = int(l.split()[1])
        elif l.startswith('.o '): m = int(l.split()[1])
        elif l and l[0] in '01-':
            a, b = l.split(); cubes.append((a, b))
    return n, m, cubes


def eval_pla(m, cubes, X):
    out = np.zeros((len(X), m), bool)
    for a, b in cubes:
        t = np.ones(len(X), bool)
        for j, c in enumerate(a):
            if c == '1': t &= X[:, j]
            elif c == '0': t &= ~X[:, j]
        for k, c in enumerate(b):
            if c == '1': out[:, k] ^= t
    return out


ANG = static_get_angles(luis_file)
for G in ['D27', 'D54', 'S108', 'S216', 'S648']:
    for eig in (True, False):
        angles = ANG[G][eig]
        nin = min(q for _, q in angles)
        X = ((np.arange(2 ** nin)[:, None] >> np.arange(nin)[None, :]) & 1).astype(bool)
        L = [evalp(parse(p), X) for p, _ in angles]
        pairs = [(0, 1), (2, 3), (4, 5)] + ([(9, 10)] if G == 'S648' else [])
        invalid = np.zeros(len(X), bool)
        for a, b in pairs:
            invalid |= X[:, a] & X[:, b]
        pos = 0
        for tname in (['eig'] if eig else ['t1', 't2', 't3', 'p2', 'p4', 'p5']):
            n, m, cubes = read_pla(f'{pla_dir}/{G}-{tname}.pla')
            Xe = X if n == nin else np.concatenate([X, np.zeros((len(X), n - nin), bool)], 1)
            Fe = eval_pla(m, cubes, Xe)
            Lg = np.array(L[pos:pos + m]).T; pos += m
            diff = (Lg != Fe).any(1)
            print(f"{G:5s} {tname:3s} n_luis={nin:2d} n_pla={n:2d} m={m}  differ={int(diff.sum()):5d}/{len(X)}"
                  f"  differ_on_valid={int((diff & ~invalid).sum())} (#valid={int((~invalid).sum())})")
        if pos != len(L):
            print('   output-count mismatch:', pos, 'pla outputs vs', len(L), 'Luis outputs')
