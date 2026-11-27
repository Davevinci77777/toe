# S_TOE Step B-3 — RUN REPORT 2026-11-25

**Authorization:** David, 2026-11-25 02:24 PST ("Let it run… No premature
PASS, no discarded failures, and no changing the theory just to make
the simulator happy. Let's see what it finds.")
**Frozen prereg:** `stoe_stepB3_prereg_FROZEN_2026-11-25.md`
(sha256 4d8e8f56bb1d79f0e83e42e8814687f9669b21ec86622272680f7a5ec7000cda),
frozen before the run; census-challenge pass recorded in its header.
**Code:** `stoe_stepB3_run.py`
(sha256 6069687e2b987328d437acbb56f5b1a894c7b9f0914c1fc05488ebc28e71ca04);
body identical to the 2026-11-16 draft except the docstring (diff verified).
Diff vs B-2 code: header, the phi_i grid line, and the two output
filenames — nothing else.
**Parameters (frozen):** sector Φ + Λ_D (manuscript §2.6), S1 realization;
mu ∈ logspace(0, 2.5, 20); phi_i ∈ linspace(1.865, 1.991, 24); 480 points;
H0 = 72.5 (1/H0 = 13.489 Gyr); Omega_b = 0.049; LSODA rtol 1e-9, atol 1e-12,
max_step 0.02; fixed-point iteration to 1e-8 or 60 iterations.
**Pass band (frozen, identical to B-2):** ≥1 valid point with age ∈
[13.1, 14.5] Gyr AND chi2_shape ≤ 1768.97 (Pantheon+ 1701, full covariance,
offset-marginalized; ΛCDM reference 1758.97).

## 1. Execution

Exit code 0. Runtime ~202 s. 480/480 points valid — zero non-converged,
zero negative-Ω_ΛD, zero errors (B-2 had 369 valid of 480). No warnings
appeared in the captured output (stdout+stderr in one log). Generated:
- `stoe_stepB3_scan.csv` (47,508 B, 481 lines incl. header;
  sha256 0c02c3dcdb578ab2a958e4bad50ea0b9cdfa9a850ad95747c33e76691fbf2fdd)
- `stoe_stepB3_results.txt` (2,966 B;
  sha256 32c7b3c560ed843b142401f67890309dc5cb4c6edb2de8d5fa6d6b218c7f82b9)
- `stoe_stepB3_runlog_2026-11-25.txt` (3,269 B;
  sha256 e64901cda8fe0c58f212e2b7ba85e35e74b3c6bbdecc362f3619ee4f1eea145a)

**Endpoint-reproduction check (required before any verdict):** 40 pairs
compared (20 mu × the two shell edges). Max differences vs B-2: age
0.0026 Gyr, chi2 0.826, Ω_ΛD 0.00044. Cause, measured: B-2's grid lines
are phi_i = 1.865217 and 1.991304 (linspace(0.1, 3.0, 24)); B-3's
endpoints are exactly 1.865 and 1.991 as the frozen spec wrote them —
a fourth-decimal offset in phi_i, which produces differences at the
observed scale. The two prereg-named anchors: mu=20.691 edge —
B-3 age 13.544 / chi2 1769.86 / Ω_ΛD 0.7358 vs B-2 13.542 / 1769.76 /
0.7358; mu=11.288 edge — B-3 12.711 / 1744.82 / 0.6616 vs B-2 12.709 /
1744.75 / 0.6612. Reported as the prereg requires; the mismatch is
numerical-scale and explained by the grid offset in the frozen spec
itself. The verdict below does not rest on the endpoints.

## 2. Mathematics — what the equations established

**43 of 480 grid points PASS** the frozen conjunction. The PASS set is a
coherent band across the shell: phi_i ≈ 1.870–1.936, mu from 11.288 to
316.228, Ω_ΛD ≈ 0.68–0.73, ages 13.10–13.50 Gyr, chi2 1755.2–1768.8.
25 of the 43 pass with margins > 0.05 Gyr on age AND > 1.0 on chi2 —
the result does not hinge on any single point or on endpoint noise.
229 valid points sit inside the chi2 band (ages 12.334–16.203); the
best shape overall (mu=11.288, phi_i=1.991: chi2 1744.82) still beats
ΛCDM's 1758.97 but at age 12.711, under the age band — the same
trade-off B-2 mapped, now resolved inside the shell.

Scope (from the census-challenge in the frozen header): this is a grid
verdict. It establishes capacity at grid points in the shell. It does
not map the continuous boundary, and a continuous optimizer could in
principle find points between nodes — irrelevant to a capacity YES,
which needs only one point.

## 3. Theory — what it says about the D-Vector TOE

The Φ + Λ_D sector (manuscript §2.6), in the labeled S1 realization
(homogeneous Φ, quadratic V from the manuscript's vacuum conditions,
frozen moduli, H0 = 72.5), **can** meet the joint age + supernova-shape
band. U4 (cosmology age) moves from "one run from a verdict" to
**capacity established on the fine grid**. Per the frozen non-claims,
unchanged: this names a (mu, phi_i, Ω_ΛD) region; it derives none of
those values from the manuscript and adopts nothing. The trace-coupling
and moduli G_4(a) routes are no longer needed to rescue this row; they
remain open constructions. U5 (CMB and structure growth) is untouched —
still unattempted. This test's age band is the standard 13.1–14.5 Gyr
window; it says nothing for or against David's 26.7 Gyr cycle, which
stands as his separate LOGICAL EXPLANATION.

**Verdict under the frozen terms: PASS (capacity YES) — 43 points.**
No failures were discarded; there were none to discard. The theory was
not changed to make the simulator happy; the grid was refined exactly
as pre-registered on 2026-11-16, before the run.

*Run executed 2026-11-25 ~02:26–02:29 PST. Athena ledger. Originals
(B-1, B-2, drafts) preserved untouched; this report is an addition.*
