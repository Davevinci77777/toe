# FORCES-003 — couplings computed from the geometry — PREREG (FROZEN 2026-11-26)

**Directive (David, 2026-11-26):** "we change how its created
mathematically" / "If it works add it — we want it mathematical
unified and coherent." Read-it-all completed before this freeze
(bridge run, FORCES-002, draft critique, Convergence paper).

## What changes vs FORCES-002

FORCES-002 used α_i(M_c) ∝ 1/R_i² with group constants κ_i = 1
(baseline, stated). Its closing named the open derivation: compute
the actual c_i of §9.5 for CP²/S²/S¹ and re-run. FORCES-003 does
exactly that, in two steps, so each effect is isolated:

- **Step 1 (κ_i computed):** α_i(M_c) ∝ κ_i/R_i², with κ_i the
  Killing-vector norm averages of the unit factor spaces
  (generators normalized Tr_fund T^a T^b = ½δ^ab; GUT normalization
  for U(1) as in FORCES-001/002). κ computed by explicit
  construction/integration, stated in the script header.
- **Step 2 (KK thresholds):** one-loop threshold shifts at M_c from
  each factor's KK tower (modes with m < M_D), schematic:
  Δ(1/α_i) = −(11/6π)·Σ_modes ln(M_D/m_mode) for gauge KK modes of
  factor i (vector contribution; stated as schematic).

## Construction (unchanged from FORCES-001)

K = CP² × S² × S¹ (d = 7, D = 11); radii a (CP²/SU(3)), b (S²/SU(2)),
c (S¹/U(1)). Running: 1-loop SM, GUT-normalized α_1, inputs at
M_Z = 91.19 GeV: α⁻¹ = (59.0, 29.57, 8.47); b = (41/10, −19/6, −7).
Gravity side: V_K from the radii (unit volumes: CP² π²/2, S² 4π,
S¹ 2π) → M_D via M_Pl² = M_D⁹·V_K (D=11), same as FORCES-002.

## Tests (all fixed here, before execution)

1. **Null control:** κ_i = 1, no thresholds → must reproduce
   FORCES-002 exactly (B: M_c = 304.5 GeV, b/a = 1.7536,
   c/a = 1.2626, M_D/M_c = 1.51; A no solution; C incoherent).
   If the control fails, the run is void.
2. **Placements A/B/C re-run** with computed κ_i (Step 1), then
   with thresholds (Step 2): A: b/a = 0.72; B: c/b = 0.72;
   C: c/a = 0.72. Report M_c, radii ratios, M_D/M_c for each.
3. **Free solve:** solve (a, b, c) so the couplings at M_c run
   down to the measured (59.0, 29.57, 8.47) — with Step 1 κ_i,
   then Step 2 thresholds. Report M_c, M_D/M_c, and the radius
   ratios b/a, c/b, c/a (whether 0.5 or 0.72 appears in the
   geometry without being imposed).

## Pass bar (frozen)

A placement or the free solve PASSES only if ALL hold:
- all three inverse couplings at M_Z within 5% of measured after
  running down (FORCES-001's stated bar);
- M_c > 10 TeV (above collider-excluded territory; FORCES-002 B
  at 304.5 GeV is the excluded reference);
- gravity coherent: M_D/M_c within [0.1, 10].

## Fail condition (frozen)

No placement and no free solution satisfies all three bars →
FORCES-003 FAILS at this schematic level; the failure is preserved
and reported, not tuned around. A free solve that fits the
couplings but lands at an excluded scale or incoherent gravity is
a FAIL, recorded as such (same grading as FORCES-002 B).

## Honesty notes

- Schematic level throughout (1-loop, stated normalizations),
  same grade as FORCES-001/002. A PASS here is "coherent at the
  schematic level," not a derivation of the Standard Model.
- 0.5 is not imposed anywhere in FORCES-003; whether it appears
  in the solved geometry is an output, reported either way.
- Attribution on record (David, 2026-11-26): 0.5 is David's
  (δ_res); 0.72 was Athena's suggestion.
