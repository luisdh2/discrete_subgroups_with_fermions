"""Fiducial T-count estimates for the full Kogut-Susskind Hamiltonian with fermions (paper Sec. resources).
Every cost is A + B L with L = log2(1/eps); each Rz contributes 1.15 L, so a Trotter evolution needs N_R = B_tot / 1.15
rotations.  The total synthesis error eps_T is split evenly over all of them: eps = eps_T / N_R (closed form, since
N_R does not depend on eps).
Per Trotter step (d N_s^d links, N_s^d sites):
  link  gauge:   2 U_FT + U_Phi + (d-1) (U_Tr / 2 + 3 U_x + 3 U_-1)        (KS formula; 3, not 6, see footnote)
  link  fermion: N_f * C^F_link,  C^S = 2 C^G + C^hop,  C^W = 2 ceil(d/2) [2 C^G + C^hop] + C^spinor
  site  mass:    staggered N_c N_f Rz,  Wilson 2 ceil(d/2) N_c N_f Rz
Usage: python3 final/fiducial.py [d Ns Nt epsT Nf]   (defaults 3 10 50 1e-8 1)  -> prints, writes final/fiducial.json"""
import sys, json, math, os
RZ = (9.2, 1.15)
#            C^G             C^hop            U_x  U_-1  U_Tr            U_FT            U_Phi           Nc
G = {
 'Q8':   ((276, 23),       (262.8, 26.7),   7,   7,    (73.6, 9.2),    (14, 0),        (73.6, 9.2),    2),
 'BT':   ((764.8, 50.6),   (458, 44.5),     154, 28,   (101.2, 12.65), (98, 48.3),     (294.4, 36.8),  2),
 'BO':   ((967.4, 59.8),   (1218.4, 124.6), 392, 112,  (350, 4.6),     (216, 48.3),    (588.8, 73.6),  2),
 'D27':  ((1972.6, 66.7),  (1083.2, 106.8), 186, 76,   (148.8, 4.45),  (358.6, 43.7),  (2**6 * 9.2, 2**6 * 1.15), 3),
 'D54':  ((5436.6, 135.7), (2233.6, 186.9), 196, 90,   (1177.6, 147.2), (587, 46),     (2**7 * 9.2, 2**7 * 1.15), 3),
 'S108': ((8698.4, 174.8), (4156, 267),     308, 119,  (378, 8.05),    (1110.6, 55.2), (2**8 * 9.2, 2**8 * 1.15), 3),
 'S216': ((12524.4, 197.8), (4414, 267),    1120, 637, (1414, 8.05),   (5416.4, 71.3), (2**9 * 9.2, 2**9 * 1.15), 3),
 'S648': ((28693, 299),    (12705.6, 587.4), 2548, 2065, (30924, 17.25), (13597.2, 489.9), (330, 11.5), 3),
}
# C^G and C^hop from the generated paper numbers (base-angle codes where cheaper: paper_inputs_C.py -> paper_numbers_C.json)
_PN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paper_numbers_C.json')))
G = {g: (tuple(_PN[g]['CG']), tuple(_PN[g]['hop'])) + v[2:] for g, v in G.items()}
add = lambda *c: (sum(x[0] for x in c), sum(x[1] for x in c))
mul = lambda k, c: (k * c[0], k * c[1])
c0 = lambda x: (x, 0)

def costs(g, d, Ns, Nt, Nf, ferm):
    CG, Ch, Ux, Ui, Utr, Uft, Uphi, Nc = G[g]
    gauge = add(mul(2, Uft), Uphi, mul(d - 1, add(mul(0.5, Utr), c0(3 * Ux), c0(3 * Ui))))
    stag = add(mul(2, CG), Ch); ns = 2 * math.ceil(d / 2)
    link_f = stag if ferm == 'S' else add(mul(ns, stag), c0(8 * Nc * (math.floor((d - 1) / 2) + 1)))
    mass = mul(Nc * Nf * (1 if ferm == 'S' else ns), RZ)
    per_step = add(mul(d * Ns**d, add(gauge, mul(Nf, link_f))), mul(Ns**d, mass))
    return dict(gauge_link=gauge, fermion_link=link_f, mass_site=mass, step=per_step, total=mul(Nt, per_step))

if __name__ == '__main__':
    a = sys.argv[1:]; d, Ns, Nt = (int(x) for x in (a[0:3] or (3, 10, 50))); epsT = float(a[3]) if len(a) > 3 else 1e-8
    Nf = int(a[4]) if len(a) > 4 else 1
    out = {}
    print(f'd={d} Ns={Ns} Nt={Nt} eps_T={epsT:g} Nf={Nf}')
    print(f"{'G':5} {'F':2} {'N_R':>10} {'log2(1/eps)':>11} {'T total':>10} {'T/step/link':>12} {'gauge frac':>10}")
    for g in G:
        for F in 'SW':
            c = costs(g, d, Ns, Nt, Nf, F); NR = c['total'][1] / RZ[1]; L = math.log2(NR / epsT)
            ev = lambda x: x[0] + x[1] * L
            T = ev(c['total']); gfrac = Nt * d * Ns**d * ev(c['gauge_link']) / T
            out[f'{g}-{F}'] = dict(N_R=NR, L=L, eps=epsT / NR, T=T, gauge_frac=gfrac,
                                   **{k: v for k, v in c.items()}, link_T=ev(c['gauge_link']) + Nf * ev(c['fermion_link']))
            print(f"{g:5} {F:2} {NR:10.3e} {L:11.2f} {T:10.3e} {out[f'{g}-{F}']['link_T']:12.4g} {gfrac:10.2f}")
    json.dump(dict(params=dict(d=d, Ns=Ns, Nt=Nt, epsT=epsT, Nf=Nf), res=out),
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fiducial.json'), 'w'), indent=1)
    NAME = dict(Q8=r'$\mathbb{Q}_8$', BT=r'$\mathbb{BT}$', BO=r'$\mathbb{BO}$', D27=r'$\Delta(27)$', D54=r'$\Delta(54)$',
                S108=r'$\Sigma(36\times3)$', S216=r'$\Sigma(72\times3)$', S648=r'$\Sigma(216\times3)$')
    def sci(x, p=2):
        m, e = f'{x:.{p - 1}e}'.split('e'); return f'${m}\\times10^{{{int(e)}}}$'
    if '--tex' in os.environ.get('FIDUCIAL_OUT', '--tex'):
        L = [r'\begin{table*}',
             r"\caption{Fiducial T-gate costs of the Kogut-Susskind Hamiltonian with $N_f=%d$ flavor of staggered or Wilson fermions in $d=%d$ on a $%d^%d$ lattice with $N_t=%d$ Trotter steps and total synthesis error $\varepsilon_T=10^{%d}$, split evenly over the $N_R$ rotations, so that each rotation is synthesized to $\varepsilon=\varepsilon_T/N_R$. ``Per link'' is the cost of one link (gauge and fermion) per Trotter step.}"
             % (Nf, d, Ns, d, Nt, round(math.log10(epsT))),
             r'\label{tab:fiducial}',
             r'\begin{tabular}{c|cccc|cccc}', r'\hline\hline',
             r' & \multicolumn{4}{c|}{Staggered} & \multicolumn{4}{c}{Wilson}\\',
             r'$\mathbb{G}$ & $N_R$ & $\log_2(1/\varepsilon)$ & Per link & Total & $N_R$ & $\log_2(1/\varepsilon)$ & Per link & Total\\\hline']
        for g in G:
            cells = []
            for F in 'SW':
                r = out[f'{g}-{F}']; cells += [sci(r['N_R']), f"{r['L']:.1f}", sci(r['link_T']), sci(r['T'])]
            L.append(NAME[g] + ' & ' + ' & '.join(cells) + r'\\' + (r'\hline' if g == 'BO' else ''))
        L += [r'\hline\hline', r'\end{tabular}', r'\end{table*}']
        dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../paper/publication_draft/table_fiducial.tex')
        open(dst, 'w').write('\n'.join(L) + '\n')
