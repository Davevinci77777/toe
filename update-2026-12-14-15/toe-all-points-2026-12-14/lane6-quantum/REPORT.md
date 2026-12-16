# Lane 6 — Quantum (2026-12-14): bounded sector posed, D-Vector row still UNPOSED

## Plain answer first

A bounded quantum sector can be posed and checked exactly, and it was:
one free scalar mode in qudit (Fock) truncation, and an SU(2) Gauss-law
constraint algebra in electric truncation, plus the U(1) link test that
shows what finite truncation costs. Every frozen predicate passed,
including the failures predicted in advance.

That does **not** move the monograph's quantum row off UNPOSED. The grade
rule was frozen in `SPEC.md` before any code: the row moves only if the
sector is derived from the D-Vector construction. It is not — no internal
geometry `K`, no derived mode frequency or gauge group, no gravity
constraints, no path-integral measure. **Bounded adjacent sector:
BOUNDED-POSED and checked. D-Vector quantum row: UNPOSED, unchanged.**

## Execution

- `SPEC.md` frozen and hashed first (SHA-256
  `e8fd2a901accd87605d99b3e51e5422e8bebdbf822e0cd295856401d5a48a3f9`),
  including the census challenge (canonical Dirac, BRST/BV, measure
  construction, constructive QFT, algebraic QFT/spectral triples,
  loop/spin-network, tensor networks, lattice Hamiltonian, Fock
  truncation, finite Weyl pairs — and why only the last three can be
  posed from text actually held).
- One run, `lane6_quantum.py`, exit 0, empty stderr, runtime 0.684 s,
  single-threaded BLAS, max matrix 216×216, Yang–Mills untouched.
  HDQA `qudit.py` imported, not copied (`Qudit`, `shift_operator`,
  `weyl_residual`, `is_unitary`). Deterministic, seed null.
  Classical simulation only. Registers in `qudit_register.json`;
  complete output in `run.log` and `results.json`.
- No predicate, threshold, window, or definition was changed after the
  run. Small-`d` spectral failures below are reported as run.

## Mathematics

### (a) One scalar/KK mode, `d` Fock levels (`hbar = omega = 1`)

| d | commutator defect norm | coherent (α=1) defect | H_xp first-5 error | spurious level |
|---:|---:|---:|---:|---:|
| 2 | 2.0 | 1.000e+00 | window not formable | 0.5 |
| 3 | 3.0 | 6.000e-01 | window not formable | 1.0 |
| 4 | 4.0 | 2.500e-01 | window not formable | 1.5 |
| 5 | 5.0 | 7.692e-02 | 1.0 | 2.0 |
| 8 | 8.0 | 5.839e-04 | 1.0 | 3.5 |
| 9 | 9.0 | 8.212e-05 | 0.5 | 4.0 |
| 10 | 10.0 | 1.014e-05 | 8.88e-16 | 4.5 |
| 16 | 16.0 | 4.501e-12 | 8.88e-16 | 7.5 |
| 32 | 32.0 | 1.432e-33 | 8.88e-16 | 15.5 |

- `[a,a†] = I − d|d−1><d−1|` exactly at every `d` (residuals
  0 to 1.61e-14). The defect's operator norm is `d` — it **grows**; it
  does not converge to zero. This is not a numerical shortcoming: the
  trace of any finite commutator is 0, so `[x,p] = iI` is impossible at
  every finite `d` (trace computed 0 at every `d`, up to 4.44e-16).
  Convergence is only state-local and fixed-window: the α=1 coherent
  defect falls to 1.432e-33 at `d=32`.
- Positivity: `H_N = a†a + 1/2` and `H_xp = (p_d² + x_d²)/2` both have
  minimum eigenvalue 0.5 at every `d` tested. No ghost in this sector —
  which says nothing about metric/Lovelock ghosts.
- Definition dependence, stated not hidden: `H_N` spectrum is exactly
  `n+1/2`, trivially, by construction. `H_xp`, built from the truncated
  `x,p` themselves, has `n+1/2` for `n < d−1` plus one **spurious top
  level at `(d−1)/2`**, dropped into the middle of the spectrum
  (max error vs that prediction 7.11e-15). The fixed first-5 window is
  therefore wrong by 1.0 at `d=5,8`, by 0.5 at `d=9`, not formable at
  `d<5`, and exact only from `d=10` — exactly the frozen prediction.
  Anyone reading masses off a truncated `x,p` Hamiltonian without this
  check reads a fake state.
- Finite Weyl pair (HDQA module): `ZX = ωXZ` residual ≤ 9.36e-16,
  `X,Z` unitary at every `d`. That is what a finite-dimensional
  canonical pair can be; the Heisenberg commutator cannot.

### (b) Gauge constraints in finite truncation

SU(2) trivalent vertex, three outgoing links, electric basis,
`G_a = Σ J_a^(link)`, `H_E = ½ Σ C2(link)`:

| jmax | link d | total dim | closure residual (max) | physical dim (predicted) | physical H_E spectrum |
|---:|---:|---:|---:|---:|---|
| 1/2 | 3 | 27 | 0.0 | 4 (4) | 0, 0.75×3 |
| 1 | 6 | 216 | 3.79e-15 | 11 (11) | 0, 0.75×3, 1.75×3, 2×3, 3 |

- Constraint closure `[G_a,G_b] = i ε_abc G_c` is **exact** in electric
  truncation (block-diagonal in `j`), unlike the oscillator commutator.
- `G²` positive semidefinite (min eigenvalue 0.0 and −1.33e-15; first
  nonzero 0.75 in both). Physical dimensions 4 and 11 match independent
  singlet counting, and they **grow with the truncation** — there is no
  continuum physical Hilbert space in this lane.
- `[H_E, G_a] = 0` residuals 0.0; physical spectrum max error 0.0
  against the frozen prediction. Honest weakness: this is the easy
  direction. `H_E` is diagonal in `j` and commutes link by link; no
  magnetic/plaquette term was present to threaten the constraint.
- Negative control detected: `G_z` scaled by 1.01 gives closure
  residuals 0.0367 (jmax=1/2) and 0.1643 (jmax=1), above the frozen
  1e-3 bar. The detector can fail.
- U(1) link cost (`L = 1,2,3,5`): the truncated shift obeys `[E,U] = U`
  exactly (residual 0.0) but `U†U = I − |L><L|`, unitarity defect norm
  1.0 at every `L`; the cyclic HDQA shift is unitary but its wrap-around
  commutator defect is `2L+1` = 3, 5, 7, 11. No finite truncation keeps
  both the algebra and unitarity of the link operator. That is the price
  list any future magnetic term must pay openly.

## Theory — what scheme this is, and what remains unposed

This corresponds to **no `S_Q` scheme in the monograph**, because there
is none to correspond to: `S_Q` is named with no functional (§2.8);
Part VII/XVII state metric brackets, `H_A|Ψ⟩ = 0`, and
`Z = ∫ Dg DΦ DΨ / Vol(Diff) e^{iS_TOE/ħ}` with no measure, gauge fixing,
regularization, Hilbert space, or constraint algebra.

- Sector (a) is canonical quantization of **one mode** of the explicitly
  written free massive scalar (§2.6, §11.4), conditional on a fixed
  background, a normalizable internal eigenmode, and standard positive
  kinetic sign, then Fock-truncated. `omega` is supplied, not derived;
  a field is infinitely many such modes, and interactions, backreaction,
  and the scalar's matter coupling are absent.
- Sector (b) is a Hamiltonian lattice-style electric truncation of a
  representative SU(2) vertex. SU(2) is not derived from any D-Vector
  geometry; there is no plaquette, spatial lattice, fermions, or
  continuum limit.
- Finite Hermitian Hamiltonians evolve unitarily inside their truncated
  spaces by construction; that is not a unitarity result for the theory.
- Still unposed, in full: the `S_Q` functional or an explicit statement
  that quantization is of the classical action by a named scheme; the
  gravitational Hamiltonian/momentum constraints themselves (whose
  algebra in general relativity has structure functions, not the
  constants checked here); measure, gauge fixing, regularization and
  renormalization; ghost/positivity analysis of the Lovelock metric
  sector; black-hole entropy and vacuum structure named in §2.8;
  classical-spacetime emergence beyond expectation-value notation.

## Failures, kept

No frozen predicate failed. The physical truncation failures the spec
predicted all occurred and are the result, not blemishes to hide:
commutator defect norm `= d` (diverging, not converging); spurious
`H_xp` level at `(d−1)/2`; first-5 window errors 1.0 / 1.0 / 0.5 at
`d = 5 / 8 / 9` and no window at `d < 5`; U(1) unitarity-vs-algebra
tradeoff at every `L`; physical dimension truncation-dependent (4 → 11).

## Exact wall, and the relay

**Wall:** quantization cannot be posed for a theory whose classical
construction is not yet fixed. Without one explicit `K` with background,
flux/orbifold data and scalar coupling, there is no mode spectrum to
quantize, no derived gauge group whose Gauss law to impose, and no
gravitational constraint functionals to close. Qudit truncation is ready
and checked as an instrument; it has nothing D-Vector-specific to
truncate yet.

**Relay (exact problem, for David to carry to ChatGPT/Copilot if he
chooses):** "D-Vector quantum sector: `S_Q` has no functional; metric
brackets, `H_A|Ψ⟩=0`, and `Z=∫DgDΦDΨ/Vol(Diff)e^{iS/ħ}` are stated
without measure, gauge fixing, Hilbert space, or constraint algebra.
Checked bounded instrument: one free scalar mode in Fock truncation
(`[a,a†]=I−d|top><top|`, defect norm `d`, spurious `x,p`-Hamiltonian
level `(d−1)/2`, fixed-window exactness only from `d≥2K`) and an SU(2)
electric-truncation Gauss algebra (closure exact, physical dims 4 at
jmax=1/2 and 11 at jmax=1, no magnetic term). Question: given no
explicit internal geometry yet, is there any quantum statement about
this theory — beyond a free mode on an assumed background — that is
honestly posable now, and if so what are its Hilbert space, operators,
and constraints in full?"

**Fix / way to fix:** (1) David's word on one explicit `K` and background
(the other lanes' construction), which fixes the scalar/KK mode spectrum
and gauge group; (2) a named scheme decision — canonical, lattice
Hamiltonian, or path integral with a stated regularization — also his;
(3) then this lane's checked truncation instrument runs on derived
`omega` values and the derived group, with a magnetic term and its
truncation cost stated, before any gravity-constraint claim is attempted.

Nothing was pushed or sent. Originals untouched; this lane is an addition.
