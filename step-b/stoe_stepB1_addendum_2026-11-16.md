# Step B-1 addendum — analysis of the frozen scan output (2026-11-16)

Run output: stoe_stepB1_results.txt / stoe_stepB1_scan.csv (480 points).
Pre-reg: stoe_stepB1_prereg_FROZEN_2026-11-16.md (sha256 8be34458...).
This addendum only READS the frozen output; nothing was re-run.

## Verdict (per frozen conditions)

FAIL — capacity NO for the conjunction. 0 PASS points.
Valid points (|E(1)-1| <= 0.01): 4 of 480.

## What the resistance is made of (three-way squeeze)

- The one slow valid point (mu = 3.360, phi_i = 2.243) reaches
  age 13.317 Gyr — INSIDE the age band — but chi2 = 2344.40,
  far outside the band (<= 1768.97). Age capacity: YES.
  Shape at the right scale: NO.
- The three high-mu valid points are oscillation/matter-like:
  ages 8.87-8.98 Gyr, chi2 ~2390-2415. Wrong on both.
- Age-in-band points with near-band chi2 exist but at the wrong
  scale: mu = 2.482, phi_i = 2.496: age 13.323, chi2 1769.08
  (band edge missed by 0.11) at E(1) = 1.369 (H0 ~ 100, invalid).
  mu = 2.482, phi_i = 2.370: age 14.081, chi2 1775.01, E(1) = 1.203.
- Shape-in-band points at low scale overshoot the age:
  mu = 1.833, phi_i = 2.243: chi2 1763.94 at E(1) = 0.957, age 17.115.
Pattern: in this family, right shape + right age => wrong scale;
right scale => wrong shape or wrong age. The construction has no
degree of freedom that sets today's scale independently of the
history — because B-1's sector was Phi ALONE (plus baryons).

## Scope of the closure

Closed: the family "Phi alone carries the whole 0.951 sector"
(quadratic V, homogeneous Phi, frozen moduli, NO constant piece).
NOT closed: the action's sector as the manuscript itself writes it —
sec. 2.6 gives Lambda_4 ~ Lambda_D + <V(Phi)>_K, i.e. a constant
piece (Lambda_D) alongside Phi. B-1 set that piece to zero; the
manuscript does not.

## The fix (Step B-2, requires a new frozen pre-registration)

Sector = Phi + constant Lambda_D piece, with Lambda_D solved from
the E(1) = 1 constraint at each scan point (reported, not scanned),
removing the artificial scale squeeze while keeping age and shape
as the only test questions. Same scan ranges, same Pantheon+
protocol, same pass band. Construction change from B-1 is exactly
one term, and it is the manuscript's own term (sec. 2.6).
B-2 launches on David's word; the pre-registration is drafted
when he gives it, frozen before the run.
