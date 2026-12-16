# Lane 5 cosmology — spec frozen before runs, 2026-12-14

## Question
Does the B-3 surviving sector (homogeneous canonical Phi, quadratic
potential, constant Lambda_D, H0=72.5, Omega_b=0.049, NO cold dark matter,
frozen moduli, as coded in `stoe_stepB3_run.py`), taken with its 43 passing
(mu, phi_i, Omega_LambdaD) points EXACTLY as in `stoe_stepB3_scan.csv`
(sha256 0c02c3dc...fdd; code 6069687e...a04), survive linear growth, BAO,
and background CMB acoustic-scale checks WITHOUT any retuning?
Pass set re-derived from CSV by the frozen B-3 conjunction
(13.1<=age<=14.5 Gyr, chi2<=1768.97), not hand-picked. ALL 43 are run;
representatives for tables are algorithmic: min-chi2 pass, max-mu pass,
median pass sorted by (mu, phi_i).

## Census-challenge (before freeze)
Families considered and disposition: (a) full Boltzmann C_l (CAMB/CLASS-like)
— NOT run: no perturbation/initial-condition/recombination sector exists in
the monograph; faking one by importing LCDM CDM would test LCDM, not B-3.
(b) Exact coupled scalar+metric perturbation ODEs per k — replaced by the
exact sound speed + Jeans-scale derivation plus bracketing (smooth-Phi
primary, fully-clustering-Phi unphysical upper bound), which decides the
clustering question at sigma8 scales without gauge-convention risk.
(c) Effective-fluid (w,c_eff^2) averaged oscillating scalar — used only for
the Jeans estimate, labelled. (d) Background-only distances (BAO, theta*) —
run. (e) Modified gravity / coupled quintessence / trace coupling / G4(a) —
outside B-3 as coded (canonical, uncoupled); named as rescue routes, not
tested here, not smuggled in. (f) Non-linear N-body, lensing, Ly-alpha —
heavier than needed if linear/background already decides; YM low-RAM
constraint. (g) Cross-field: signal-processing/TDA/geometry methods add
nothing to a 1-D ODE + distance question; numerical analysis enters as
independent-variable change (ln a) + reproduction check vs B-3's tau/LSODA.

## Derived equations (from the coded sector, stated before runs)
tau=H0 t, psi=dphi/dtau, mu=m/H0, phi in reduced Planck units:
E^2 = Omega_b a^-3 + (psi^2+mu^2 phi^2)/6 + Omega_LambdaD   [B-3 exact]
dphi/dtau=psi; dpsi/dtau=-3E psi - mu^2 phi.
Integrated in x=ln a: dphi/dx=psi/E, dpsi/dx=-3psi-mu^2 phi/E,
dtau/dx=1/E. d(T_phi)/dx=-psi^2 exactly, T_phi=(psi^2+mu^2 phi^2)/6,
giving analytic E'/E. Canonical scalar: rest-frame sound speed c_s^2=1
exactly (P=X-V). Once oscillating, time-averaged
c_eff^2=(k^2/(4a^2m^2/c^2))/(1+k^2/(4a^2m^2/c^2)); Jeans wavenumber from
c_eff^2 k^2/a^2=4 pi G rho_phi (k<<am/c branch):
k_J = a (H0/c) (6 T_phi mu^2)^(1/4)  [order-unity convention stated].
Clustering verdict at k=0.10 Mpc^-1 (sigma8/galaxy scale) is read off
k/k_J; primary growth treats Phi as smooth iff k/k_J >> 1 for all survivors
(reported either way; if not, primary is invalid and must be said so).
Matter growth (sub-horizon, GR, uncoupled):
D''+(2+E'/E)D' - 1.5 S/E^2 D = 0  (x=ln a), S=Omega_b a^-3 primary;
S+T_phi = EXPLORATORY unphysical fully-clustering upper bound.
Initial a=1e-3, D=a, D'=a (baryon-dominated in B-3-exact track; real
radiation/photon coupling would only suppress early baryon growth further,
so this favours the model). f=dlnD/dx.

## Tracks
T1 B-3-EXACT (no radiation, a_i=1e-4, phi_i, psi=0): reproduction, growth,
late distances. T2 B-3 + standard radiation (parameters untouched,
Omega_LambdaD NOT re-solved): Omega_gamma h^2=2.473e-5,
Omega_r=Omega_gamma(1+0.2271*3.044), a_i=1e-7; used only where radiation is
physically unavoidable (r_s, theta*, r_d). E(1) deviation in T2 reported,
not renormalised away. LCDM comparator: same H0=72.5, Omega_m=0.315,
Omega_L=0.685 (T1) / +same radiation (T2), same sigma8,0=0.811.
CMB assumptions stated: z*=1089.92 fixed externally (model recombination
not computed — caveat), z_d=1060 assumed, R=3 Omega_b/(4 Omega_gamma a),
c_s=c/sqrt(3(1+R)), flat. r_d primary = model-computed T2; fixed
r_d=147.09 Mpc is EXPLORATORY shape-only.

## Data (named, retrieved 2026-12-14)
- SDSS final BAO+RSD f-sigma8 (sdss4.org/science/final-bao-and-rsd-measurements):
  z .38 .497±.045; .51 .459±.038; .70 .473±.041; .85 .315±.095; 1.48 .462±.045.
  Diagonal chi2 only (no covariance) — diagnostic grade, caveated
  (fiducial-cosmology extraction).
- DESI DR1 BAO (DESI 2024 VI table via INSPIRE record): D_V/r_d z=.295
  7.93±.15, z=1.491 26.07±.67 (primary); D_M/r_d, D_H/r_d at
  .510/.706/.930/1.317/2.330 reported as diagnostics.
- Planck 2018 via PDG review: 100 theta*=1.04092±.00031, z*=1089.92±.25,
  r*=144.43±.26 Mpc, z_eq=3402±26, sigma8=0.811. These are LCDM-fit derived
  values — theta* is near-directly measured; r*/z_eq comparisons caveated.

## Frozen kill bars (generous, set before any number was computed)
A survivor SURVIVES only if all hold; lane passes iff >=1 of 43 survives.
1. Reproduction gate (code validity, not theory): T1 age within 0.01 Gyr of
   CSV and |E(1)-1|<1e-3 for all 43, else stop and fix code.
2. Growth: diagonal f-sigma8 chi2 (5 pts) <= 11.07 (95%, 5 dof), sigma8,0
   fixed 0.811 for model and LCDM alike (same normalisation today).
3. BAO: D_V/r_d diagonal chi2 (2 pts, model r_d) <= 5.99 (95%, 2 dof).
4. CMB background: |100theta* - 1.04092|/1.04092 <= 1% (~30x Planck error).
No C_l will be produced. CMB readiness list is part of the deliverable.

## Qudits
Classical encoding only, using ~/workspace/hdqa/athena_hdqa/core/qudit.py:
d=43 register, amplitudes sqrt(w_i), w_i proportional to
exp(-(chi2_i-min chi2)/2) over B-3 survivors; uniform d=43 baseline.
Checks: norm, probabilities vs classical weights, entropy, Weyl residual.
No quantum speedup/advantage claim; register does not enter any verdict.

## Non-claims
No retuning, no CDM added, no coupling invented. Failure kills B-3 AS CODED
as a complete cosmology, not every D-Vector construction. Success would be
capacity, not validation (parameters scanned, not derived).

## Erratum (2026-12-14, after run 1, bars unchanged)
R above was written inverted. Correct: R=3 rho_b/(4 rho_gamma)
=3 Omega_b a/(4 Omega_gamma). Run 1 (preserved as run1_FAILED_Rbug.log)
exposed it via the LCDM control: r_d=0.134 Mpc, impossible. Code fixed to
the correct algebra only; no bar, parameter, or data changed. Growth
numbers do not involve R.
