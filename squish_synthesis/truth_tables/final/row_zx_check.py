"""Row-wise ZX check for optimized circuits too large for zx_equiv / sparse_check.
For every care row x of SPEC: classically simulate the Toffoli-level source REF on |x,0> to get |y>, then close the ZX
diagram of OPT with inputs |x,0> and outputs <y| and reduce it to a scalar a_x = <y|OPT|x,0> (OPT's graph is full_reduce'd once; each
row then needs only a small full_reduce, then stabilizer decomposition for any leftover non-Clifford part).  OPT is correct on the care rows iff |a_x| = 1 for every
row AND all a_x share one phase (otherwise superposed inputs would pick up relative phases).  Also checks REF itself
against SPEC (care outputs, inputs restored, ancillas clean).
Usage: python3 final/row_zx_check.py [--quizx] REF.qasm OPT.qasm SPEC.pla [NROWS|all|START:END]
  --quizx: do the reductions in Rust (quizx full_simp + stabilizer decomposition; ROWCHECK env = binary built from
  quizx/src/bin/rowcheck.rs), much faster than pyzx for the large S216/S648 circuits."""
import sys, re, cmath, random, os, subprocess, tempfile
import pyzx as zx

def ref_sim(path, s):
    for l in open(path):
        l = l.strip(); g = l.split()[0] if l else ''
        if g not in ('x', 'cx', 'ccx', 'mcx', 'c3x', 'c4x'): continue
        q = [int(v) for v in re.findall(r'\[(\d+)\]', l)]
        if all(s >> c & 1 for c in q[:-1]): s ^= 1 << q[-1]
    return s

def amplitude(g0, nq, s_in, s_out):
    g = g0.copy()                                     # g0 = full_reduce'd graph of OPT (same linear map, scalar included)
    g.apply_state(''.join(str(s_in >> i & 1) for i in range(nq)))
    g.apply_effect(''.join(str(s_out >> i & 1) for i in range(nq)))
    zx.full_reduce(g)
    if g.num_vertices() == 0: return complex(g.scalar.to_number())
    if g.num_vertices() < 40: return complex(zx.tensorfy(g, False).flatten()[0])
    return decomp(g)

def decomp(g):
    terms = zx.simulate.replace_magic_states(g)       # SumGraph of Clifford terms (BSS/catn decompositions)
    tot = 0
    for h in terms.graphs:
        zx.full_reduce(h)
        tot += complex(h.scalar.to_number()) if h.num_vertices() == 0 else complex(zx.tensorfy(h, False).flatten()[0])
    return tot

if __name__ == '__main__':
    use_qz = sys.argv[1] == '--quizx'
    if use_qz: sys.argv.pop(1)
    ref, opt, spec = sys.argv[1:4]; k = sys.argv[4] if len(sys.argv) > 4 else 'all'
    c = zx.Circuit.load(opt); nq = c.qubits
    if not use_qz:
        g0 = c.to_graph(); zx.full_reduce(g0)
        print('pre-reduced: V', g0.num_vertices(), 'T', zx.tcount(g0), flush=True)
    rows = [m.groups() for m in (re.match(r'^([01]+) ([01-]+)$', l.strip()) for l in open(spec)) if m]
    random.seed(0)
    if k == 'all': sel = rows
    elif ':' in k: i0, i1 = map(int, k.split(':')); sel = rows[i0:i1]        # row slice, for sharding (phases are
    else: sel = random.sample(rows, min(int(k), len(rows)))                  # then compared across shards by row_zx_merge)
    ni, no = len(rows[0][0]), len(rows[0][1]); bad_ref = bad = 0; ph0 = None; maxdev = 0
    bits = lambda s: ''.join(str(s >> i & 1) for i in range(nq))
    if use_qz:                                        # all rows in one Rust process (one pre-reduction)
        st = [sum(1 << i for i, ch in enumerate(a) if ch == '1') for a, b in sel]
        with tempfile.NamedTemporaryFile('w', suffix='.rows', delete=False) as f:
            for s0 in st: f.write(f'{bits(s0)} {bits(ref_sim(ref, s0))}\n')
        exe = os.environ.get('ROWCHECK', os.path.expanduser('~/tools/quizx/target/release/rowcheck'))
        with tempfile.NamedTemporaryFile('w', suffix='.qasm', delete=False) as fq:   # quizx's to_graph turns swap into
            for l in open(opt):                                                       # a wire permutation that reorders
                m = re.match(r'\s*swap (\w+\[\d+\]),\s*(\w+\[\d+\]);', l)          # the outputs: expand to 3 CNOTs
                fq.write(f'cx {m[1]}, {m[2]};\ncx {m[2]}, {m[1]};\ncx {m[1]}, {m[2]};\n' if m else l)
        p = subprocess.Popen([exe, fq.name, f.name], stdout=subprocess.PIPE, text=True)
        print(p.stdout.readline().strip(), flush=True)
        qamp = (complex(float(l.split()[1]), float(l.split()[2])) for l in p.stdout)
    for a, b in sel:
        s0 = sum(1 << i for i, ch in enumerate(a) if ch == '1'); y = ref_sim(ref, s0)
        okr = (y & ((1 << ni) - 1)) == s0 and (y >> (ni + no)) == 0 and \
            all(ch == '-' or (y >> (ni + j) & 1) == (ch == '1') for j, ch in enumerate(b))
        bad_ref += not okr
        amp = next(qamp) if use_qz else amplitude(g0, nq, s0, y)
        ph0 = amp if ph0 is None else ph0
        dev = max(abs(abs(amp) - 1), abs(amp - ph0)); maxdev = max(maxdev, dev)
        bad += dev > 1e-6
        print(a, f'{abs(amp):.6f}', f'{cmath.phase(amp):+.6f}', 'ok' if dev <= 1e-6 and okr else 'FAIL', flush=True)
    print(f'{len(sel)} rows, ref failing {bad_ref}, opt failing {bad}, max deviation {maxdev:.2e}')
