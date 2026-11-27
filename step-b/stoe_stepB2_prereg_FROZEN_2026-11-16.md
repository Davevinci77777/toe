# S_TOE Step B-2 PRE-REGISTRATION — FROZEN 2026-11-16 (before any run)

Authorized by David 2026-11-16 18:24 PST: "ok un freeze and proceed ok."
Frozen by Athena under his standing rule. This pre-registration defines
a CAPACITY TEST of one labeled model realization — the sector as the
manuscript itself writes it (sec. 2.6). Not a derivation from the
manuscript; no result adopts or rejects S_Phi as written.

## What changed from B-1, and only this

1. The sector now includes the constant Lambda_D piece the manuscript's
   sec. 2.6 prescribes: Lambda_4 ~ Lambda_D + <V(Phi)>_K. B-1 set it to
   zero; B-1's addendum identified that as the artificial squeeze.
   Lambda_D is NOT scanned: at each point it is solved from the
   E(1) = 1 constraint (fixed-point iteration) and REPORTED.
2. The H0 anchor is David's own value, 72.5 (his June formula), not 73.
   Age scale: 1/H0 = 13.489 Gyr. The shape chi2 is H0-free (unchanged).
Everything else — construction, scan, protocol, pass band — is B-1's.

## Claim under test

C1: The sector (homogeneous Phi, quadratic V from the manuscript's
vacuum conditions) PLUS the sec. 2.6 constant Lambda_D piece, in the
labeled S1 realization, CAN meet the frozen conjunction (age + SN
shape at H0 = 72.5) at at least one point of the pre-declared scan.
Null: it cannot (capacity NO for this family too).

## Construction (every choice labeled)

- Flat FLRW from S_G reduction; constant G_4 (moduli frozen) —
  REALIZATION CHOICE (as B-1).
- Omega_b = 0.049 (EXP-001 protocol); no radiation (protocol identical).
- Homogeneous Phi — ASSUMPTION FLAGGED in Step A (A1), carried openly.
- V(Phi) = (1/2) m^2 Phi^2 (Phi_0 = 0), the local form determined by
  the manuscript's vacuum conditions (as B-1).
- E^2 = Omega_b a^-3 + psi^2/6 + mu^2 phi^2/6 + Omega_LambdaD,
  psi = phi' in cosmic time (units of H0), KG equation as B-1.
- Omega_LambdaD: fixed point of Omega_LambdaD =
  1 - Omega_b - psi(1)^2/6 - mu^2 phi(1)^2/6, iterated to 1e-8 or 60
  iterations. A point is VALID iff the fixed point converges AND
  Omega_LambdaD >= 0. Non-converged and negative points are reported
  as their own categories, never silently dropped.
- Initial conditions (REALIZATION CHOICES, as B-1): a_i = 1e-4,
  phi(a_i) = phi_i (scan), phi'(a_i) = 0 (in N-derivative, as B-1).
- Age at H0 = 72.5 from the converged history; a < a_i tail negligible
  (as B-1, ~4e-5 Gyr, stated).
- SN metric: shape chi2, offset-marginalized, Pantheon+ 1701, full
  covariance, protocol identical to EXP-001 T1. LCDM = 1758.97.

## Scan (fixed in advance, identical to B-1)

mu in logspace(0, 2.5, 20); phi_i in linspace(0.1, 3.0, 24). 480 points.
No refinement, no re-scan, no added points after seeing results.

## Pass / fail (fixed in advance)

PASS (capacity YES): at least one VALID point with
  age in [13.1, 14.5] Gyr AND chi2_shape <= 1768.97.
FAIL (capacity NO): no valid point meets the conjunction.
Reported regardless: valid / negative / non-converged counts, the
Omega_LambdaD value at every PASS point and at the best-age and
best-chi2 valid points, and the full scan table.

## Explicit non-claims

- A PASS names a (mu, phi_i, Omega_LambdaD) region; it derives none
  of those values from the manuscript and adopts nothing.
- A FAIL closes this family (Phi + constant, quadratic V, homogeneous,
  frozen moduli). It does not touch the trace-coupling route (needs
  beta, V from David's material) or the moduli G_4(a) route (needs K).
- No delta_res, no Tokyo 0.5, no fitted exponent.
