# Lane 5 cosmology — REPORT, 2026-12-14

## Grade
**B-3 AS CODED: FAILED as a complete cosmology. 0/43 survivors pass.**
Growth 0/43, BAO 0/43, CMB background acoustic scale 6/43 (generous 1%
bar). Cosmology row stays PARTIAL only for what B-3 actually earned
(age + Pantheon+ shape capacity); U5 (CMB/growth) is now ATTEMPTED AND
FAILED for this sector, no longer merely unattempted. This kills the coded
sector, not every D-Vector construction. No retuning, no CDM added, no C_l.

## Execution
Spec (with census-challenge) frozen before runs; bars set before numbers.
Run 1 exposed an inverted-R algebra typo via the LCDM control (r_d=0.134
Mpc, impossible); preserved as `run1_FAILED_Rbug.log`, erratum appended to
SPEC.md, only the algebra fixed. Run 2: exit 0, empty stderr, ~13 s,
lightweight ODEs. Reproduction gate: all 43 ages match CSV to
<=3.7e-7 Gyr, |E(1)-1|<=3.2e-8 (ln-a integration vs B-3's tau/LSODA).
T2 (+standard radiation, Omega_LambdaD not re-solved): E(1)=1.0005-1.0235,
reported, not renormalised. Qudit register: d=43 classical encoding,
norm 1.0, probabilities vs classical weights <=5.6e-17, entropy 2.446 nats
(effective n 11.54) vs uniform baseline 3.761, Weyl residual 2.9e-15,
X/Z unitary. Bookkeeping only; no quantum claim; not in any verdict.

## Mathematics
E^2=0.049 a^-3+(psi^2+mu^2 phi^2)/6+Omega_LambdaD; canonical scalar, so
rest-frame c_s^2=1 exactly. Phi is frozen (w~-1) until E~mu at z=9.6-98.5
— long after recombination — then oscillates matter-like in the BACKGROUND
(Omega_phi,0~0.22-0.27) but does not cluster: m=1.7e-32 to 4.9e-31 eV,
Jeans k_J,0=0.0009-0.0047 Mpc^-1, so at k=0.10 Mpc^-1, k/k_J=21-115.
Only baryons (Omega_b=0.049) source sub-horizon growth. Early universe has
no CDM: z_eq(baryon-radiation)=615 vs Planck LCDM-fit 3402±26 (same-H0 LCDM
control here: 3958); recombination would occur before equality.
Omega_b h^2=0.02576.

Growth (D''+(2+E'/E)D'-1.5 S/E^2 D=0, S=baryons; sigma8,0=0.811 both):
f0=0.154-0.156 (LCDM control f(z=.38)=0.718); f-sigma8 ~0.16-0.19 vs SDSS
0.497±.045/.459±.038/.473±.041/.315±.095/.462±.045; diagonal chi2
193-210 (bar 11.07; LCDM control 6.01). From common D=a at a=1e-3,
D(1)=0.038-0.175 vs LCDM 0.788 (4.5-21x suppression), and that initial
condition already favours the model (no radiation/photon coupling).
EXPLORATORY unphysical fully-clustering-Phi bound gives f-sigma8 ~0.37-0.50,
near data — proving the wall is clustering/early matter, not the late
expansion history. Instantaneous f carries small Phi-oscillation wiggles;
smoothing cannot bridge a factor ~2.7.

BAO (model r_d=193.88-193.89 Mpc for all 43, z_d=1060 assumed; Planck
147.09, same-H0 LCDM control 139.50): D_V/r_d chi2 335-393 (bar 5.99).
Representatives: min-chi2 point 5.58/17.92 vs DESI DR1 7.93±.15/26.07±.67;
max-mu 5.72/18.72. Fixed-r_d=147.09 shape-only (exploratory): 7.36-7.56 and
23.62-24.95 — late distances also low, as is same-H0 LCDM (7.49/24.20);
the decisive BAO failure is the model's own 32%-too-large sound horizon,
which LCDM avoids because its r_d shrinks with H0. Anisotropic D_M/r_d,
D_H/r_d in results.json, all far below DESI.

CMB background (z*=1089.92 fixed externally, model recombination NOT
computed): r*=189.68-189.69 Mpc (Planck LCDM-fit 144.43±.26), D_M(z*)=
13,576-18,256 Mpc, 100theta*=1.039-1.397 vs 1.04092±.00031, l_A=225-302.
Fair note: 6 low-mu (11.288) points land within the 1% bar by cancellation
(bigger r* AND bigger D_M); theta* alone does not kill those 6, but r*,
z_eq, peak-height physics (no CDM wells, radiation-era recombination),
growth and BAO do. Same-H0 LCDM control: r*=137.07, 100theta*=1.0628.

## Theory
B-3's Phi does the background job of dark matter too late and too smoothly:
a 1e-31-eV canonical scalar cannot be the clustered matter, and baryons
alone give the wrong equality, sound horizon, and growth. Pantheon+ shape
+ age could not see this; growth/BAO could, and did.

CMB readiness — a real C_l would need, none of which exist yet: (1) a
clustered-matter sector with derived abundance; (2) full perturbation
equations (scalar, baryons, photons, neutrinos, metric, gauge choice);
(3) primordial initial conditions (A_s, n_s or a D-Vector derivation);
(4) recombination/thermal history in-model; (5) reionization, lensing;
(6) a Boltzmann solver implementation validated against a known limit.
Producing C_l before (1) would only re-derive this failure at great cost.

## Exact wall + relay (for David / ChatGPT / Copilot)
WALL: In B-3 (H0=72.5, Omega_b=0.049, canonical Phi quadratic mu=11-316,
Lambda_D, no CDM), all 43 age+Pantheon+ survivors fail growth
(chi2 193-210/5pts, f-sigma8 ~0.17 vs ~0.47) and BAO (r_d=193.9 Mpc,
chi2 335-393/2pts) because Phi (m<=4.9e-31 eV, k_J,0<=0.0047/Mpc) never
clusters on galaxy scales and is frozen until z<=99, leaving z_eq=615.
RELAY QUESTION: Which D-Vector construction supplies clustered matter
before recombination — (a) a derived KK/relic CDM abundance
(Omega_c h^2~0.12) with Phi demoted to dark-energy role, then a NEW frozen
rescan; (b) a much heavier Phi (exploratory arithmetic: k_J,0=0.10/Mpc
needs mu~1.4e5, m~2e-28 eV, and even that only reaches sigma8 scales
today — a different sector, phi_i and B-3 band gone); or (c) an explicit
coupling/modified-gravity growth enhancement derived from the action,
with its own fifth-force/lensing exposure? Pick one, derive the abundance
or coupling, freeze, rerun. Do not retune B-3 points.

## Files
SPEC.md, lane5_run.py, run.log, run.err (empty), run1_FAILED_Rbug.log,
results.json (all 43 + LCDM), qudit_register.json, HASHES.txt.
Data: SDSS final BAO+RSD table; DESI DR1 (2024 VI) BAO table; Planck 2018
via PDG review. Diagonal chi2 diagnostics (no covariance); margins are
so large (chi2 hundreds vs bars ~6-11) that covariance cannot rescue.
