# Lane 7 — Predictions / action consistency — FROZEN SPEC (written before runs)
2026-12-14. Parallel TOE attack, lane 7 of 7. Proposal/audit only:
nothing here is David's decision, originals are preserved, no push/outbound.

## Sources read before freezing
- `TOE_VALIDATION_2026-12-14.md` (action variants, Yukawa joint, FORCES-003
  472.3 GeV vs frozen M_c > 10 TeV, SPARC r_s fit bounds 0.5–100 kpc).
- Monograph `27bca241...e964.md` (6,862 lines), grepped/read at the action,
  scalar, slip, GW, short-distance and coupling sections (line refs in REPORT).
- Qudit module `~/workspace/hdqa/athena_hdqa/core/qudit.py`.
- Named bounds verified by browser.search this session (not memory alone):
  Cassini gamma-1 = (2.1 ± 2.3)e-5 (Bertotti, Iess, Tortora 2003;
  https://pubmed.ncbi.nlm.nih.gov/14508481/);
  GW170817/GRB 170817A speed of gravity between -3e-15 and +7e-16 of c
  (https://dcc.ligo.org/P1700308/public), source distance about 40 Mpc;
  MICROSCOPE Eotvos eta(Ti,Pt) = [-1.5 ± 2.3(stat) ± 1.5(syst)]e-15;
  Eot-Wash short-range inverse-square tests reach a tens-of-micrometres
  scale (|alpha|=1 down to lambda = 56 micrometres in the older summary
  found; used here ONLY as an approximate scale, never as a decisive limit).

## Census-challenge (which families are NOT the obvious one?)
Before freezing, the bound census was challenged across fields, because the
obvious "torsion balance kills a fifth force" can be the wrong instrument
at the wrong range:
1. Solar-system PPN (Cassini gamma) — right instrument for an unscreened
   long-range scalar; a kpc-range force is locally almost a rescaling of G,
   so inverse-square *shape* tests are weak and light-deflection/delay is strong.
2. Equivalence principle (MICROSCOPE/torsion EP) — only bites a
   composition-dependent coupling; a universal conformal coupling preserves
   weak EP for test bodies, so EP must NOT be used to kill that branch.
3. Laboratory short-distance ISL (Eot-Wash) — bites ranges near tens of
   micrometres; check both the kpc scalar and the 472 GeV KK length against
   it, expecting it may constrain neither.
4. Lensing / gravitational slip — the scalar-tensor branch makes a definite
   slip prediction; cosmological (Mpc) slip bounds must NOT be applied to a
   kpc-range exponential, only galaxy-scale lensing vs dynamics is relevant.
5. Gravitational waves — speed (zero mode), dispersion (massive modes),
   leakage (compact vs noncompact K), extra polarizations; Gauss-Bonnet
   reduction could shift c_T on a background that is not specified.
6. Collider / KK scale — the held frozen bar is M_c > 10 TeV; no generic
   "LHC excludes everything below X" claim will be asserted (model-dependent).
7. EFT / compactification consistency — one K must supply both the galactic
   mode m_0 = 1/r_s and the KK/gauge scale; compute the hierarchy.
8. Escape families, named so a kill is not overclaimed: screening
   (chameleon/symmetron/Vainshtein), dark-sector-only coupling, free
   (unsourced) scalar, distributed/nonlocal source, vector or tensor extra
   modes, warped near-zero mode. Numbers only where a candidate is explicit;
   the rest are graded UNPOSED/undefined, not killed and not saved.

## Part 1 — Action (no run; text audit)
Enumerate every S_TOE term list in the monograph with line refs (6/4/5-term),
plus S_Q mentions, the explicit S_Phi integral, L_int, and the Gauss-Bonnet
sign variants. Propose ONE consistent term list in which S_KK is a reduction
map, not an additive term (no double counting), and S_Q is a quantization
procedure unless/until a functional is written. Mark every required-but-
unspecified slot. Proposal only.

## Part 2 — Numbers, explicit bounded candidates ONLY
No number is assigned to "the theory" in general. Candidates:

- C0 FREE SCALAR: S_Phi as written, beta = 0. Prediction: no fifth force,
  no sourced galactic profile. Graded by construction, no fit.
- C1 UNSCREENED UNIVERSAL SCALAR-TENSOR (the testable reading of
  L_int = (beta/M_*) Phi T, conformal/universal idealization):
  V(r) = -(GM/r)(1 + alpha e^{-r/r_s}), alpha >= 0 dimensionless fifth-force
  strength at r << r_s, point/distributed source treated at point-source
  order (stated limitation).
  Grid (bounded, from the held SPARC fit bounds): r_s in {0.5,1,3,10,30,100} kpc;
  required extra-to-baryonic acceleration f in {0.1, 1, 2, 5}
  (f = 0.1 included so the verdict does not depend on the exact galactic
  discrepancy: even a 10% effect is tested).
  Formulas, fixed now:
  * extra/Newtonian acceleration = alpha e^{-x}(1+x), x = r/r_s;
    hence alpha >= f anywhere (best case, x=0) and alpha(r_s) = f e/2.
  * PPN/slip convention: Phi = Phi_N(1 + alpha e^{-x}),
    Psi = Phi_N(1 - alpha e^{-x}), eta = Psi/Phi, lensing (Phi+Psi)/2 = Phi_N
    at leading order; locally gamma - 1 = -2 alpha/(1+alpha).
  * LANE BAR, deliberately generous, not a quoted experimental limit:
    alpha_max = 1e-4 (Cassini's central/1-sigma values imply a far tighter
    allowance for a negative gamma-1; the loose bar makes any kill robust
    to convention factors of order unity).
  * FAIL CONDITION: alpha_required_best_case > alpha_max for a given f
    kills C1 at that f, for every r_s in the grid (r_s enters m_0 and the
    local shape deviation, not the alpha requirement).
  * Also compute: m_0 c^2 = hbar c / r_s; local ISL shape deviation
    |e^{-x}(1+x)-1| at 1 AU and at 50 micrometres; eta at r = r_s.
- C2 LITERAL TRACE COUPLING: L_int = (beta/M_*) Phi T^mu_mu read literally.
  Not exactly universal (binding/EM trace), so EP-vulnerable in principle.
  No composition factor is derived in this lane, so NO EP number and NO
  verdict from MICROSCOPE; recorded as a wall, with C1 as its universal limit.
- C3 SCREENED / DARK-ONLY / NONLOCAL-DISTRIBUTED: not in the monograph as
  written (quadratic potential, no screening mechanism). No numbers, UNPOSED.
- C4 SATURATING PROFILE v_c^2 += V_inf^2 (1-e^{-r/r_s}): phenomenological;
  per the validation it does not follow from the Yukawa potential, and it
  defines no Psi, so slip/alpha are UNDEFINED for C4. No invented numbers.
- C5 KK AT THE FORCES-003 POINT: M_c = 472.3 GeV vs frozen bar > 10 TeV.
  Compute ratio, order-of-magnitude length hbar c/(M_c c^2) (eigenvalue
  factors of a real K not included, stated), mode frequency, and the
  hierarchy M_c/m_0 for each r_s. FAIL CONDITION: M_c <= 10 TeV fails the
  held frozen bar (already the FORCES-003 result; this lane adds the
  length/frequency/hierarchy consequences, and does not re-litigate kappa).
- C6 GW, MINIMAL COMPACT REDUCTION: M_4 x K, K compact, no background
  Gauss-Bonnet shift computed. Tensor zero mode c_T = c and mu_leak = 0 by
  construction (normalizable zero mode); massive-mode dispersion
  v_g/c = sqrt(1 - (m c^2/(h f))^2) evaluated at f = 100 Hz for m_0(r_s)
  as a magnitude only (scalar/extra-mode amplitude unspecified, so the
  GW170817 tensor bound is not claimed as a test of that mode); KK mode
  frequency vs 100 Hz (kinematic closure). Phenomenological mu_leak:
  illustrative mu for 1% and 10% amplitude loss over 40 Mpc, flagged
  illustrative, NOT an experimental bound and NOT a verdict.
  Gauss-Bonnet c_T shift: undefined without alpha_GB + background — wall.

## Qudits (classical register encoding + baseline)
Use the held `qudit.py` Qudit/shift/phase/is_unitary/weyl_residual.
Register: d = 24 cells = 6 r_s x 4 f (C1 grid), uniform amplitudes,
diagonal unitary phases theta = pi * log10(alpha(r_s)/alpha_max)/6
(range checked in code; assert no clipping). Verify: normalization,
unitarity of the diagonal operator, Weyl residual at d = 24, phase
round-trip decode vs the classical table (max error), probabilities
unchanged. Baseline = the plain classical table; the register is
bookkeeping/encoding integrity only — classical simulation, no quantum
hardware, no speedup, no physical evidence claimed from it.

## Reporting rules
Execution / Mathematics / Theory separate. Kill only what the bounds kill,
branch by branch. Knowledge/approximate items flagged. Exact wall + a
relay-ready problem statement for the other AIs. Lightweight only
(YM Stage 2b running, low RAM): pure arithmetic, one small script.
