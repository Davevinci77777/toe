# S_TOE Step B-3 PRE-REGISTRATION — FROZEN 2026-11-25 (before any run)

Authorized by David 2026-11-25 02:24 PST: "Let it run. ... No premature
PASS, no discarded failures, and no changing the theory just to make
the simulator happy. Let's see what it finds."
Frozen by Athena under his standing rule (runs cost nothing; Athena
freezes pre-registrations herself and runs them). This freeze takes
the draft `stoe_stepB3_prereg_DRAFT_2026-11-16.md` (sha256
5681837ee039f35a94fd0e1e495592b53ead7e461e9a06978c4871121f55d9db)
verbatim from "## Why B-3 exists" onward; only this header is new.

## Census-challenge pass (recorded before freezing, per AGENTS.md)

Method census for the B-3 question (capacity of the Phi + Lambda_D
family on the phi_i shell B-2 left open): the drafted method is a
deterministic finer grid scan with LSODA integration, bound to B-2
by an endpoint-reproduction check. Families NOT in the census, named
so the verdict's scope is honest:
- Continuous optimization over (mu, phi_i) (e.g., differential
  evolution): could find a passing point between grid nodes. The
  B-3 verdict is therefore scoped: "no grid point passes" — it does
  not prove no point in the continuous shell passes.
- Boundary continuation (tracing chi2 = 1768.97 and the age-band
  edges as curves): maps the shell's boundary continuously; answers
  a richer question than capacity-at-a-point.
- A second ODE integrator (Radau/BDF/DOP853) as an integration
  cross-check: guards against integrator-specific artifacts; the
  endpoint-reproduction check against B-2 already binds LSODA's
  numbers at the shell edges.
- Posterior sampling (MCMC): answers a different question
  (posterior mass), not capacity; out of scope here.
Disposition: the frozen spec remains the drafted scan. Changing the
method now would be a different run, not B-3; the scope note above
travels with any verdict read from it.

## Why B-3 exists (from the B-2 addendum, read-only)

B-2 verdict: FAIL — capacity NO for the conjunction. 0 PASS points
of 480. But the resistance collapsed: valid points 4 (B-1) → 369 (B-2);
28 valid points sit inside the age band; the best of them
(mu = 20.691, phi_i = 1.865, Omega_LambdaD = 0.7358) reaches age
13.542 Gyr and misses the chi2 band edge (1768.97) by 0.79.
The best shapes in the scan beat LCDM outright — chi2 = 1744.75
(mu = 11.288, phi_i = 1.991, Omega_LambdaD = 0.6612) against
LCDM 1758.97 and R2's 1757.22 — at age 12.709, 0.39 Gyr under the
age band's lower edge. The remaining resistance is a thin shell
between two B-2 grid lines: phi_i = 1.865 (age right, shape over
by 0.79 at best) and phi_i = 1.991 (shape excellent, age short
by ~0.4). The B-2 grid steps phi_i by 0.126; the shell between
those lines is unexplored, and the B-2 pre-registration forbids
refinement after seeing results. B-3 is that refinement, as a new
pre-registration — exactly what the B-2 addendum names.

## What changed from B-2, and only this

1. The phi_i scan range narrows to the unexplored shell:
   phi_i in linspace(1.865, 1.991, 24) — step ~0.00548, about 23x
   finer than B-2's 0.126 step. The endpoints 1.865 and 1.991 are
   B-2 grid lines re-run at the same mu values; re-running them is
   intentional — they anchor the shell, and the computation is
   deterministic, so they must reproduce their B-2 numbers.
2. NOTHING else changes. Same sector, same construction, same mu
   grid, same protocol, same pass band (see below).

## Claim under test

C1: The sector (homogeneous Phi, quadratic V from the manuscript's
vacuum conditions) PLUS the sec. 2.6 constant Lambda_D piece, in the
labeled S1 realization, CAN meet the frozen conjunction (age + SN
shape at H0 = 72.5) at at least one point of the pre-declared shell
scan. Null: it cannot (capacity NO for this family too, on a
23x-finer grid across the only shell B-2 left open).

## Construction (every choice labeled — identical to B-2)

- Flat FLRW from S_G reduction; constant G_4 (moduli frozen) —
  REALIZATION CHOICE (as B-1/B-2).
- Omega_b = 0.049 (EXP-001 protocol); no radiation (protocol identical).
- Homogeneous Phi — ASSUMPTION FLAGGED in Step A (A1), carried openly.
- V(Phi) = (1/2) m^2 Phi^2 (Phi_0 = 0), the local form determined by
  the manuscript's vacuum conditions (as B-1/B-2).
- E^2 = Omega_b a^-3 + psi^2/6 + mu^2 phi^2/6 + Omega_LambdaD,
  psi = phi' in cosmic time (units of H0), KG equation as B-1/B-2.
- Omega_LambdaD: fixed point of Omega_LambdaD =
  1 - Omega_b - psi(1)^2/6 - mu^2 phi(1)^2/6, iterated to 1e-8 or 60
  iterations. A point is VALID iff the fixed point converges AND
  Omega_LambdaD >= 0. Non-converged and negative points are reported
  as their own categories, never silently dropped.
- Initial conditions (REALIZATION CHOICES, as B-1/B-2): a_i = 1e-4,
  phi(a_i) = phi_i (scan), phi'(a_i) = 0 (in N-derivative, as B-1).
- Age at H0 = 72.5 (David's own value, his June formula) from the
  converged history; a < a_i tail negligible (as B-1, ~4e-5 Gyr, stated).
  1/H0 = 13.489 Gyr at H0 = 72.5.
- SN metric: shape chi2, offset-marginalized, Pantheon+ 1701, full
  covariance, protocol identical to EXP-001 T1. LCDM = 1758.97.

## Scan (fixed in advance)

mu in logspace(0, 2.5, 20); phi_i in linspace(1.865, 1.991, 24).
480 points. No refinement, no re-scan, no added points after
seeing results.

## Pass / fail (fixed in advance — identical to B-2)

PASS (capacity YES): at least one VALID point with
  age in [13.1, 14.5] Gyr AND chi2_shape <= 1768.97.
FAIL (capacity NO): no valid point meets the conjunction.
Reported regardless: valid / negative / non-converged counts, the
Omega_LambdaD value at every PASS point and at the best-age and
best-chi2 valid points, and the full scan table. Endpoint
reproduction check: the phi_i = 1.865 and phi_i = 1.991 columns
must reproduce their B-2 ages and chi2 values; any mismatch is
reported as a run-integrity failure before any verdict is read.

## Explicit non-claims

- A PASS names a (mu, phi_i, Omega_LambdaD) region; it derives none
  of those values from the manuscript and adopts nothing.
- A FAIL closes this family (Phi + constant, quadratic V, homogeneous,
  frozen moduli) on the fine grid too. It does not touch the
  trace-coupling route (needs beta, V from David's material) or the
  moduli G_4(a) route (needs K).
- No delta_res, no Tokyo 0.5, no fitted exponent.
