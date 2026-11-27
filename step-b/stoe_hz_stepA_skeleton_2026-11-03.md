# S_TOE -> H(z): Step A symbolic skeleton (2026-11-03 evening)

Status: SKELETON ONLY. No numerical H(z), no t_0, no new fit.
This is Step A from ~/workspace/harness/stoe_hz_scope_2026-11-03.md,
written under David's 2026-11-03 "go ahead and fix what needs done".
Step B (any numerical run) still waits on his choice, and any Step B
run gets its own frozen pre-registration before running.

## Starting point (checked, not assumed)

- Action as held: S_TOE = S_G + S_L + S_KK + S_Phi + S_M + S_Q,
  character-identical across the Aug 7 and Oct 15 monograph copies.
  Source: ~/workspace/copilot-chats/theory/TOE_COPIES_COMPARISON_2026-11-03.md (F2).
- Integral form, Unified Master Action sections 2.2-2.9, as supplied in
  ChatGPT capture 055 (~/workspace/copilot-chats/chatgpt-capture/captured/
  055-derive-internal-geometry.md, Chunk 2): Einstein-Hilbert term
  (1/2 kappa_D^2) R_D, bulk scalar kinetic and potential terms,
  Gauss-Bonnet term alpha_GB * G_D, plus matter and gauge Lagrangians,
  on D = 4 + n with kappa_D^2 = 8 pi G_D.
- Parameters (section 2.3): Phi, G_D, Lambda_D, alpha_GB, r_s, K.
  Vacuum: V(Phi_0) = 0, V'(Phi_0) = 0, V''(Phi_0) > 0.
  Stability: m_n^2 >= 0, Z_Phi > 0.
- K (section 2.4): compact n-dimensional Riemannian manifold, metric
  g_ab(y), curvature R_K, Vol(K) < infinity; example families T^n, S^n,
  CY_n; the manuscript itself calls K's construction an outstanding task.
- Reduction (section 2.6): M_Pl^2 ~ M_D^(D-2) Vol(K),
  G_4 ~ G_D / Vol(K), Lambda_4 ~ Lambda_D + <V(Phi)>_K,
  couplings as overlap integrals over K.
- Effective 4D sectors (section 2.7) include
  L_int = (beta / M_*) Phi T^mu_mu.
- Consistency (section 2.9): stability, ghost freedom, Newtonian limit
  at r >> r_s, fifth-force / GW / cosmological bounds.

## Ansatz — with the assumption flagged, not smuggled in

The skeleton uses a 4D FLRW sector times compact K, with Phi taken
homogeneous at background level. FLAG: whether the manuscript states
Phi-homogeneity at background level is NOT established from the
section summaries in capture 055; it is an assumption of this skeleton,
to be checked against the monograph text before any Step B run.
If the manuscript does not state it, Step B must either justify it
or carry the inhomogeneity through — it cannot be assumed silently.

## Symbolic Friedmann form (coefficients NOT derived here)

Varying the six terms and reducing over K gives, in schematic form
only — every K-dependent coefficient is an explicit K-average, and
no coefficient is given a number in this file:

  H^2(a) = (8 pi G_4 / 3) * [ rho_M(a)
           + rho_Phi^Kavg(a) + rho_Q^Kavg(a)
           + rho_KK^Kavg(a) + rho_Lambda,eff ]

where:
- rho_M comes from S_M (ordinary matter, as reduced over K).
- rho_Phi^Kavg comes from S_Phi, including the L_int coupling sector;
  its a-dependence is carried symbolically as <...>_K, not as a power law.
- rho_Q^Kavg comes from S_Q; its content is whatever the Q sector
  contributes after reduction — NOT assigned a form here.
- rho_KK^Kavg comes from S_KK (the KK tower / internal-curvature
  contribution, including Lambda_4's <V(Phi)>_K piece).
- S_G + S_L supply the Einstein-Hilbert structure and the bulk
  Lambda_D piece inside rho_Lambda,eff; the Gauss-Bonnet term's
  4D contribution is carried as part of the K-averaged sector terms
  and is NOT expanded to a specific a-power here, because that
  expansion depends on the K reduction, which is unspecified.

What this skeleton does NOT do: it does not derive the numerical
coefficients, does not assign rho_Phi or rho_Q a scaling with a,
and does not reproduce the textbook-Friedmann mapping used in
EXP-001/002/003. Replacing that mapping with a derived one is the
whole point of the derivation, and it cannot be finished from the
manuscript alone (see the block below).

## Continuity identities each sector must satisfy

For the skeleton to be a derivation rather than a parametrization,
each sector's density and pressure must obey the continuity identity
that follows from its own variation (covariant conservation of its
stress-energy, as reduced over K), and the sum must satisfy the
section 2.9 conditions: m_n^2 >= 0, Z_Phi > 0, ghost freedom, and
the Newtonian limit at r >> r_s. A Step B run that violates any of
these, or that introduces a sector term only to repair the age,
fails the test stated in chat — even if its numbers land.

## What slower past expansion must look like, in symbols

Measured targets (unchanged from the scope):
- Pantheon+ baseline: chi2 1757.22 vs LCDM 1758.97, at H0 = 73,
  tau = 31.7 Gyr (EXP-001 Reading 2).
- Corrected age: 11.99 Gyr at tau = 31.7 Gyr; gap to ~13.8 Gyr
  about 1.8 Gyr. The 9.71 Gyr figure stays invalidated (grid
  truncation artifact).
- EXP-003 smoothness: any derived H(z) must stay percent-level
  smooth across the supernova range; delta_res is NOT the clock
  correction (constant: degenerate; oscillatory at amplitude 0.5:
  excluded at every scanned period, chi2 3798-14072).

At fixed H0, more age means a smaller H(a) in the past (a < 1)
integrated over a, i.e. the total rho(a) in the bracket above must
fall MORE SLOWLY with decreasing a than the EXP-001 mapping gave,
while H(1) stays at 73 and H(z) stays percent-level smooth over
the Pantheon+ range. In symbols, that means at least one of
rho_Phi^Kavg, rho_Q^Kavg, or rho_KK^Kavg must dilute more slowly
than the mapping assumed — and the derivation must show WHICH
sector, from its own variation, not from a fitted exponent.
No sector is claimed to do this. In particular, capture 055
already established that the healthy scalar exchange is attractive
on every healthy K tried, so an age-adding (effectively repulsive
or slow-diluting) effect must come from a sector other than the
healthy scalar — vector, moduli, or Q — and that sector's
derivation is the missing piece, not a re-run of the scalar.

## Shopping list: what Step B still needs

1. A named K (metric g_ab(y), potential V(y), boundary conditions)
   — or an explicit, labeled model realization (see Step B options).
2. Phi-homogeneity checked against the monograph text (flag above).
3. The K-reduction of each sector's density/pressure, with the
   overlap integrals evaluated for the named K — this is what turns
   the schematic bracket into a real H^2(a).
4. A frozen pre-registration for the numerical run (hypotheses, fail
   conditions, Pantheon+ protocol identical to EXP-001) before running.

## Update since the scope: capture 056 is now in hand

The scope noted the next ChatGPT capture in queue was titled
"Calculate RS Geometry" and that its text was not yet in hand.
It is now filed as capture 056 (returned in full 2026-11-03).
What it changes for Step B option 2 (RS realization):
- QGR-REP-015/016 ran the RS realization from 055's plan.
- REP-016 result: the standard RS zero mode (m_D = 0, Neumann)
  has phi_0' = 0, so beta_D = 0 EXACTLY and F = 0 — no antigravity
  from the zero-mode sector.
- The massive KK sector (Bessel profiles) is UNRESOLVED pending
  the coupled eigenproblem and inputs (k, y_c, m_D, Q boundary
  conditions, F background); a stable repulsive branch was NOT
  YET FOUND.
- Consequence: the RS route is no longer "plan only" — it is
  partially run, with the massive sector as its open end. An RS
  cosmology run would still be a model realization in a different
  framework, not a derivation from the D-Vector manuscript, and
  it cannot be started honestly until the massive-sector inputs
  are named.
- This does NOT change the block: a unique numerical H(z) from
  the manuscript alone is still not derivable, because K itself
  is still unnamed in the manuscript.

## Step B choice, unchanged in form, updated in content

1. Minimal S^1 realization (QGR-REP-009, labeled model realization),
   varied across T^n / S^n / CY_n so model dependence stays visible.
2. RS realization — now partially run (056), massive sector open;
   needs its inputs named before any cosmology use.
3. Hold Step B until David names a manuscript K.

No pre-registration is frozen in this skeleton. Step A is algebra,
not a fit; any Step B numerical run gets its own frozen
pre-registration before running.
