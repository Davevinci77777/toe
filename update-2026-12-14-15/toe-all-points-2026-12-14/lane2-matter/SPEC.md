# Lane 2 MATTER — compact spec (2026-12-14, exploratory, written before runs)

## Census-challenge (before freezing)
Families for chiral matter, checked across fields: (a) plain Dirac on spin K
[GAUGEC-001: dead for screened candidates]; (b) flux-twisted Dirac/Dolbeault
on tori (algebraic geometry); (c) spin-c on homogeneous non-spin spaces
(CP2); (d) orbifold projections; (e) CY Euler characteristic / bundle
cohomology; (f) G2 / F-theory / intersecting-brane; (g) domain-wall /
lattice-Dirac (numerical analysis); (h) TDA/topology-only counts.
Computable exactly in seconds with stated data: (b),(c),(d) + SM anomaly
arithmetic + magnetized-T2 overlaps. (e)-(g) need an explicit K/bundle the
monograph does not supply — logged as walls, not silently dropped. (h) gives
no representations.

## Claim tested
Explicit flux/spin-c/orbifold data can give net chiral index 3 exactly —
and whether index 3 alone equals "3 SM generations" (it must also carry
representations, hypercharges, anomalies, Yukawas).

## Predicate / metric / threshold
1. T2 line bundle degree M: index = M exactly (Atiyah-Singer: ch(L)*Ahat,
   Ahat(T2)=1). Pass if M=3 gives 3.
2. (T2)^3 fluxes in [-6,6]^3 \ {any 0}: enumerate product=+3 triples
   classically; qudit-encoded register (d=13, 3 qudits, classical state
   vector) must return identical count/set.
3. CP2 canonical spin-c (=Dolbeault) twisted by O(k), k in [-8,8]:
   index from Todd integral must equal (k+1)(k+2)/2 exactly (Fractions);
   record k with index 3 AND the SU(3)-isometry representation of H0.
4. T2/Z2, even flux M in {2,4,6,8,10}, symmetric phases, zero Wilson
   lines: reflection j->-j mod M projection; even/odd counts from explicit
   projector trace; check even+odd=M.
5. SM one-generation anomaly arithmetic (Fractions, left-handed Weyl):
   SU3^3, SU3^2U1, SU2^2U1, U1^3, grav^2U1 all exactly 0; SU2 doublet
   count even. This tests an ASSUMED spectrum only.
6. Yukawa toy: single magnetized T2 (tau=i, zero Wilson lines), Landau
   zero modes fluxes 3,3,6; orthonormality error <1e-6 required before
   reporting triple overlaps int psi_i^3 psi_j^3 conj(psi_k^6); report
   per-Higgs-mode singular values/ratios. Exploratory, no SM fit.

## Null / fail
Nulls: M=0 T2 index 0; flux triples product 0 excluded; plain (untwisted)
CP2 spin Dirac undefined (non-spin); anomaly check rerun with one hypercharge
perturbed (1/6->1/5) must FAIL nonzero. Fail = any exact identity mismatch,
qudit != classical, orthonormality >=1e-6 (then overlaps withheld).

## Boundary / stop
No claim that any candidate is the monograph's K; monograph specifies no
K, bundle, flux integers, brane stacks, or Wilson lines (15.3 mentions
"internal gauge flux" without data). Classical qudit simulation only, no
quantum/speedup claim. Seconds-scale, stop after these six items.
Grade rule: matter row moves only if ONE construction gives index 3 +
SM representations + hypercharges + anomalies together.
