# S_TOE -> H(z): Step A derivation, worked (2026-11-16, at David's "now solve")

Status: Step A COMPLETE as algebra + baseline analysis. No Step B run made.
Step B (any numerical realization) still requires David's choice among the
scope's three options, and its own frozen pre-registration before running.
Scope: ~/workspace/harness/stoe_hz_scope_2026-11-03.md
Skeleton: ~/workspace/harness/stoe_hz_stepA_skeleton_2026-11-03.md

## A1. Monograph checks (against the held Oct 15 copy, 27bca241...)

- Six-term action verified character-identical at lines 4265 and 4450:
  S_TOE = S_G + S_L + S_KK + S_Phi + S_M + S_Q.
- Phi-homogeneity at background level: NOT stated in the monograph.
  The only "homogeneous" occurrence is "homogeneous spaces" (K examples).
  The skeleton's assumption flag is CONFIRMED: homogeneity is an assumption
  the derivation brings, to be justified or carried — never smuggled.
- The monograph contains NO FLRW / Friedmann / scale-factor language.
  Its background cosmology is never written. EXP-001's H(z) was imported
  textbook Friedmann laid over the action; this derivation is a
  construction, not an extraction.
- Sectors are defined by role (sec. 2.2): S_G geometric gravity (explicit
  integral in text), S_L Lovelock corrections, S_KK dimensional reduction
  and geometric gauge emergence, S_Phi bulk scalar dynamics of the
  D-Vector sector, S_M matter, S_Q "the quantum geometric completion
  program." No explicit integral forms found under S_Phi= / S_Q= notation
  in this copy (Gmail plain-text glyph caveat stands; one more pass owed
  inside the derivation before this is final).

## A2. The baseline being replaced (EXP-001 Reading 2 mapping, as coded)

E^2(z) = OMB (1+z)^3 + OMSEC * [ f_DM(t) (1+z)^3 + f_DE(t) ] / 1.1,
OMB = 0.049, OMSEC = 0.951, f_DM = exp(-t/tau), f_DE = 1.1 - f_DM,
t = sector clock, t0 = 37.48 Gyr at tau = 31.7 Gyr, H0 = 73.
chi2 = 1757.22 vs LCDM 1758.97 (Pantheon+). Corrected age 11.99 Gyr.

## A3. Where the age actually sits (baseline analysis, run 2026-11-16)

Replicated the R2 factory on a fine grid (z to 1100 + analytic tail);
total age reproduces 11.98 Gyr (record: 11.99). Band split:

  R2:   age z<2.3 = 9.71 Gyr | age z>2.3 = 2.28 Gyr | total 11.98
  LCDM: age z<2.3 = 10.11 Gyr | age z>2.3 = 2.63 Gyr | total 12.74 (at H0=73)

Cross-check: R2's z<2.3 band alone is 9.71 Gyr — the invalidated EXP-001
figure was exactly the truncated band. The truncation story re-verified
from inside the numbers.

Requirement, stated as resistance:
- Shortfall vs the scope's frozen target (13.8 Gyr at H0 = 73): 1.82 Gyr.
- Note for the helm: at H0 = 73, LCDM itself gives 12.74 Gyr; 13.8 is the
  low-H0 (Planck) age. The frozen target asks the TOE to beat LCDM's age
  at the same H0 by ~1.06 Gyr, and its own current value by 1.82 Gyr.
  The target stands as frozen; this note only makes its shape visible.
- If ALL extra age came from z > 2.3 (invisible to Pantheon+): the tail
  must grow 2.28 -> 4.09 Gyr (x1.80), i.e. early H lower by ~x0.75
  (matter-era scaling). R2's early H is HIGH because its effective
  high-z matter density is Om_eff = 0.436 vs LCDM's 0.315 — the mapping
  puts more weight in the diluting piece early. Whether the ACTION does
  that is precisely what Step B must derive, not assume.
- If ALL came from z < 2.3: SN-band age x1.19 — that band is what the
  distances measure; chi2 headroom over 1757 is ~10. The EXP-003 variable
  sweep already showed this band cannot yield the age without breaking
  the fit. The age, if it exists in this theory, lives mostly at z > 2.3.

## A4. Sector-by-sector direction analysis (from the action's own terms)

1. S_Phi, homogeneous scalar (assumption flagged in A1):
   rho_Phi = (1/2) Phi_dot^2 + V_eff, p_Phi = (1/2) Phi_dot^2 - V_eff,
   continuity Phi_ddot + 3H Phi_dot + V' = (coupling, see 2).
   A past-displaced, potential-dominated Phi ADDS past density, raising
   past H and REDUCING age. Wrong direction for the tail problem, unless
   Phi sat nearer its minimum early and displaced late (see 2).
   Manuscript vacuum conditions V(Phi_0)=0, V'(Phi_0)=0, V''(Phi_0)>0 pin
   the minimum, not the history. No age claimed from this sector alone.

2. S_Phi coupling, L_int = (beta / M_*) Phi T^mu_mu (sec. 2.7):
   The trace coupling makes Phi's effective minimum track the matter
   density as it dilutes — a manuscript-supplied mechanism by which the
   Phi contribution can GROW at late times instead of diluting. Direction
   (age-adding vs age-removing) depends on the sign of beta and the form
   of V; neither is fixed in the held text. NAMED as a live route,
   direction indeterminate until beta and V are supplied from his material.

3. S_KK / moduli — G_4(a) (sec. 2.6: G_4 ~ G_D / Vol(K)):
   If Vol(K) was smaller in the past and grew, G_4 was smaller in the
   past, so H^2 = (8 pi G_4(a) / 3) rho was lower at fixed densities —
   age-adding in BOTH bands, strongest where H is largest. This is the
   only route whose natural home is the early universe (the tail).
   Price: G_4 variation is bounded by sec. 2.9's own conditions (BBN /
   fifth-force / GW bounds live there as consistency requirements);
   a ~25% early-H reduction is far outside standard G-variation bounds,
   so this route alone likely cannot carry the full 1.82 Gyr either.
   It needs K and a moduli potential — neither in the held text.

4. S_KK internal curvature: enters H^2 as an a^-2-weighted term whose
   sign follows R_K. Fast-diluting; mostly early; secondary leverage.

5. S_Q: named a "program" in the held text, no Lagrangian to vary.
   The derivation cannot extract an H(z) contribution from a sector
   that has no written form. If routes 2-4 fail under their bounds,
   S_Q's missing form IS the missing piece — stated as a dependency,
   not as a defect report: the fix is the sector's own equations,
   which are David's to supply or to commission.

## A5. Step A conclusion

The derivation question is now sharp, and it is not the question the
mapping answered:
  Does S_TOE's own early-time composition — Phi history under the
  trace coupling, moduli-set G_4(a), internal curvature — give an
  effective high-z density BELOW the mapping's 0.436, toward or past
  LCDM's 0.315, without breaking the sec. 2.9 bounds or the SN fit?
Every route's missing input is named in A4. None is a fitted exponent;
each is a piece of the manuscript not yet supplied or a realization
choice (K) that is David's.

## Step B fork (unchanged from scope; stakes sharpened by A3)

1. Minimal S^1 realization (labeled model realization), varied across
   T^n / S^n / CY_n so model dependence stays visible.
2. RS realization (partially run in capture 056; massive sector open).
3. Hold Step B until David names a manuscript K.

Any Step B run gets a frozen pre-registration first (Pantheon+ protocol
identical to EXP-001; fail conditions stated in advance).
