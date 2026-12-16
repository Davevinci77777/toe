# Lane 7 — Predictions / action consistency — REPORT (2026-12-14)

Proposal/audit only. Nothing here is David's decision, originals preserved,
no push/outbound, Yang–Mills untouched. Spec (`SPEC_FROZEN.md`, with
census-challenge) was frozen before the run. Numbers only for explicit
bounded candidates; no number is assigned to "the theory" in general.

## Plain answer
The action can be settled on paper as a proposal (below) — the inconsistency
is bookkeeping, not physics, except for one real omission: the scalar–matter
coupling appears in the text but in **no** term list. On predictions, the
bounds kill exactly two explicit branches and no more: (1) an **unscreened
universal scalar** doing any relevant galactic work is dead by Cassini by
thousands of sigma, for every kpc scale; (2) the **472.3 GeV KK point** fails
the held frozen >10 TeV bar by 21.2×. Torsion balances, MICROSCOPE, and
GW170817 do **not** do the killing here — using them that way would be the
wrong instrument at the wrong range, and this lane shows why in numbers.
Screened/dark-only/nonlocal/free branches are not killed; they are unposed.

## Execution
`lane7_bounds.py`, exit 0, empty stderr, ~1.2 s, pure arithmetic + a d=24
register (YM Stage 2b running throughout, low RAM respected). Outputs:
`results.json`, `qudit_register.json`, `run.log`, `run.err` (empty).
Qudit register (held `athena_hdqa/core/qudit.py`): d = 24 cells
(6 r_s × 4 f), uniform amplitudes, diagonal phases encoding
log10(alpha(r_s)/bar); diagonal/shift/phase operators unitary, Weyl residual
1.246e-15, phase round-trip max error 8.882e-16, probabilities unchanged,
classical-baseline hash recorded in `qudit_register.json`. Classical
simulation, encoding integrity only — no quantum hardware, speedup, or
physical evidence claimed. Execution success is not theory validation.

## Mathematics

### 1. Action variants (monograph `27bca241…e964.md`, 6,862 lines)
| Variant | Terms | Line refs |
|---|---|---|
| 6-term | S_G+S_L+S_KK+S_Φ+S_M+S_Q | 207–213 (§2.2), 592–593, 4037–4043, 4265, 4450 |
| 4-term | S_G+S_L+S_Φ+S_M | 2566–2571 (§11.2) |
| 5-term | S_G+S_L+S_Φ+S_M+S_Q | 6527–6528 (Appendix A.2) |

Supporting facts, exact:
- S_Q: 10 mentions, no functional anywhere; §2.8 (407–434) calls it "the
  quantum completion program" and then writes a path integral over
  e^{i S_TOE/ħ} (also 6085–6095) — if S_Q is a summand inside S_TOE, the
  quantization of S_TOE contains its own quantization. Undefined/circular.
- S_Φ explicit and **free**: −½∫√−g_D[(∇Φ)²+m²Φ²], lines 353–361 and
  2626–2635; r_s = 1/m_0 at 377. S_M Dirac integral 389–396; S_M(Ψ_D) 2638.
- The coupling L_int = (β/M_*) Φ T^μ_μ (3549–3551) and γ_eff(β/M_*, N_KK, …)
  (5013–5019) appear in **none** of the three term lists. This is the one
  substantive omission: as listed, the scalar is unsourced.
- Gauss–Bonnet minus sign lost at 287, 1148, 2602 (§11.3), 5513; correct
  R²−4R_AB R^AB+R_ABCD R^ABCD at 641, 4088, 4303, 4503, 6553. Only the
  correct combination is Lovelock/second-order.
- Normalization slot: S_G carries 1/(2κ_D²), S_L carries bare α_GB — whether
  α_GB absorbs κ_D is unspecified; dimensions of α_GB follow from that choice.

### Proposed ONE consistent list (proposal, not David's decision)
Classical D-dimensional action, on stated K/flux/boundary data:

  S_D[g_AB, Φ, Ψ_D] = S_G + S_L(correct GB) + S_Φ + S_M + S_int
                      [+ S_bdy/flux/brane iff the chosen K has them]

- **S_int is an explicit slot that must be chosen once**: either (a) universal
  conformal coupling, S_M evaluated on A(Φ)²g (then S_int is not separate), or
  (b) the literal (β/M_*)∫√−g Φ T, or (c) β = 0 stated. Not all three by turns.
  Lane-7 numbers show (a) unscreened is dead and (c) sources nothing, so the
  live choices are screening, dark-sector-only, or a different sector — that
  choice is David's / the construction lanes', not made here.
- **S_KK is a reduction map, not a term**: S_eff,4 ≡ R_K(S_D) — insert the
  metric ansatz, mode-expand, integrate over K, truncate at a stated level.
  No-double-counting rule: every 4D term has exactly one provenance —
  graviton/gauge fields/moduli/KK towers ← S_G+S_L; scalar modes ← S_Φ;
  fermions ← S_M; scalar forces ← S_int. "S_KK" may be kept as a *label for
  the output tower sector of R_K*, never added to S_D.
- **S_Q is a procedure, not a summand**: Q(S_D), e.g. Z = ∫Dg DΦ DΨ e^{iS_D/ħ},
  until a measure/gauge-fixing/regularization (or an explicit extra
  functional) is written. This matches §2.8's own path integral.
- Still-unspecified slots, marked not filled: K and its data, V(Φ) beyond
  m²Φ² (screening needs more), α_GB value/normalization, β/M_*, stabilization,
  boundary/flux terms, quantization scheme.

### 2. Bounded-candidate numbers (run output, `results.json`)
C1 unscreened universal scalar-tensor, V = −(GM/r)(1+α e^{−r/r_s}),
r_s ∈ {0.5,1,3,10,30,100} kpc (held SPARC bounds), f = required
extra/baryonic acceleration ∈ {0.1,1,2,5}. Exact: extra/Newtonian =
α e^{−x}(1+x), so **α ≥ f anywhere** and α(r_s) = f·e/2. Frozen generous
lane bar α_max = 1e-4 (not a quoted limit). All 24 cells FAIL:

| f | α best case | × bar | α(r_s) | γ−1 (best) | Cassini | slip η(r_s) |
|---|---|---|---|---|---|---|
| 0.1 | 0.1 | 1,000 | 0.1359 | −0.1818 | −7,906σ | 0.9048 |
| 1 | 1 | 10,000 | 1.3591 | −1.0000 | −43,479σ | 0.3333 |
| 2 | 2 | 20,000 | 2.7183 | −1.3333 | −57,972σ | 0.0000 |
| 5 | 5 | 50,000 | 6.7957 | −1.6667 | −72,465σ | −0.4286 |

Cassini γ−1 = (2.1 ± 2.3)e-5 (verified by search this session:
https://pubmed.ncbi.nlm.nih.gov/14508481/). Even a 10% galactic effect,
unscreened and universal, is dead by ~7,900σ; convention factors of order
unity cannot move this. r_s does not enter the α requirement at all.
Slip: η = (1−f/2)/(1+f/2) at r_s, lensing (Φ+Ψ)/2 = Φ_N at leading order —
i.e. this branch predicts dynamics enhanced while lensing sees baryons only,
η = 1/3 at f = 1, sign-flipped Ψ at f = 5. No lensing data were run in this
lane, so that is a stated prediction/tension, not a measured kill; Cassini
already kills the branch. Cosmological (Mpc) slip bounds were deliberately
NOT applied to a kpc exponential.

Why the obvious instruments do not bite (computed):
- Lab/solar inverse-square *shape*: deviation |e^{−x}(1+x)−1| at 1 AU is
  4.701e-17 (0.5 kpc) down to 1.175e-21 (100 kpc); at 50 µm far smaller.
  A kpc force locally rescales G; Eöt-Wash (tens-of-µm scale, approximate,
  search-checked) constrains neither this scalar nor the KK length below.
- MICROSCOPE η(Ti,Pt) = [−1.5 ± 2.3 ± 1.5]e-15 (search-verified) does not
  kill C1: a universal conformal coupling preserves weak EP for test bodies.
  The literal trace coupling C2 is EP-vulnerable in principle, but no
  composition factor is derived here, so no EP number/verdict is claimed.

Scales: m_0c² = 1.279e-26 eV (0.5 kpc) … 6.395e-29 eV (100 kpc);
M_c/m_0 = 3.693e37 … 7.386e39. One unwarped K does not naturally supply a
kpc lowest mode and a sub-TeV KK/gauge scale; that hierarchy needs a
mechanism (warp/near-zero mode/separate sector), currently unspecified.

C5 KK at FORCES-003 point: M_c = 472.3 GeV, frozen bar >10 TeV, short by
21.173× — FAIL (the held result; κ not re-litigated). Order-of-magnitude
length ħc/M_c = 4.178e-19 m (real-K eigenvalue factors excluded, stated),
~1.2e14 times below a 50 µm lab scale, so short-distance gravity is silent;
mode frequency 1.142e26 Hz. No generic LHC exclusion is asserted
(model-dependent: gauge vs graviton vs fermion KK differ).

C6 GW, minimal compact reduction: tensor zero mode c_T = c and μ_leak = 0
by construction (compact K, normalizable zero mode — leakage is a
noncompact/brane phenomenon, not this ansatz), consistent with GW170817's
−3e-15…+7e-16 (search-verified: https://dcc.ligo.org/P1700308/public).
Massive-extra-mode dispersion at 100 Hz: v_g/c−1 = −4.782e-28 (0.5 kpc) …
−1.196e-32 (100 kpc), magnitude only, amplitude unspecified, so GW170817
is not claimed as a test of that mode. KK modes at 1.142e24 × 100 Hz are
kinematically closed to LIGO-band sources. Illustrative only (not bounds):
1%/10% amplitude loss over 40 Mpc would need μ_leak = 2.51e-4 / 2.63e-3
per Mpc. Gauss–Bonnet c_T shift: undefined without α_GB + background.
Conclusion: this candidate predicts **no observable GW leakage/dispersion**;
the monograph's measurable-leakage language (e.g. lines 1586+, 3435+) is
not supported by its own compact ansatz at these scales.

Undefined, no invented numbers: C0 free scalar (no force, no sourced
profile); C3 screened/dark-only/nonlocal (not in the text as written —
quadratic potential, no screening); C4 saturating V_∞²(1−e^{−r/r_s}) profile
(defines no Ψ, so α/slip undefined; per validation it does not follow from
the Yukawa potential).

## Theory
Grade, branch by branch: **action bookkeeping — SETTLEABLE as proposed,
one substantive slot (S_int) exposed; C1 unscreened universal scalar —
FAILED (Cassini); C5 472.3 GeV KK point — FAILED held frozen bar;
C6 minimal GW — consistent but predicts nothing observable; C0 — inert;
C2/C3/C4 and GB c_T — NOT ESTABLISHED / UNPOSED.** Independent predictions
overall remain NOT ESTABLISHED, now with two branches honestly closed and
the surviving doors named: screening with a written V(Φ)/coupling,
dark-sector-only coupling (which then owes an account of rotation),
distributed/nonlocal or non-scalar sector, warped/hybrid K for the scale
hierarchy. Nothing was rescued by changing the theory to fit a bound.

## Exact wall + relay-ready problem
Wall: the monograph's scalar, as written, is either unsourced (term lists)
or, with its own L_int read unscreened/universal, excluded by Cassini by
≥1,000× a generous bar at any kpc r_s; and m_0 = 1/r_s sits 10^37–10^39
below the KK scale of the same K. No screening mechanism, V(Φ), coupling
choice, or warp/near-zero-mode construction is specified, so no further
prediction number is well-posed.

Relay (for ChatGPT/Copilot/Gemini, verbatim-ready): "D-Vector lane 7,
2026-12-14. Given S_D = S_G+S_L(GB)+S_Φ[−½((∇Φ)²+m²Φ²)]+S_M+S_int on
M_4×K, r_s=1/m_0 in 0.5–100 kpc: unscreened universal S_int requires
fifth-force α ≥ f (f = extra/baryonic galactic acceleration), γ−1 =
−2α/(1+α), dead vs Cassini (2.1±2.3)e-5 even at f=0.1 (−7,906σ); slip
η(r_s)=(1−f/2)/(1+f/2), lensing unenhanced. KK point 472.3 GeV vs >10 TeV
bar; M_c/m_0 ~ 10^37–10^39. Question: write ONE explicit escape —
screening V(Φ)+coupling with solar-system suppression ≥10^4 in α while
keeping kpc f~1, OR dark-only/nonlocal/non-scalar sector, OR warped
near-zero mode — with the action term, the sourced profile (does it
saturate like V_∞²(1−e^{−r/r_s}) or not?), slip η(r), and c_T. No verbal
mechanism without the term and the numbers."
