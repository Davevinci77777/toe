# Lane 3 — Stability (2026-12-14)

**Grade: row still NOT ESTABLISHED. Two routes killed outright, one toy stabilization
shown possible at the price of two tunings, no fake solve.**

## Execution
`lane3_stability.py` exit 0, empty stderr, ~1-2 s, lightweight (YM untouched).
Spec frozen first (`SPEC.md`, census-challenge included). One correction during the
lane, preserved here: first sensitivity pass used a grid global argmin and read the
+10% cases as boundary minima; analytic extrema show a local (metastable) minimum
still exists in the single-parameter +10% cases. Code fixed, rerun.

## Mathematics
- **Scalar KK (unit size, first levels):** S1 0,1,4,9,16,25,36,49; T2 0,1,2,4,5,8,9,10;
  S2 l(l+1)=0,2,6,12,20,30,42,56; CP2 4k(k+2)=0,12,32,60,96,140,192,252, deg (k+1)^3.
  All m_n^2>=0 — but a compact Riemannian Laplacian is PSD by theorem, so this pass
  was guaranteed and is **not evidence**. The real tachyon risk (Lichnerowicz operator
  on internal metric fluctuations, mixing under GB) was not run: no background.
- **Moduli, no potential:** S1 Hessian [0]; T2 [0,0,0] (2 radii + angle). Decisively
  NOT stabilized. S2/CP2 Einstein-Hilbert only: U=-R_K e^{-(d+2)sigma}, monotonic,
  no stationary point, collapse direction.
- **EH + Lambda_D>0, positive-curvature K: DEAD, generally.** Only extremum has
  U''=-2 d c e^{-d sigma} < 0 (SymPy, c=2Lambda_D) — always a maximum, any d.
- **Explicit toy that works:** CP2 volume (d=4, R_K=24) + internal 2-form flux
  (Kahler form) + Lambda_D. Solving U(0)=U'(0)=0 gives c=f=12 (two tunings, declared);
  U''(0)=96, kinetic K=12, canonical m^2=8, m=2.828 (reference units); barrier
  maximum at sigma=0.3466, U=0.75. Sensitivity: +10% c alone → metastable dS local
  min U=1.061; +10% f alone → U=0.797; -10% → AdS U=-1.311 / -1.798; **+10% both →
  no extremum at all**. Minkowski is a tuned point, not a prediction. Flux
  quantization/normalization, shape backreaction, GB contribution unchecked.
  Flux stabilization is named in monograph §9.7 and T_AB is said to include flux;
  whole-file grep found no explicit form-field action/coefficient — this 2-form is
  this lane's choice, not an adoption.
- **RS Goldberger-Wise (ledger, not rerun):** k r_c=11.55, V''>0, Lambda_pi=425 GeV,
  m1=1.63 TeV; mechanism valid, hierarchy branch LHC-excluded, not the monograph's K.
- **GB ghost screen (known condition, source-flagged, not derived here):**
  maximally symmetric, kinetic coeff 1+2(D-3)(D-4) alpha_GB K > 0
  (Boulware-Deser 1985; Cai 2002). Thresholds alpha_GB K > -0.25 (D5), -0.0833 (D6),
  -0.0417 (D7), **-0.025 (D8)**, -0.00893 (D11). Flat: coefficient 1, GB invisible at
  linear order. §7.6 writes R+alpha_GB(GB) (that copy drops the minus before
  4R_AB R^AB); whole-file grep: alpha_GB only symbolic / →0 limit, no value or sign.
  M4 x K is not maximally symmetric, so this screen does **not** decide the monograph.
- **Quadratic scalar §2.6:** Z_Phi=1>0 as written; tachyon iff input m^2<0.
  Cross-lane catch: free-scalar zero mode m_0=m exactly, so r_s=1/m_0 is the input
  bulk mass, not geometry (m=0 → r_s infinite). §9.8's unspecified V(y) could shift
  m_0 if ever specified.
- **Qudit:** classical encoding only, d=8 mode register per candidate, diagonal phase
  unitary, probabilities unchanged, baseline match, Weyl residual 7.4e-16.
  No advantage; `qudit_register.json`.

## Theory
Stability cannot be earned candidate-by-candidate: scalar PSD is automatic, bare
candidates are unstabilized or runaway, EH+Lambda is dead, and the one working toy
needs a flux sector made explicit plus two tunings and still ignores shape modes,
GB, and quantization. Lovelock second-order equations remain necessary, not sufficient.

**Exact wall:** no explicit background (K, metric/warp, flux integers, alpha_GB value,
Lambda_D, BCs) exists to perturb; every decisive operator (Lichnerowicz, mixed
scalar/vector/tensor quadratic action) is undefined until it does.

**Relay problem (for ChatGPT/Copilot):** "Given D=8, R+alpha_GB GB, M4 x CP2 with
2-form flux n*J and Lambda_D: (1) does flux quantization permit the tuned
c=f=12 (unit FS, R_K=24) point or only discrete neighbours, and what U_min do they
give? (2) compute the Lichnerowicz spectrum sign on CP2 and the GB correction to the
volume-modulus Hessian; state alpha_GB range with Z>0 for all modes. Show derivations,
not assertions."

Files: SPEC.md, lane3_stability.py, run.log, run.err, results.json,
qudit_register.json, hashes.txt. Nothing pushed.
