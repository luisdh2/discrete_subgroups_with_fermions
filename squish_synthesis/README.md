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
| S216 | 343 | 211 |
| S648 | 2252 | 1602 |

All 78 tables are in `circuits/manifest.json`.

## Spinor diagonalization (d = 3,4)

Each W^i_± is implemented as its exact fermionic (Gaussian) lift, using singly controlled Givens rotations with CZ Jordan-Wigner strings.
This is correct on every occupation state, including a color holding several fermions in different spinor components.
The earlier triply-controlled circuits applied W only when a color held one fermion.
The new circuits cost **4 T per color per W**, with no Toffolis and no ancillas, for SU(2) and SU(3).
`python3 spinor/gen_spinor.py OUT` regenerates and verifies all 16 circuits.

## Requirements

Python 3 with numpy, scipy, pyzx, qiskit (verification only); `quizx` CLI; ABC/exorcism; mockturtle (build `truth_tables/xag/xag_mc` with `xag/build.sh`).
