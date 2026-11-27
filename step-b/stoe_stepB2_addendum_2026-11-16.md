# Step B-2 addendum — analysis of the frozen scan output (2026-11-16)

Run output: stoe_stepB2_results.txt / stoe_stepB2_scan.csv (480 points).
Pre-reg: stoe_stepB2_prereg_FROZEN_2026-11-16.md (sha256 fbafcb2d...).
This addendum only READS the frozen output; nothing was re-run or refined.

## Verdict (per frozen conditions)

FAIL — capacity NO for the conjunction. 0 PASS points.
Categories: valid 369, negative 72, norun 35, nonconverged 4.
(The Lambda_D piece removed B-1's scale squeeze as designed:
valid points went from 4 of 480 to 369 of 480.)

## How close it came (the resistance, measured)

- 28 valid points have age in [13.1, 14.5]. Best of them:
  mu = 20.691, phi_i = 1.865, Omega_LambdaD = 0.7358,
  age = 13.542 Gyr, chi2 = 1769.76 — misses the chi2 band edge
  (1768.97) by 0.79. Next cluster (phi_i = 1.865, mu 94-316):
  ages 13.368-13.405, chi2 1777.24-1777.52 (miss by ~8).
- The best shapes in the scan beat LCDM: the phi_i = 1.991 family
  reaches chi2 = 1744.75 (mu = 11.288, Omega_LambdaD = 0.6612) —
  better than LCDM 1758.97 and R2's 1757.22 — at age 12.709,
  which is 0.39 Gyr under the age band's lower edge.
- Shape of the remaining resistance: a thin shell between
  phi_i = 1.865 (age right, shape over by 0.79 at best) and
  phi_i = 1.991 (shape excellent, age short by ~0.4). The frozen
  grid steps phi_i by 0.126; the shell between those grid lines
  is unexplored, and the pre-registration forbids refinement
  after seeing results.

## Scope of the closure

Closed: the B-2 grid as frozen — no grid point of the
(Phi + Lambda_D, quadratic V, homogeneous, frozen moduli) family
meets the conjunction. NOT closed: the family itself. The miss
is now 0.79 chi2 units at the best age point, against B-1's
+575 at valid scale. A B-3 (finer phi_i resolution across the
1.865-1.991 shell, everything else identical) is a new
pre-registration and launches only on David's word.
Still untouched, as before: trace coupling (needs beta, V),
moduli G_4(a) (needs K), S_Q (needs its equations).
