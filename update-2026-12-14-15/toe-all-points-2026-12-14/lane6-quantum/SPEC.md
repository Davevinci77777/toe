# Lane 6 — Quantum: bounded qudit sector, frozen spec (2026-12-14)

Frozen before any code was written or run for this lane. Analytic
expectations below are derivations to be tested, not run results.

## Claim under test

The monograph's quantum row is UNPOSED (TOE_VALIDATION_2026-12-14, row 7):
`S_Q` is named with no functional (§2.8), canonical brackets
`[g_AB, pi^CD] = i hbar ...` and constraints `H_A |Psi> = 0` are stated
(Part VII §7.2–7.3, Part XVII §17.1), and a path integral
`Z = ∫ Dg DPhi DPsi / Vol(Diff) e^{i S_TOE/hbar}` is written (§7.4, §17.2)
with no measure, gauge fixing, regularization, Hilbert space, or
constraint algebra.

This lane does NOT quantize that. It poses the largest sector that can be
posed honestly from text actually held, and checks it exactly:

- **(a)** One mode of the explicitly written free massive scalar
  `S_Phi = -1/2 ∫ d^D X sqrt(-g_D) ((∇Phi)^2 + m^2 Phi^2)` (§2.6, §11.4),
  conditional on a fixed background, a normalizable internal eigenmode,
  and standard positive kinetic sign. One such mode is a harmonic
  oscillator of some frequency `omega > 0` supplied from outside
  (the monograph supplies no `K`, so no `omega` is derived here;
  `hbar = omega = 1` by scaling). Truncated to `d` Fock levels = one qudit.
- **(b)** A gauge-constraint algebra in finite truncation: one trivalent
  vertex, three outgoing SU(2) links in the electric basis, link Hilbert
  space `⊕_{j<=jmax} V_j` (one end index only), Gauss generators
  `G_a = sum_links J_a^(link)`, electric Hamiltonian only,
  `H_E = (1/2) sum_links C2(link)` (`g^2 = 1`). Plus the U(1) single-link
  truncation test that exposes what a magnetic/link operator costs.
  SU(2) here is a representative non-abelian constraint algebra; it is
  **not** derived from any D-Vector internal geometry, and there is no
  plaquette, no spatial lattice, no continuum limit.

## Census challenge (before freezing)

Families considered and why they are not this lane: canonical Dirac
quantization of the metric (no ADM split, lapse/shift, or constraint
functionals in the text — nothing to quantize); BRST/BV (no gauge-fixed
action or ghosts defined); path-integral measure construction (no
regularization named); constructive/Euclidean QFT (no interacting
measure to construct); algebraic QFT / spectral triples (no algebra or
Dirac operator on an explicit `K`); loop/spin-network quantization (no
connection variables in the monograph); tensor networks (a numerics
method, not a definition of `S_Q`); lattice Hamiltonian (Kogut–Susskind)
electric truncation — **chosen for (b)** because it is the one family
where a gauge constraint algebra survives finite truncation exactly and
can be checked by exact linear algebra; Fock truncation — **chosen for
(a)** because the free scalar mode is the only quantum object the text
actually determines up to `omega`. Cross-field check: finite Weyl pairs
(quantum information) are included because they state precisely what a
finite-dimensional "canonical pair" can and cannot be.

## Fixed parameters

- (a) `d ∈ {2,3,4,5,8,9,10,16,32}`, one qudit; coherent probe
  `alpha = 1`, truncated and renormalized; fixed spectral window `K = 5`.
- (b) SU(2): `jmax ∈ {1/2, 1}` (link `d = 3, 6`; 3 qudits; total dim
  27, 216). `jmax = 0` is analytic baseline only (dim 1 is not a qudit).
  U(1): electric cutoff `L ∈ {1,2,3,5}` (`d = 2L+1`), one qudit.
- Deterministic exact linear algebra; no randomness, seed = null.
- Classical/analytic baseline: closed-form oscillator spectrum and
  commutator, SU(2) singlet counting by representation theory, U(1)
  shift algebra by hand. Qudit layer: `~/workspace/hdqa/athena_hdqa/core/qudit.py`
  (`Qudit`, `shift_operator`, `phase_operator`, `weyl_residual`,
  `is_unitary`), imported, not copied. Classical simulation only.
- Small matrices only (max 216×216); Yang–Mills untouched.

## Predicates and explicit fail conditions

Tolerances: matrix identities Frobenius residual `< 1e-10`; eigenvalue
comparisons `< 1e-8`; positivity min eigenvalue `>= -1e-8`.

(a1) Commutator defect exact: `[a,a†] = I - d |d-1><d-1|` at every `d`;
     defect operator norm `= d` (prediction: it does **not** go to zero
     in operator norm; trace of any finite commutator is 0, so
     `[x,p] = i I` is impossible at every finite `d`).
(a2) State-local convergence: coherent-state defect expectation
     `d |c_{d-1}|^2` recorded at every `d`, predicted `< 1e-30` at `d=32`.
(a3) Positivity: `H_N = a†a + 1/2` and `H_xp = (p_d^2 + x_d^2)/2` both
     positive at every `d`.
(a4) Spectrum, definition dependence stated not hidden: `H_N` spectrum
     predicted exactly `n+1/2` (trivially, by construction); `H_xp`
     predicted `n+1/2` for `n < d-1` plus one spurious top level at
     `(d-1)/2`. Fixed window `K=5`: sorted first-5 error predicted
     `< 1e-8` iff `d >= 10`, and nonzero below — small-`d` failures are
     reported, not rescued.
(a5) Finite Weyl pair from the HDQA qudit module: `ZX = omega XZ`
     residual `< 1e-10`, `X,Z` unitary, at every `d` tested.

(b1) Constraint closure: `[G_a,G_b] = i eps_abc G_c` residual `< 1e-10`
     at both truncations (electric truncation is block-diagonal in `j`,
     so closure is predicted exact, unlike (a1)).
(b2) Positivity and physical subspace: `G^2 = sum_a G_a^2` positive
     semidefinite; nullity predicted by singlet counting:
     `jmax=1/2 → 4` (000 plus 3 permutations of 0,½,½);
     `jmax=1 → 11` (000; 3× 0,½,½; 3× 0,1,1; 3× ½,½,1; 111).
(b3) Electric dynamics preserves the constraint: `[H_E, G_a] = 0`
     residual `< 1e-10`; physical `H_E` spectrum at `jmax=1` predicted
     `{0, 3/4×3, 7/4×3, 2×3, 3}`; `H_E` positive semidefinite.
(b4) U(1) link cost: truncated (non-cyclic) shift `U` obeys `[E,U] = U`
     exactly but `U†U = I - |L><L|` (unitarity defect norm 1); cyclic
     HDQA shift `X` is unitary but `[E,X] - X` has norm `2L+1`
     (wrap-around defect). Prediction: no finite truncation keeps both.
(b5) Negative control: scaling `G_z` by 1.01 must make the closure
     residual `> 1e-3` — the detector must be able to fail.

Any predicate failing is a reported failure of that predicate. No
threshold, window, or definition may be changed after the run to make a
result pass; corrections, if any, are appended and labeled.

## Grade rule, fixed in advance

- The bounded sector may be called **BOUNDED-POSED** only if Hilbert
  space, operators, Hamiltonian, constraints, and truncation are all
  explicit above and predicates (a1)–(b5) are checked as frozen.
- The monograph's quantum **row** moves off UNPOSED only if the sector
  is derived from the D-Vector construction. It is not: no `K`, no
  derived `omega` or gauge group, no gravity constraints, no measure.
  So the expected honest outcome, stated before running, is:
  bounded adjacent sector posed and checked; D-Vector quantum row
  still UNPOSED. A clean run does not upgrade the row.

## Boundary / stop condition

No gravity quantization, no interacting field theory, no continuum or
`d→∞` claim beyond the fixed-window/state-local statements above, no
unitarity claim for the full theory, no push or outbound communication.
Stop after the frozen predicates, the report, and hashes.
