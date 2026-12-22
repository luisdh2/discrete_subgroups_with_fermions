# Squish synthesis and spinor circuits

Code and verified circuits behind the T-counts in the fermion-primitives paper. There are two parts:

1. **Squish circuits** (group element -> angle/eigenvalue registers) for Q8, BT, BO, Δ(27), Δ(54), Σ(36×3), Σ(72×3), Σ(216×3).
2. **Spinor diagonalization** for Wilson fermions in d = 3,4 (`spinor/`).

## Layout

| Path | What |
|---|---|
| `circuits/<TABLE>/` | Best circuit per truth table: `toffoli.qasm` (verified against `spec.pla` on every care row), `clifford_t.qasm` (ZX-optimized, quizx or pyzx), `spec.pla` |
| `circuits/manifest.json` | T-count, method and origin per table |
| `truth_tables/` | Pipeline: exorcism ESOP -> SAT polish (`esop_sat.py`) -> mockturtle XAG (`xag/`) -> Bennett circuit -> quizx `opt --full` / pyzx |
| `truth_tables/final/` | `collect_best.py` (verify + score every candidate), `pyzx_top.py`, `e2e_best.py` (end-to-end physics check), `cost_model.py`, `paper_numbers.py` (every downstream cost number in the paper) |
| `truth_tables/verify_e2e.py`, `verify_su2.py` | End-to-end check that a squish circuit + controlled rotations reproduce V_g |
| `spinor/` | `gen_spinor.py` emits and verifies the d=3,4 W circuits; `fig_spinor.py` draws the paper figures |
| `scripts/` | Cross-checks (Luis vs Edison tables, qasm vs pla) |
| `truth_tables/final/stage_basis/<dir>/` | Base-angle squish circuits (one register bit per base angle): `best.qasm` (Toffoli level), `best.qz.qasm` (Clifford+T), `spec.pla`, `basis.json`. `final/basis_table.json` says which angle of which group uses them |
| `truth_tables/final/verify/summary.json` | Verification status of all 191 circuits (78 per-value tables + 113 base-angle circuits): ZX identity, or every truth-table row by statevector |
| `truth_tables/final/paper_inputs_C.py`, `paper_numbers.py` | Paper cost numbers: `python3 final/paper_inputs_B.py && python3 final/paper_inputs_C.py && python3 final/paper_numbers.py final/paper_inputs_C.json final/paper_numbers_C.json` (from `truth_tables/`) |
| `truth_tables/final/polycheck/` | Paper figures of the Q8 squish circuits (see below) |

File names use group orders: D27 = Δ(27), D54 = Δ(54), S108 = Σ(36×3), S216 = Σ(72×3), S648 = Σ(216×3).

Table names are `GROUP-OUTPUT-full|select`: `eig` = eigenvalue register, `t1..t3`/`p2,p4,p5` (SU(3)) and `th`/`be` (SU(2)) = angle registers.
`full` covers all elements; `select` only the elements new to that group.

## Eigenvalue-register T-counts (full / select)

| Group | full | select |
|---|---|---|
| Q8 | 15 | — |
| BT | 35 | 23 |
| BO | 66 | 44 |
| D27 | 20 | — |
| D54 | 106 | 65 |
| S108 | 214 | 104 |
| S216 | 340 | 211 |
| S648 | 2252 | 1602 |

All 78 tables are in `circuits/manifest.json`.

## Spinor diagonalization (d = 3,4)

Each W^i_± is implemented as its exact fermionic (Gaussian) lift, using singly controlled Givens rotations with CZ Jordan-Wigner strings.
This is correct on every occupation state, including a color holding several fermions in different spinor components.
The earlier triply-controlled circuits applied W only when a color held one fermion.
The new circuits cost **4 T per color per W**, with no Toffolis and no ancillas, for SU(2) and SU(3).
`python3 spinor/gen_spinor.py OUT` regenerates and verifies all 16 circuits.

## Paper figures

Each script checks the drawn circuit by statevector simulation (every input, one common phase) and its T count before writing the quantikz source. Compile the output next to `circuit_colors.tex` (copies in `truth_tables/final/polycheck/` and `spinor/`).

| Figure | Command |
|---|---|
| Q8 color squish $U_{p,\rm sq.}$, $U_{q,\rm sq.}$ | `cd truth_tables; ROWSEP=0.5cm QWIDTH=200 python3 final/polycheck/su2_color_zx_figs.py OUT Q8` |
| Q8 eigenvalue squish (BT, BO too) | `cd truth_tables; GAP=0.3cm ROWSEP=0.65cm QWIDTH=200 python3 final/polycheck/su2_eig_zx_figs.py OUT` |
| $W^{3d-4d}_{SU(N)}$, N = 2, 3 | `cd spinor; python3 fig_spinor.py N OUT.tex 'W^{3d-4d}_{SU(N)}(\vec{\theta},\phi_7)'` |

The figures draw `circuits/NAME/clifford_t.qasm`, except Q8-be-full, which is drawn from `clifford_t_pyzx.qasm`: the pyzx form of the same Toffoli circuit, with the same T count (7). The quizx file keeps raw H-CZ-H pairs and swaps and is not drawn.

## Requirements

Python 3 with numpy, scipy, pyzx, qiskit (verification only); `quizx` CLI; ABC/exorcism; mockturtle (build `truth_tables/xag/xag_mc` with `xag/build.sh`).
