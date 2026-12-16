# Lane 4 — Galactic bridge: frozen spec (2026-12-14, before any run in this lane)

David's direction: all points at once, load qudits, decisive, kill dead routes, no fake solve.
Parent context: TOE_VALIDATION_2026-12-14.md found the joint — monograph Part VI (§6.2)
V_D(r) = -GM/r - alpha e^{-r/r_s}/r has velocity correction -> 0, while §6.3
v_c^2 = GM_vis(r)/r + V_inf^2 (1 - e^{-r/r_s}) has correction -> V_inf^2. r_s = 1/m_0,
lowest KK mode of (Box_D - m^2) Phi = 0. Falsification matrix (§8.10): Galactic Dynamics
requires "Universal (r_s) prediction"; failure condition "Galaxy-by-galaxy tuning".

## Census-challenge (before freezing; which families are NOT in the monograph's canon?)

Monograph canon: linear massive KK scalar (Yukawa), saturating profile asserted.
Challenged census, each to be graded construct-or-kill in the report:
1. Linear massive scalar, finite distributed source (incl. KK tower, Proca vector — same Green's function class).
2. Linear massless scalar, finite source.
3. Continuum KK / noncompact extra dimension / DGP-type crossover (spectral measure near m=0).
4. Scalar's own stress-energy gravitating: static canonical scalar halo, rho_Phi ~ 1/r^2, engineered V(Phi).
5. Time-dependent / ultralight scalar condensate halo (dark matter in substance).
6. Nonlinear potential fifth force (exponential V(Phi); chameleon/symmetron class).
7. Nonlinear kinetic scalar (AQUAL/MOND class; k-mouflage class).
8. Nonlocal IR gravity (Deser–Woodard / Maggiore–Mancarella class).
9. Higher-curvature (Lovelock/Gauss–Bonnet) corrections.
10. GR + halo density profile (Burkert/isothermal comparator; explicit metric branch).
11. Boundary-condition / infinite-mass source (log potential imposed, rho ~ 1/r^2 by hand).
12. Modified inertia (named, not constructible here; no field equations in hand).

## Part A — mathematics (sympy + rigorous argument, no data)

A1. Finite total source, linear massive scalar: exterior asymptotics of v^2 correction.
A2. Finite total source, linear massless scalar: same.
A3. What saturating v^2 requires: M_eff(<r), rho_eff(r) for orig and squared forms; limits r->0, r->inf.
A4. Static canonical scalar halo: test whether any V(Phi) supports rho_Phi ~ c/r^2, c>0
    (flat-space/Newtonian scalar equation; scope stated). Prove or construct.
A5. Explicit sourced construction(s) that DO saturate, with field equations, exact solution
    verified symbolically, and departure from monograph flagged. Candidates frozen now:
    (i) nonlinear-kinetic AQUAL, simple interpolating function mu(x)=x/(1+x), spherical exact;
    (ii) exponential-potential scalar fifth force, exact log solution.
A6. Lensing/slip: number ONLY where metric potentials are explicit; otherwise wall stated.

## Part B — SPARC test (frozen protocol; reuse v0.5 holdout exactly)

Data/protocol identical to dv_pilot_v05_holdout.py: SPARC table1/table2, Qual 1-2, Type<5,
>=6 points, eV>0, v_bar^2 = sign(Vg)Vg^2 + Ups Vd^2 (no separate bulge, as v0.5), scipy
least_squares, multi-start. Honesty note frozen now: these 44 galaxies were the v0.5 holdout
and their v0.5 medians are already known, so this is a frozen-spec retest with new models,
NOT a fresh untouched holdout. No model below is tuned on them except the explicitly
labeled global-parameter profile fits.

Models (k = free params per galaxy; global params listed):
- null: baryons only, Ups. k=1.
- yukawa: ACTUAL monograph §6.2 form, point/enclosed proxy (SPARC gives components, not
  densities, so no convolution is possible from these tables; proxy labeled):
  v^2 = v_bar^2 + max(v_bar^2,0) * alpha * (1+r/r_s) e^{-r/r_s}; alpha 0-30, r_s 0.5-100 kpc,
  Ups 0.1-2.0. k=3.
- orig: v_bar^2 + V_inf^2 (1-e^{-r/r_s}), V_inf 10-400, r_s 0.5-100, Ups. k=3. (v0.5 form)
- sq: v_bar^2 + V_inf^2 (1-e^{-(r/r_s)^2}). k=3. (v0.5 form)
- orig_universal_rs: orig with ONE global r_s for all galaxies, profiled over 41 log-spaced
  r_s in [0.5,100] kpc, selected by total chi2; per galaxy V_inf, Ups. k=2 + 1 global.
- mond_fixed: constructed AQUAL algebraic relation (exact spherical; disk application is the
  standard algebraic approximation, labeled): g_N = max(v_bar^2,0)/r,
  g = (g_N + sqrt(g_N^2 + 4 g_N a0))/2, v^2 = r g; a0 FIXED at 3700 (km/s)^2/kpc
  (=1.2e-10 m/s^2, literature value, not fitted here); Ups only. k=1.
- mond_global_a0 (secondary): a0 profiled over 25 log-spaced values in [500,15000]
  (km/s)^2/kpc by total chi2; Ups per galaxy. k=1 + 1 global.
- exp_universal_V: exponential-potential exact solution's prediction, v^2 = v_bar^2 + V_u^2
  with ONE universal V_u (grid 79 values, 10-400 km/s step 5, by total chi2); Ups. k=1 + 1 global.
- burk: Burkert comparator exactly as v0.5. k=3.

Metrics frozen: per-galaxy chi2/dof (dof = n - k_pergalaxy), median across galaxies,
total chi2, total points, total parameter count (incl. globals), AIC = total chi2 + 2 k_total
(Gaussian, stated errors), wins by per-galaxy chi2 among all models listed in results.

Bars frozen now (viability bar inherited from v0.5, not invented post hoc):
- B-YUK: yukawa median chi2/dof <= 3.0 ?
- B-UNI: orig_universal_rs median <= 3.0 ? (monograph's own universal-r_s row; also report
  degradation ratio vs per-galaxy orig, and per-galaxy r_s spread from orig fits)
- B-MOND: mond_fixed median <= 3.0 ?
- B-EXP: exp_universal_V median <= 3.0 ?
- B-AIC: constructed mond_fixed total AIC < yukawa total AIC ?
- CONTROL: null median >= 10x sq median (v0.5 control; if this fails, protocol is broken).
Failures reported as failures. No bar moves after runs. Exploratory anything-else labeled.

## Qudits (classical encoding only)

~/workspace/hdqa/athena_hdqa/core/qudit.py Qudit, d=8 model register
[null, yukawa, orig, sq, orig_universal_rs, mond_fixed, exp_universal_V, burk],
amplitudes sqrt(Akaike weights from total AIC), uniform baseline state, integrity checks
(unitarity/Weyl residual). Classical bookkeeping of evidence weights; no quantum-advantage
or quantum-physics claim. mond_global_a0 excluded from register (secondary).

## Boundaries

No push/outbound. YM running: lightweight only. Execution / Mathematics / Theory reported
separately. No lane result adopted as David's theory decision. "Solved" here means the
bridge question as graded, never a TOE claim.
