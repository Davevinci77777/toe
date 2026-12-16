# Lane 4 — Galactic bridge (2026-12-14)

## Grade first

**The bridge as written is KILLED, not merely missing. The galactic row stays PARTIAL
(empirical halo-like capacity), and the monograph's own universal-r_s requirement FAILED
its frozen bar.** No fake solve: two explicit constructions that do saturate exist below,
both are departures from the monograph, and both failed this SPARC protocol as run.

- Linear scalar/KK sector (monograph §6.1–6.2) → saturating profile (§6.3): **impossible**
  for a finite source with finite total coupling (theorem below, not a fit result).
- Static canonical scalar halo with engineered V(Phi): **impossible** in the Newtonian
  scalar equation (identity + contradiction below).
- Exponential-potential fifth force: exact flat solution, but one universal velocity for
  every galaxy — **failed SPARC** (median 15.09).
- Nonlinear-kinetic AQUAL/MOND: exact sourced flat solution, V_inf^4 = G M a0 — **failed
  this protocol** (median 8.66 at fixed literature a0), with a stated protocol bias.
- What actually fits (orig 2.16, squared 1.45) is, in GR language, a **halo density
  profile** with per-galaxy parameters. That is capacity, not a derivation.

## Execution

Spec frozen before runs (`SPEC.md`, SHA-256 in `SPEC.sha256`), census-challenge inside it.
`math_checks.py` exit 0, empty stderr, all residuals 0. `sparc_lane4.py`: first run
completed all fits then crashed serializing a numpy bool into the qudit JSON (preserved in
this note; fits unchanged); serialization-only fix, rerun exit 0, empty stderr, 54.8 s,
identical fit numbers. Protocol check: orig/sq/Burkert/null medians reproduced v0.5
exactly (2.16 / 1.45 / 2.88 / 58.42), control PASS. `diagnostic_exploratory.py` is
labeled exploratory and changed no verdict. Lightweight throughout; YM untouched; no push.

Honesty notes frozen in the spec: the 44 galaxies were the v0.5 holdout and their v0.5
medians were known, so this is a frozen-spec retest with new models, not a fresh untouched
holdout. The Yukawa test is a point/enclosed proxy (SPARC tables here give velocity
components, not densities, so no convolution is possible). The AQUAL disk application is
the standard algebraic approximation (exact only spherical).

## Mathematics

### 1. Linear routes cannot saturate (decisive)

Let the correction potential be any finite mixture of Yukawa kernels from a compact
finite source (support in |r'| <= R, finite total mass and finite total coupling measure
over mode masses m >= 0 — this covers one massive mode, massless mode, finite or infinite
KK tower, continuum KK, and Proca vector, all of which share this Green's function class):

  U(x) = - ∫ dmu(m) ∫ d^3r' rho(r') e^{-m|x-r'|} / |x-r'|

For d = |x-r'| >= r-R: |grad kernel| = e^{-md}(m/d + 1/d^2) <= (1 + 1/e)/d^2, uniformly
in m (since m e^{-md} <= 1/(e d)). Hence r|grad U| <= C r/(r-R)^2 -> 0. **No linear
finite-coupling sector gives v^2 -> const > 0.** Special cases verified in sympy: point
Yukawa correction alpha G M (r+r_s) e^{-r/r_s}/(r r_s) -> 0 (exponentially); massless
(1+alpha)GM/r -> 0; spectral kernel (1+x)e^{-x} <= 1. The scalar's own stress-energy does
not rescue it: massless exterior phi=Q/r gives rho_phi = Q^2/(2r^4), finite enclosed
energy, v^2 ~ 1/r; massive decays exponentially. Loopholes are exactly: infinite/IR-
divergent coupling measure (nonlocal class), infinite-mass source, or nonlinearity.
Extra dimensions as such make gravity fall faster, not slower; the saturating direction
never comes from the linear tower.

### 2. What saturation requires

v^2 = V_inf^2 (1-e^{-r/r_s}) means M_eff(<r) = r V_inf^2 (1-e^{-r/r_s})/G -> infinity
linearly, and rho_eff -> V_inf^2/(4 pi G r^2), with a 1/r cusp at the centre
(rho ~ V_inf^2/(2 pi G r r_s)). The squared variant has the same 1/r^2 tail but a finite
core, rho(0) = 3 V_inf^2/(4 pi G r_s^2). Both must be truncated in any physical halo;
neither is a finite-source field profile. (All sympy-verified.)

### 3. Static canonical scalar halo: no-go

Spherical static canonical scalar, flat-space equation laplacian phi = V'(phi),
rho = phi'^2/2 + V. Identity (sympy residual 0, arbitrary phi and V):

  d/dr [ r^2 (V - phi'^2/2) ] = 2 r rho

If r^2 rho -> c > 0, the left side grows like 2c ln r, but r^2(V-phi'^2/2) = r^2(rho-phi'^2)
<= r^2 rho -> c. Contradiction. Corollary: rho >= 0, r^2 rho bounded, and v^2 -> L > 0 is
also impossible (same identity, M(r)/r -> L/G forces log growth). Power-law illustration:
phi' = a r^{-q} gives rho = a^2 (q-1)/(q r^{2q}) — the 1/r^2 case q=1 has coefficient
exactly 0. Scope: Newtonian/flat-space scalar equation (metric corrections are
O(v^2/c^2) ~ 1e-6 here; no formal GR theorem is claimed). **No potential V(Phi) fixes a
static canonical scalar halo.** Time-dependent condensate is a different object (below).

### 4. Explicit construction A — nonlinear kinetic (AQUAL), departure flagged

  div[ mu(|grad Phi|/a0) grad Phi ] = 4 pi G rho_b,   mu(x) = x/(1+x)

Spherical finite source, exact: g^2/(g+a0) = g_N, so g = (g_N + sqrt(g_N^2+4 g_N a0))/2
(sympy residual 0). Point mass deep limit: v^2 -> sqrt(G M a0), i.e. **V_inf^4 = G M a0** —
flat, sourced by baryons alone, galaxy-to-galaxy variation predicted, no per-galaxy scale.
Departure: this is not (Box_D - m^2)Phi = 0; it needs a nonlinear kinetic function and a
new universal constant a0, neither derived from K, and r_s = 1/m_0 plays no role.

### 5. Explicit construction B — exponential potential fifth force, departure flagged

Canonical scalar, V(phi) = -V0 e^{-lambda phi/M_Pl}, matter coupling (beta/M_Pl) phi rho_m
(c=1). Exact solution phi = (2 M_Pl/lambda) ln(r/r0), r0^2 = 2 M_Pl^2/(lambda^2 V0):
laplacian phi = V'(phi) = 2 M_Pl/(lambda r^2), residual 0; v^2 correction =
(beta/M_Pl) r phi' = 2 beta/lambda = **one universal constant for every galaxy**;
rho_phi = 0 exactly, p_r = 4 M_Pl^2/(lambda^2 r^2). Also V is negative and unbounded
below (no stable vacuum), and a real source forces departures from the pure log near it.
Constructed, then killed by data below.

### 6. Rest of the census

Continuum KK: killed by §1 at finite coupling. Nonlocal IR: NOT killed (IR-divergent
kernel is the named loophole) but no explicit D-Vector kernel exists — unconstructed wall,
not a route in hand. Higher curvature: no explicit weak-field D-Vector solution in hand;
standard corrections are short-range/steeper — not earned, not theorem-killed in general.
Ultralight time-dependent condensate: can carry a 1/r^2 halo, but in substance that is
dark matter — profile and abundance come from initial conditions and structure formation,
not from §6.2, and it abandons "not an independent particle species". Imposed log
potential / infinite source: by hand. Modified inertia: unposed here.

### 7. Lensing

Explicit metric exists only for the GR + halo branch: Phi = Psi, slip eta = 1, asymptotic
singular-isothermal deflection alpha = 2 pi v_c^2/c^2 = 2.80e-6 rad = **0.577 arcsec at
v_c = 200 km/s** (conditional benchmark, not a D-Vector prediction). D-Vector and AQUAL
as posed here have no relativistic metric potentials, so **slip/deflection is a wall** —
no number claimed. Note construction B has rho_phi = 0 with nonzero pressure; its metric
is underived and lensing cannot be read off the rotation curve.

## Theory — SPARC, frozen bars (44 galaxies, 1341 points)

| model | median chi2/dof | total chi2 | k | AIC | wins |
|---|---:|---:|---:|---:|---:|
| null (baryons) | 58.42 | 352688 | 44 | 352776 | 0 |
| yukawa (actual §6.2 proxy) | 10.36 | 72746 | 132 | 73010 | 0 |
| orig per-galaxy | 2.16 | 7043 | 132 | 7307 | 11 |
| sq per-galaxy | 1.45 | 6166 | 132 | 6430 | 27 |
| orig universal r_s | 3.17 | 12486 | 89 | 12664 | 1 |
| mond_fixed a0=3700 | 8.66 | 113379 | 44 | 113467 | 0 |
| mond global a0 (secondary) | 7.20 | 112380 | 45 | 112470 | 0 |
| exp universal V | 15.09 | 92974 | 45 | 93064 | 0 |
| Burkert | 2.88 | 49441 | 132 | 49705 | 5 |

Bars: B-YUK FAIL, B-UNI FAIL, B-MOND FAIL, B-EXP FAIL, B-AIC FAIL, CONTROL PASS.
Total chi2/AIC are outlier-dominated (top 5 galaxies = 65–79% of every model's total;
stated errors are tiny), so median is the primary read and AIC is reported, not leaned on.

Decisive details:
- **Yukawa**: 31/44 galaxies push r_s to the 100 kpc upper bound (trying to become a
  massless rescaling of baryons, alpha median 6.96) and still median 10.36. The data
  reject the actual §6.2 shape, consistent with the theorem.
- **Universal r_s**: best global r_s sits at the 0.5 kpc lower grid edge, profile chi2
  monotonically increasing with r_s (12486 at 0.5 kpc to 105944 at 100 kpc); median 3.17
  vs 2.16 per-galaxy (1.47x worse), bar <=3.0 FAILED. Per-galaxy r_s: median 2.48 kpc,
  14/44 at the 0.5 bound, 3/44 at 100 — no identified universal scale, and the
  "transition scale" the fits want is effectively no transition. By §8.10's own terms
  (universal r_s prediction vs galaxy-by-galaxy tuning) this row's requirement is unmet.
- **AQUAL**: fixed a0 median 8.66; global profile prefers a0 = 3156 (km/s)^2/kpc, near
  the literature 3700, median still 7.20. Protocol bias stated plainly: this table2 has
  **no bulge column** and the sample is Type<5 (early, bulge-heavy), so baryon-tied models
  (AQUAL, Yukawa) are handicapped exactly where halo forms can absorb the missing mass;
  4/44 AQUAL fits pin Ups at the 2.0 bound. So this is a failure as run, not a fair
  literature test of MOND — and equally not evidence for D-Vector. A fair retest needs
  bulge components we do not hold.
- **Exponential**: best universal V_u = 155 km/s, median 15.09. Killed as predicted by
  the construction itself (one velocity cannot span V_inf 112–400 km/s in orig fits).
- Qudit register (d=8, classical Akaike weights): squared form weight 1.0, all else ~0
  (nearest delta-AIC 876). Collapse is the outlier-dominated AIC speaking; bookkeeping
  only, no quantum claim. Integrity: X/Z unitary, Weyl residual 7.4e-16.

## Most promising, exact wall, relay

Most promising honest fork (David's decision, not adopted here): **(i)** Phi as a real
dark sector — time-dependent condensate whose cored, squared-like profile, abundance and
V_inf–r_s relation must be derived, accepting it is dark matter in substance; or **(ii)**
nonlinear kinetic sector with F and a0 derived from the compactification, retested only
with bulge data. Route (i) keeps the scalar and the best-fitting shape; route (ii) keeps
"geometry, not particles" but currently has no derivation and a failed (biased) test.
Dead and not to be revived without new mathematics: linear KK/Yukawa bridge, static
canonical scalar halo, exponential-potential universal velocity, universal r_s in the
orig form.

Exact wall: one explicit construction from K that is nonlinear or time-dependent (the
linear theorem leaves no other door at finite coupling), giving the profile, its scale
relation, and both metric potentials — then SPARC with bulges + lensing without retuning.

Relay question for the other AIs, exact: "Finite compact source, finite total coupling:
we prove any linear Yukawa/KK/continuum mixture has r|grad U| -> 0, and a static canonical
scalar cannot have rho ~ c/r^2 (identity d/dr[r^2(V-phi'^2/2)] = 2r rho). Give either
(a) an explicit IR-divergent/nonlocal kernel derived from a compactification, with metric
potentials, or (b) a nonlinear kinetic F with a0 derived from K, or (c) a condensate
profile+abundance derivation — equations and a sourced solution, not a profile asserted.
If you claim a loophole in the two proofs, name the step."
