"""Every downstream cost number in the paper, generated from its inputs (one place to change when inputs change).

Conventions (2026-12-03):
  * Rz = 9.2 + 1.15 L T  (L = log2(1/eps));  Toffoli = 7 T.
  * Squish counted ONCE per C^G: the p/q registers stay live through the diagonal evolution (squish -> rotations ->
    evolve -> rotations^dag -> squish^dag); the 2 in 2 C^G + C^hop covers V and V^dag.
  * C^G(SU(3)) = Rz_count * Rz + 7 * flag Toffolis + color squish     (Rz_count = 2 * N_angles, tab:su3gaugerots)
    C^G(SU(2)) = Rz_count * Rz + 7 * extra Toffolis + color squish     (4 Rz per value; paper Sec. IV)
  * C^hop = k * T_diag + 2 * (hopping squish + hopping flag T),  T_diag = 38.8 + 4.6 L  (4 Rz + controlled H; Sec. VI)
  * Staggered per link: 2 C^G + C^hop.
  * Spinor: 8N (d = 1, 2), 16N (d = 3, 4; singly controlled Givens, spinor/gen_spinor.py)  ->  8N floor((d-1)/2) + 8N.
INPUTS can be swapped for ours (squish values, rotation counts) later.
Usage: python3 paper_numbers.py [inputs.json [out.json]]   -> prints a table and writes paper_numbers.json (or out.json)
"""
import json, sys, os
RZ = (9.2, 1.15); TOF = 7; TD = (38.8, 4.6)
INPUTS = {   # the paper's current inputs
 'Q8':   dict(N=2, rz=28, tof=10,  sq=28,    k=6,   hsq=77,    hflagT=0),
 'BT':   dict(N=2, rz=52, tof=44,  sq=189,   k=10,  hsq=84,    hflagT=0),
 'BO':   dict(N=2, rz=60, tof=56,  sq=917,   k=28,  hsq=434,   hflagT=0),
 'D27':  dict(N=3, rz=70, tof=228, sq=427,   k=24,  hsq=28,    hflagT=56),
 'D54':  dict(N=3, rz=130, tof=590, sq=2023, k=42,  hsq=198,   hflagT=196),
 'S108': dict(N=3, rz=164, tof=778, sq=7854, k=60,  hsq=136,   hflagT=700),
 'S216': dict(N=3, rz=184, tof=892, sq=12789, k=60, hsq=372,   hflagT=700),
 'S648': dict(N=3, rz=278, tof=1402, sq=89194, k=132, hsq=13615, hflagT=1540),
}
inp = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else INPUTS
out = {}
for G, p in inp.items():
    rot = (p['rz'] * RZ[0] + TOF * p['tof'], p['rz'] * RZ[1])
    cg = (rot[0] + p['sq'], rot[1])
    hop = (p['k'] * TD[0] + 2 * (p['hsq'] + p['hflagT']), p['k'] * TD[1])
    stag = (2 * cg[0] + hop[0], 2 * cg[1] + hop[1])
    out[G] = dict(rot=rot, CG=cg, hop=hop, stag=stag, spinor=f"{8 * p['N']}\\lfloor (d-1)/2\\rfloor + {8 * p['N']}")
json.dump(out, open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paper_numbers.json'), 'w'), indent=1)
fmt = lambda c: f'{round(c[0], 2):g} + {round(c[1], 2):g} L'
print(f"{'G':5} {'rot':>18} {'C^G':>20} {'C^hop':>20} {'staggered':>22}")
for G, o in out.items(): print(f"{G:5} {fmt(o['rot']):>18} {fmt(o['CG']):>20} {fmt(o['hop']):>20} {fmt(o['stag']):>22}")
