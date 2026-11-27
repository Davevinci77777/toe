# Four-Forces Double-Check — 2026-11-26

At David's direction ("go-ahead double check it and add it"), both scripts were
re-run verbatim on 2026-11-26 and outputs compared line by line against the
2026-11-17 reports.

Scripts (SHA-256 at check time):
- four_forces_bridge_run_2026-11-17.py — 81c72799e528f1477f5feaa8b449ad73be1643001d5f7d7259f6ba231788d1a1
- forces002_run_2026-11-17.py — 8072ed54fc74e0416f057fd02295dcaa114c62bf240d7d2f15309703f0d88f26

## Bridge run — reproduced exactly
- alpha_1/alpha_2 at M_Z = 0.5012 (deviation 0.24% from delta_res = 0.5) — matches report
- raw hypercharge ratio 0.3007 — matches
- bridge scale (alpha_2/alpha_3 = 0.72): 2.354e9 GeV — matches (2.35e9)
- couplings at bridge scale: 47.86 / 38.17 / 27.48 — matches (47.9 / 38.2 / 27.5)
- product check 0.36 vs 0.5742 — matches
- pairwise meeting scales 1.027e13 / 9.549e16 / 2.409e14 GeV — matches

## FORCES-002 — reproduced exactly
- Placement A (b/a = 0.72): no solution below 1e25 GeV — matches (FAIL)
- Placement B (c/b = 0.72): M_c = 304.5 GeV; b/a = 1.7536; c/a = 1.2626;
  M_D = 460.3 GeV; M_D/M_c = 1.51 — matches (coherent geometry, excluded scale)
- Placement C (c/a = 0.72): M_c = 3.742e8 GeV; b/a = 1.2101; c/b = 0.5950 — matches (FAIL)

## Verdict
Double-check PASSES: the 2026-11-17 numbers reproduce exactly from the
preserved scripts. Grades unchanged: 0.5 VERIFIED as a measured-coupling
fact (GUT normalization, caveat stands); 0.72 FAILED as coupling bridge and
in placements A/C; placement B coherent-but-excluded. Nothing re-graded.

## Attribution correction (David, 2026-11-26)
0.72 was Athena's suggestion; David's number is 0.5. Recorded at his word.
The original 2026-11-17 reports are preserved unchanged; this note carries
the correction alongside them.
