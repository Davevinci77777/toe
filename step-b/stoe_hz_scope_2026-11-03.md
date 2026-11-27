# S_TOE -> H(z) derivation: scope (prepared 2026-11-03 evening, for David's morning)

Status: SCOPE ONLY. No derivation has been run, no H(z) has been produced.
This file states what the derivation would require, what can be done from the
record as held, and what is still blocked — so the next step is a choice, not
a bare problem.

## The named next work

From the 2026-11-03 cosmology lane, as closed in chat that afternoon:
derive the expansion history H(z) from David's S_TOE action itself, instead of
the textbook-Friedmann mapping used in EXP-001/002/003, and test whether it
adds the missing age while preserving the supernova fit and EXP-003's
smoothness constraint.

Chain, as stated in chat: S_TOE -> delta S_TOE / delta g = 0 ->
T(Phi) + T(Q) -> H^2(a) -> d_L(z), t_0.

## The action as held (checked, not assumed)

- S_TOE = S_G + S_L + S_KK + S_Phi + S_M + S_Q, character-identical at both
  restatements inside the monograph (Oct 15 copy lines 4265 and 4450; Aug 7
  copy lines 4257 and 4442). Source: ~/workspace/copilot-chats/theory/
  TOE_COPIES_COMPARISON_2026-11-03.md (F2).
- Integral form (Unified Master Action section 2.2, as supplied in ChatGPT
  capture 055): Einstein-Hilbert term (1/2 kappa_D^2) R_D, bulk scalar kinetic
  and potential terms, Gauss-Bonnet term alpha_GB * G_D, plus matter and gauge
  Lagrangians, on D = 4 + n with kappa_D^2 = 8 pi G_D.
  Source: ~/workspace/copilot-chats/chatgpt-capture/captured/
  055-derive-internal-geometry.md, Chunk 2 summary.
- Parameters listed in section 2.3: Phi, G_D, Lambda_D, alpha_GB, r_s, K,
  with vacuum conditions V(Phi_0) = 0, V'(Phi_0) = 0, V''(Phi_0) > 0, and
  stability conditions m_n^2 >= 0, Z_Phi > 0.
- Reduction relations in section 2.6: M_Pl^2 ~ M_D^(D-2) Vol(K),
  G_4 ~ G_D / Vol(K), Lambda_4 ~ Lambda_D + <V(Phi)>_K, couplings as overlap
  integrals over K. Effective 4D sectors in section 2.7 include
  L_int = (beta / M_*) Phi T^mu_mu. Consistency conditions in section 2.9:
  stability, ghost freedom, Newtonian limit at r >> r_s, fifth-force / GW /
  cosmological bounds.

## The measured targets the derivation must meet

- Baseline to beat / preserve: EXP-001 Reading 2 (fractions reading) on
  Pantheon+: chi2 = 1757.22 against LCDM 1758.97, at H0 = 73, tau = 31.7 Gyr.
  Source: ~/workspace/harness/exp_001_CORRECTION_2026-11-03.md and
  ~/workspace/harness/exp_003_results.txt.
- Age: corrected EXP-001/002b age at tau = 31.7 Gyr is 11.99 Gyr (the 9.71 Gyr
  figure was a grid-truncation artifact, invalidated). Gap to ~13.8 Gyr is
  about 1.8 Gyr. The derivation must find roughly that much extra age at
  H0 = 73 without breaking the distance fit.
- Smoothness: EXP-003 tested delta_res as a phase at amplitude 0.5 for
  lambda = 1, 2, 5, 10, 20, 40 Gyr. Every period was excluded (chi2 from
  3798 to 14072 against LCDM 1758.97). So any S_TOE-derived H(z) must stay
  percent-level smooth across the supernova range. delta_res is NOT the
  clock correction, by either tested insertion (constant: degenerate with
  H0 calibration; oscillatory: excluded).
- No age-only parameter: a term introduced only to repair the age fails the
  test stated in chat, even if the numbers land.

## What can be written from the record alone (Step A, no new choice needed)

A general, symbolic derivation, with every K-dependent quantity left as an
explicit average over K:
1. State the metric ansatz in the form the manuscript itself uses
   (4D FLRW sector x compact K, with Phi homogeneous at background level
   only if the manuscript states it — otherwise flag it as an assumption).
2. Vary each of the six terms and collect the 4D Friedmann form:
   H^2(a) = (contribution of S_G + S_L + S_KK) + (Phi sector, S_Phi) +
   (Q sector, S_Q) + (matter, S_M), with each term written as a K-averaged
   density / pressure, not as a number.
3. Write the continuity identities each sector must satisfy, and check them
   against the section 2.9 conditions (ghost freedom, Newtonian limit).
4. State, in symbols, what a slower past expansion (more age at fixed H0)
   would have to look like: which sector's density must fall more slowly
   with a, and by how much, while keeping H(z) smooth.

Step A produces a derivation skeleton and a shopping list of missing
numbers. It does NOT produce a numerical H(z) or t_0, and must not be
reported as if it did.

## What is blocked, and why (the dependency, stated plainly)

A unique numerical H(z) cannot be derived from the manuscript alone, for
the same reason the K-construction is open:
- Section 2.4 defines K only as a compact n-dimensional Riemannian manifold
  (metric g_ab(y), curvature R_K, Vol(K) < infinity) and lists example
  families T^n, S^n, CY_n without selecting one. It states in the
  manuscript's own words that constructing K and computing its KK spectrum
  is an outstanding task.
- No explicit g_ab(y), no V(y), no boundary conditions, and no numerical
  values for G_D, Lambda_D, alpha_GB, or n are given in the held sections.
  Source: capture 055, Chunk 2 (QGR-REP-008 verdict: framework supplied,
  unique K not supplied, unique m_0 not derivable).
- Consequence: m_0, r_s, beta_0, and every K-averaged density in Step A are
  undetermined until a K is named. Any number produced before that choice
  is a model realization, not a derivation from the manuscript.

## The way forward (Step B) — David's choice, three options

Option 1 — Minimal model realization (fastest, labeled as such):
  Run the S^1 realization already executed as QGR-REP-009 in capture 055
  (K = S^1, flat metric, periodic BCs, V(y) = V_0 constant,
  m_n^2 = V_0 + n^2 / R^2, m_0 = sqrt(V_0)) through the Step A skeleton,
  and vary it across T^n / S^n / CY_n so the model dependence stays
  visible. Note in advance what 055 already established for this sector:
  the healthy scalar exchange is attractive (F_Phi <= 0) on every healthy
  K tried, so a repulsive or age-adding effect would have to come from a
  sector other than the healthy scalar — vector, moduli, or the Q sector —
  not from re-running the scalar.

Option 2 — Randall-Sundrum realization (separate framework, labeled):
  Run QGR-REP-010, which was laid out as a plan only in capture 055 and
  never executed there: AdS bulk, warp factor, volcano potential, KK
  tower, G_4 from zero-mode normalization, Newton-law corrections.
  Its result would be a model realization in a different framework, not a
  derivation from the D-Vector manuscript. Relevant incoming material:
  the next ChatGPT capture in queue is titled "Calculate RS Geometry"
  (ChatGPT capture INDEX, remaining list) — its text is not yet in hand,
  so nothing from it is claimed here.

Option 3 — Hold Step B until a manuscript K is supplied:
  Step A (symbolic skeleton) is delivered, and the numerical derivation
  waits until David names a specific K (metric, potential, boundary
  conditions) from his own material. This keeps the derivation honest
  but produces no number until then.

## What is NOT in this scope

- No claim that S_Phi or S_Q will supply the missing ~1.8 Gyr. They are
  the sectors where slower past expansion could live, per the chat
  conclusion; whether they do is what the derivation must show.
- No use of delta_res in the cosmology seat: closed by EXP-003 both ways.
- No use of the Tokyo 0.5: separate item, no equation in the held record.
- No pre-registration is frozen here. Step A needs no pre-registration
  (it is algebra, not a fit); any Step B numerical run gets its own
  frozen pre-registration (hypotheses, fail conditions, Pantheon+ protocol
  identical to EXP-001) before it runs, per standing practice.
