# Lane 1 — internal geometry + gauge — SPEC (written before runs, 2026-12-14)

Status labels: the algebra audit and the corrected CP2xS2xS1 solve are
tested against the *prior frozen* FORCES-003 bars (couplings within 5%
at M_Z after running, M_c > 10 TeV, M_D/M_c in [0.1,10]; prereg
2026-11-26). Everything else (flux register, warp bins, sensitivity,
near-Einstein diagnostic) is EXPLORATORY screening, never retro-frozen.
No lane is adopted as David's decision. Originals/failures preserved;
a correction, if confirmed, is appended, never a rewrite.

## Census-challenge (before spec, per AGENTS.md 2026-11-24)
Families NOT in the GAUGEC-001 pure screen, and disposition here:
homogeneous/coset (in screen); Ricci-flat CY/G2 (Bochner kills
continuous isometry — dead for gauge-from-isometry); spin-c/flux-twisted
(candidate B); orbifold/interval/brane (C, D); warped RS (A/C);
magnetized tori + brane stacks (gauge from brane action the monograph
does not contain — D-class departure, not fitted with free tensions);
clockwork/deconstruction (discrete site chain, no K metric — out of
scope, named); spectral triples/noncommutative (replaces geometric
identity, needs David's ruling per lane sheet — out); F-theory (replaces
gauge mechanism — out, same ruling); lattice/TDA/numerical-analysis
families (tools for a specified K, not a K — out); split-fermion overlaps
(matter lane). Cross-field check done; A–D below are the constructible
monograph-adjacent remainder.

## Algebra audit to be tested (found by reading, not yet run)
FORCES-003 script states M_Pl^2 = V_K M_D^9 but codes
M_D = (V_K M_Pl^2)^(1/9); states alpha_i ~ kappa_i/R_i^2 with kappa the
Killing-norm average; and uses only coupling *ratios*, closing gravity
by imposing M_D = M_c. Claims to verify dimensionally and by reduction:
1. M_D^9 = M_Pl^2 / V_K (code has V_K inverted; (V_K M_Pl^2) is not
   GeV^9).
2. Tree KK reduction, ds^2 = e^{2A}g4 + h_ab(dy^a + A^I xi_I^a)(...),
   EH prefactor M_Pl^2/(16 pi) (prior convention M_Pl = 1.22e19 GeV,
   M_Pl^2 = M_D^9 W V_K, W = <e^{2A}>_K): the F^2 term carries
   e^{4A} (sqrt G) x e^{-4A} (two inverse 4D metrics) = e^0, so
   g_i^2 = 16 pi W / (M_Pl^2 kappa_i R_i^2), i.e.
   alpha_i = 4W/(M_Pl^2 kappa_i R_i^2) — kappa in the *denominator*
   (larger Killing norm = larger kinetic term = smaller coupling).
   This absolute relation, missing before, fixes the radii; M_D is
   then derived, not imposed.
3. Nonconstant warp preserving SU(3)xSO(3)xU(1) on CP2xS2xS1 is
   impossible: the action is transitive on every factor, so an
   invariant A(y) is constant. Warp requires breaking a factor (C).

## Construction and frozen inputs
K_A = CP2 x S2 x S1 (D=11), radii a,b,c; unit volumes pi^2/2, 4pi, 2pi
=> V_K = 4 pi^4 a^4 b^2 c. kappa = (1, 2/3, 1/8) for (U1,SU2,SU3) as
computed in FORCES-003 (U1 charge normalization = stated assumption,
sensitivity scanned). 1-loop SM running, alpha^-1(M_Z) = (59.0, 29.57,
8.47), b = (41/10, -19/6, -7), M_Z = 91.19 GeV. M_c := 1/a.
Self-consistency: alpha_3^run(M_c) = 4W M_c^2/(kappa_3 M_Pl^2);
b, c from alpha_2, alpha_1 at M_c. 3 radii / 3 couplings: a pass is
CAPACITY, not prediction (moduli stabilization is what would predict).

Candidates:
- A: corrected unwarped CP2xS2xS1 (W=1) + formal volume/warp algebra:
  (i) volume factor the *prior code* would need to move 472.3 GeV to
  10 TeV at fixed ratios; (ii) corrected scaling of M_c, M_D with W.
- B: spin-c flux on CP2xS2 (x S1): line bundle O(m) x O(n) over the
  canonical spin-c structure; 6D Dolbeault/spin-c index
  ((m+1)(m+2)/2)(n+1). Record index AND representation content
  (index 3 != 3 generations if the 3 is one SU(3) fundamental).
  S1 factor: odd internal dim, no 4D chiral index. Flux does not
  change tree gauge kinetics at fixed radii.
- C: CP2 x S2 x (S1/Z2 interval, length L=a, stated), warp
  A = -k|z|, W = (1-e^{-2kL})/(2kL), kL in {0,1,5,11.55}. Preserves
  SU(3)xSO(3); U(1) isometry lost. Brane U(1) would be a departure
  from the monograph claim (gauge = isometry, §9.4) — flagged, not used.
- D: T^6/Z3 (and magnetized-torus/brane class): no continuous
  isometry => no geometric gauge group; brane gauge = departure +
  free tensions. Screened structurally, not numerically fitted.

## Predicates / metric / threshold / null / fail / boundary / stop
- Prior frozen bars: M_c > 1e4 GeV; M_D/M_c in [0.1,10]; inverse
  couplings at M_Z within 5% (fitted mode is exact by construction —
  reported as capacity; equal-radii and prior-ratios modes are the
  non-trivial coupling tests).
- Construction diagnostics (separate from prior bars): R_i M_D > 1
  (classical control), lightest nominal KK 1/R_max > 10 TeV, first
  KK mode masses vs M_D, Ricci eigenvalues 6/a^2 (CP2), 1/b^2 (S2),
  0 (S1, Minkowski 4D) — Einstein+Lambda alone cannot support
  unequal eigenvalues; flux/Lovelock/scalar must.
- Null/control: reproduce prior code's 472.3 GeV closing point with
  its own (inverted) formula and ratios; dimensional check of both
  M_D formulas; kappa=1 equal-radii sanity. Qudit register search
  must match classical enumeration exactly (same survivor set).
- Fail: any candidate missing a gauge factor, chiral index, or a
  frozen bar is killed as stated; no tuning around.
- Boundary: tree-level EH only (Lovelock alpha_GB unspecified — its
  correction is O(alpha_GB/R^2) and uncontrolled if R ~ 1/M_D);
  1-loop SM running extrapolated; schematic thresholds; U(1)
  normalization assumed; no background solution claimed.
- Stop: one lightweight python run, seconds scale; no iteration
  beyond this spec without a new spec.

## Qudit register (classical simulation only)
Existing ~/workspace/hdqa/athena_hdqa/core/qudit.py (Qudit, shift/
phase). Registers: candidate d=4 (A,B,C,D), flux m d=9 (-4..4),
flux n d=9 (-4..4), warp log10 W d=5 (-4,-2,0,2,4), radii mode d=3
(fitted, equal, prior FORCES-003 ratios). Basis states stepped with
the shift operator; predicates evaluated classically per basis index;
identical classical enumeration as baseline. No quantum, speedup, or
evidence-by-qudit claim: it is an explicit multi-state encoding of a
discrete search whose evaluation is classical. Seed: none
(deterministic); dimension/count/params logged in qudit_register.json.
