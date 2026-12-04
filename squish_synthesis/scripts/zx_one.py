"""ZX T-count for one circuit, same steps as Edison's simplify_circuit.py, with timing and qubit/T before-after."""
import sys, time, pyzx as zx
f = sys.argv[1]; t0 = time.time()
c = zx.Circuit.load(f)
g = c.to_graph(); zx.simplify.full_reduce(g)
circ = zx.extract_circuit(g).to_basic_gates()
circ = zx.optimize.full_optimize(circ)
print(f"{f.split('/')[-1][:-5]},tcount_in={c.to_basic_gates().tcount()},tcount_zx={circ.tcount()},qubits={c.qubits},secs={time.time()-t0:.0f}", flush=True)
