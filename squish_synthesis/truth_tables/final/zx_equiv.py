"""Prove each ZX-optimized circuit equals its Toffoli-level source as a full unitary (up to global phase):
compose optimized with source^dagger, pyzx full_reduce, and require the identity graph.  True = proven equal;
False = not reduced to identity (INCONCLUSIVE, not a disproof); TIMEOUT = cap hit.
Pairs: best_all picks (.qz/.pz/.zx.qasm vs source) and final/stage_basis/*/best.qz.qasm vs best.qasm.
Usage (from truth_tables): python3 final/zx_equiv.py OUT.jsonl   (WORKERS, SECS env)"""
import json, os, sys, glob, multiprocessing as mp, signal
def pairs():
    out = []
    for k, v in json.load(open('final/best_all.json')).items():
        if v['src'] == 'consolidation': out.append((k, f'final/best/{k}.qasm', f'final/best/{k}.zx.qasm'))
        else:
            s = 'final/stage/' + v['src']; out.append((k, s, s[:-5] + ('.pz.qasm' if v.get('how') == 'pyzx' else '.qz.qasm')))
    for d in sorted(glob.glob('final/stage_basis/*/')):
        out.append(('basis:' + os.path.basename(d[:-1]), d + 'best.qasm', d + 'best.qz.qasm'))
    return [p for p in out if os.path.exists(p[2])]
def job(p):
    import pyzx as zx
    k, s, o = p
    def alarm(*a): raise TimeoutError
    signal.signal(signal.SIGALRM, alarm); signal.alarm(int(os.environ.get('SECS', 1800)))
    try:
        c1 = zx.Circuit.load(s); c2 = zx.Circuit.load(o)
        if c1.qubits != c2.qubits: return dict(name=k, result='QUBIT_MISMATCH')
        g = (c2.adjoint() + c1).to_graph() if False else c1.to_graph(); g2 = c2.adjoint().to_graph()
        g.compose(g2); zx.full_reduce(g)
        return dict(name=k, result=bool(g.is_id()), opt=o)
    except TimeoutError: return dict(name=k, result='TIMEOUT', opt=o)
    except Exception as e: return dict(name=k, result='ERROR ' + repr(e)[:150], opt=o)
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    P = sorted(pairs(), key=lambda p: os.path.getsize(p[1]) + os.path.getsize(p[2]))
    done = set()
    if os.path.exists(sys.argv[1]): done = {json.loads(l)['name'] for l in open(sys.argv[1])}
    P = [p for p in P if p[0] not in done]; print(len(P), 'pairs to check', flush=True)
    with mp.Pool(int(os.environ.get('WORKERS', 4)), maxtasksperchild=1) as pool, open(sys.argv[1], 'a') as f:
        for r in pool.imap_unordered(job, P):
            f.write(json.dumps(r) + '\n'); f.flush(); print(r['name'], r['result'], flush=True)
