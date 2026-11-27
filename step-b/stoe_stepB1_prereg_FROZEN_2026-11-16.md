# S_TOE Step B-1 PRE-REGISTRATION — FROZEN 2026-11-16 (before any run)

Frozen by Athena under David's standing rule (runs cost nothing; Athena
freezes pre-registrations herself) and his 2026-11-16 direction:
"proceed the logical way" — the logical way is the only Step B fork whose
inputs exist in the record (Option 1 family), frozen before it runs.
Helm note: this pre-registration defines a CAPACITY TEST of one labeled
model realization. It is NOT a derivation from the manuscript, and no
result from it adopts or rejects S_Phi as written in the manuscript.

## Claim under test

C1: The S_Phi sector, evolved by its own equation of motion under the
manuscript's vacuum conditions, in the labeled S1 realization below,
CAN produce a background history meeting the frozen conjunction
(age + supernova shape at H0 = 73) at at least one point of the
pre-declared scan. (Capacity YES.)
Null: it cannot, at any scanned point. (Capacity NO — the Phi-alone
route, quadratic-V / homogeneous / frozen-moduli family, is then
CLOSED by computation.)

## Construction (every choice labeled)

- Geometry: flat FLRW from the S_G reduction. Constant G_4
  (moduli frozen; S1 static radius) — REALIZATION CHOICE.
- Baryons: Omega_b = 0.049, diluting a^-3 (EXP-001 protocol).
  No radiation term (EXP-001 protocol identical).
- Sector: homogeneous Phi — ASSUMPTION FLAGGED in Step A (A1):
  homogeneity is not stated in the monograph; carried openly here.
- Potential: V(Phi) = (1/2) m^2 (Phi - Phi_0)^2, Phi_0 = 0 w.l.o.g.
  This is the local form DETERMINED by the manuscript's own vacuum
  conditions V(Phi_0) = 0, V'(Phi_0) = 0, V''(Phi_0) = m^2 > 0.
  Its global validity is a REALIZATION CHOICE.
- Equations (N = ln a, phi = Phi / M_Pl, mu = m / H0, E = H / H0):
    E^2 (1 - phi'^2 / 6) = Omega_b a^-3 + mu^2 phi^2 / 6
    phi'' + (3 + E'/E) phi' + mu^2 phi / E^2 = 0
- Initial conditions — REALIZATION CHOICES: a_i = 1e-4,
  phi(a_i) = phi_i (scan), phi'(a_i) = 0.
- Validity: a scan point describes the target universe only if
  |E(1) - 1| <= 0.01 (H0 = 73 anchor, EXP protocol). Age and chi2 are
  reported ONLY on valid points; the validity map is itself reported.
- Age: t0 = (1/H0) * integral dN / E, H0 = 73 (1/H0 = 13.397 Gyr),
  plus the a < a_i matter tail (analytic, stated in the run log).
- Supernova metric: distance modulus from E(z), shape chi2
  (offset-marginalized) against Pantheon+ (1701 SNe, full covariance),
  protocol identical to EXP-001 T1. LCDM shape chi2 = 1758.97.

## Scan (fixed in advance)

mu in logspace(0, 2.5, 20)  [m from 1 to ~316 H0]
phi_i in linspace(0.1, 3.0, 24)  [Planck units]
Total 480 points. No refinement, no re-scan, no added points after
seeing results. (A follow-up scan would be a new pre-registration.)

## Pass / fail (fixed in advance)

PASS (capacity YES): at least one VALID point with
  age in [13.1, 14.5] Gyr AND chi2_shape <= 1758.97 + 10 = 1768.97.
FAIL (capacity NO): no valid point meets the conjunction.
Also reported regardless: valid-point count, the valid point with the
largest age, the valid point with the smallest chi2, and the full
scan table (saved to the results file).

## Explicit non-claims

- A PASS names a region of (mu, phi_i); it does not derive those
  values from the manuscript and does not adopt the Phi route.
- A FAIL closes only this realization family. It does not touch the
  trace-coupling route (L_int, sec. 2.7), which needs beta and V from
  David's material, nor the moduli G_4(a) route, which needs a named K.
- No delta_res, no Tokyo 0.5, no fitted exponent anywhere in this run.
