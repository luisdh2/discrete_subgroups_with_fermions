S216-eig-full from the Dec 3 XAG run on lenore (~/fermion_primitives_runs/pipe/xag/run4/S216-eig-full, run_xag.py: esop-aig start, mockturtle MC, 44 ANDs).
best.qasm: Toffoli level (83 ccx, 9 inputs, 5 outputs, 39 ancillas), checked on all 512 rows of spec.pla.
best.pz.qasm: consolidate.py --pyzx of best.qasm, 340 T; final/row_zx_check.py --quizx best.qasm best.pz.qasm spec.pla all: 512 rows, 0 failures.
(The 343 recorded on Dec 3 was this circuit under the pyzx of that time; it was never copied back, so the repos held the older 193-ccx circuit, 637 T.)
