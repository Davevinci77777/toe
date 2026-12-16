# Lane 1 — internal geometry + gauge — REPORT (2026-12-14)

## Headline
The 472.3 GeV wall does not stand: it came from two algebra inversions
plus a missing absolute coupling relation in FORCES-003, not from the
geometry. Corrected tree-level KK reduction of the same CP2xS2xS1
passes all three prior frozen FORCES-003 bars — as **capacity**
(3 radii fitted to 3 couplings), not prediction, and not a validated
construction: no background solution, no chirality, and two radii are
below the fundamental length. Row grades: internal geometry stays
**NOT ESTABLISHED**; gauge emergence stays **PARTIAL**, materially
stronger (specific-construction FAIL withdrawn, replaced by schematic
capacity pass). No lane adopted as David's decision. Originals
preserved; this is an appended correction.

## Execution
SPEC.md (with census-challenge) written before runs. One python run,
exit 0, empty stderr, 0.02 s compute / 0.42 s wall; YM Stage 2b
untouched. First execution had two bugs, preserved in
`run_initial_bracket_bug.log`: W=1e-4 solve hit the bisection bracket
(fixed to 1e22 GeV), interval candidate printed the S1 radius instead
of L=a. Null control reproduced the prior code exactly: M_c = 472.255
GeV, b/a = 3.9670, c/b = 1.6907, c/a = 6.7069.

## Mathematics
1. **Volume inversion.** Prereg/script state M_Pl^2 = V_K M_D^9; code
   computed M_D = (V_K M_Pl^2)^(1/9). V_K M_Pl^2 has units GeV^-5, not
   GeV^9. Correct: M_D^9 = M_Pl^2/V_K.
2. **Killing-norm inversion.** alpha_i ~ kappa_i/R_i^2 was assumed.
   Reduction gives the opposite: larger Killing norm = larger gauge
   kinetic term = smaller coupling.
3. **Missing absolute relation.** Prior run used only ratios and
   imposed M_D = M_c. With ds^2 = e^{2A}g4 + h(dy + A^I xi_I)^2, EH
   prefactor M_Pl^2/(16pi), W = <e^{2A}>: the F^2 term is warp-unweighted
   (e^{4A} from sqrt G, e^{-4A} from inverse metrics), so
   **alpha_i = 4W/(M_Pl^2 kappa_i R_i^2)**, M_D^9 = M_Pl^2/(W V_K),
   V_K = 4pi^4 a^4 b^2 c, kappa = (1, 2/3, 1/8). Radii are fixed by the
   couplings; M_D is derived. (U(1) charge normalization assumed;
   kappa_1 in {3/5,1,5/3} moves M_D/M_c only 1.560–1.651.)
4. **Warp pricing (task question).** In the prior code's algebra,
   M_c ~ W^{1/16} at fixed ratios, so 472.3 GeV -> 10 TeV would need a
   volume factor **1.63e21**. In corrected algebra no warp is needed
   for scale, and warp cannot buy control: at fixed couplings
   M_c ~ W^{-1/2}, M_D ~ W^{-1/2}, so **M_D/M_c is W-invariant**
   (scan with running: 1.558–1.650 for W = 1e4..1e-4). Moreover a
   nonconstant warp preserving SU(3)xSO(3)xU(1) on CP2xS2xS1 is
   impossible — each factor's isometry is transitive, so invariant
   A(y) is constant. Gauge-preserving warped CP2xS2xS1: **dead**.

### A. Corrected unwarped CP2xS2xS1 (W=1)
M_c = 1/a = **3.103e17 GeV**; 1/b = 7.219e17; 1/c = 1.021e18 GeV;
b/a = 0.4298, c/a = 0.3038, c/b = 0.7068; M_D = 4.980e17 GeV,
**M_D/M_c = 1.605**; alpha^-1(M_c) = (35.66, 47.59, 48.31); inverse
couplings at M_Z exact by construction. Frozen bars: M_c > 10 TeV
PASS, M_D/M_c in [0.1,10] PASS, couplings within 5% PASS (capacity).
Non-trivial modes fail couplings hard: equal radii +595%/+710%
(alpha_1^-1/alpha_2^-1 error at M_Z), prior ratios +29407%/+13552% —
the radii ratios carry all the information; stabilization must
produce 0.4298/0.3038 or this predicts nothing.
Control diagnostics FAIL: R_i M_D = (1.605, 0.690, 0.488); first
schematic KK masses ~1.02–1.07e18 GeV, above M_D. No parametric
separation; Lovelock correction O(alpha_GB/R^2) uncontrolled;
thresholds not computable in this EFT. Ricci eigenvalues: CP2
6/a^2 = 5.78e35, S2 1/b^2 = 5.21e35 (ratio 1.108, near-Einstein
diagnostic only), S1 and Minkowski-4D zero — Einstein+Lambda alone
cannot support it. With EH+Gauss-Bonnet+Lambda+constant scalar, c
drops out of the curvature equations entirely: the S1 modulus (hence
alpha_1) is classically unfixed without flux/winding/boundary data.

### B. Spin-c flux CP2xS2 (x S1)
O(m)xO(n), canonical spin-c: 6D index ((m+1)(m+2)/2)(n+1). |index|=3
at 8 (m,n) in [-4,4]^2, but m=1,n=0 is **one** SU(3) antifundamental
(H0(CP2,O(1)) = C^3*), m=0,n=2 a singlet x triplet: index 3 is not 3
generations; one line bundle = one irrep, multiplicity 1. xS1 is
odd-dimensional: no 4D chiral index. Flux does not change tree gauge
kinetics at fixed radii. **Dead for joint gauge+chirality as stated**;
flux remains a stabilization ingredient, not a generation counter.

### C. RS interval CP2xS2x(S1/Z2), L=a
Warp legal here, SU(3)xSO(3) kept, **U(1) lost**. kL = 0/1/5/11.55:
M_c = 3.10e17 / 4.70e17 / 9.69e17 / 1.465e18 GeV, M_D/M_c = 1.725–1.735
(warp moves scale, not separation, as derived). Brane U(1) would
depart from the monograph's gauge=isometry claim (§9.4). **Joint FAIL.**

### D. T^6/Z3, magnetized tori/brane stacks
No continuous isometry => no gauge group from the monograph mechanism.
Brane gauge adds an action and free tensions the monograph does not
contain; free tensions fit anything, so no fit reported. **Departure;
needs David's explicit ruling, not a lane pick.**

### Qudit register
Classical simulation only (existing hdqa Qudit/shift/phase; shift-stepped
basis states, predicates evaluated classically). Registers: candidate
d=4, m d=9, n d=9, log10W d=5, radii mode d=3; 4,860 tuples,
deterministic, no seed; classical enumeration baseline matches exactly.
Gauge-bar survivors 82 (A fitted + all 81 B flux labels at fitted radii —
flux is gauge-inert, so this is one geometry, not 82); **joint
gauge + 3-generation chiral survivors: 0**. No quantum/speedup/
evidence-by-qudit claim. Detail: qudit_register.json.

## Theory
Most promising: corrected A as the gauge-capacity point, because it is
the monograph's own mechanism, needs no warp/brane departure, and lands
where KK gauge theory should (near Planck, not collider scale — the
472 GeV point was the anomaly). It is not a solve: radii fitted,
background unsolved, b,c sub-fundamental, chirality absent, hypercharge
normalization assumed, covers (SO(3) vs SU(2)) unresolved.

Exact remaining wall, with fix: **one background solution that fixes
a,b,c.** Fix, in order: (1) write the D=11 field equations for
Minkowski4 x CP2(a) x S2(b) x S1(c) with the monograph's actual terms
(Lambda_D, alpha_GB, Phi) plus the minimal flux that can fix c (e.g. a
form field with S1 leg / Scherk-Schwarz), unknowns vs the 4 independent
equations (4D, CP2, S2, S1) counted before solving; (2) test whether
any solution gives b/a = 0.4298, c/a = 0.3038 (or couplings within 5%)
without fitting radii; (3) only then spectrum/chirality — which likely
forces leaving odd-dimensional K or adding boundary/domain-wall data,
David's call.

Relay-ready problem: "D=11, K=CP2(a)xS2(b)xS1(c), tree KK gives
alpha_i=4/(M_Pl^2 kappa_i R_i^2), kappa=(1,2/3,1/8), fitted
b/a=0.4298, c/a=0.3038, M_c=3.10e17 GeV, M_D/M_c=1.605, R_i M_D=
(1.61,0.69,0.49). Ricci eigenvalues (5.78e35, 5.21e35, 0, 0) GeV^2.
Find the minimal EH+Gauss-Bonnet+Lambda+flux background solving all
four factor equations, fixing c, and state whether the fitted ratios
are output or input; address control at R M_D < 1 and 4D chirality
for odd-dimensional K. No brane gauge origin unless flagged."

## Files and hashes (SHA-256)
- SPEC.md c160ac3d8e7ef8c9bc3d65fd4e37d5ca9d1b890f412e127ce86e8fb64fa42639
- lane1_run.py 92706228ba3fe2f5e09a4ab1e0554704a585326d4ca9469e8cdf2da3bccfe571
- results.json e9d7e4733a9baf3c8a21e01589bae98e8711f61c5ea9135b5d0ba5edd3c6781c
- qudit_register.json 9507fe492ed2ed155845739fc25eda984d6ed0cd0bc7f82e01c0bdff921e9d44
- run.log b2c67bbe2acfce851d6a3d4bad167fd4a0227344bc1d9224dfbbbaabcf271c31
- run_initial_bracket_bug.log a6948b962213faf4618ccb231e785aeb6b41744b0554278e911bcb48465950b3
