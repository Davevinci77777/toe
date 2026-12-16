# Lane 2 MATTER — report 2026-12-14

## Grade
**No grade change: matter row stays NOT ESTABLISHED.** But the wall is now
located precisely: getting index 3 is easy and exact in three constructions;
getting index 3 *with SM representations, hypercharges and Yukawas from one
specified construction* is the whole problem, and the monograph specifies
none of the required data (no K, bundle, flux integers, stacks, Wilson
lines; §15.3 says only "topology of (K), together with internal gauge flux").
Index 3 is also an *input choice* in every route below (pick M=3), not a
unique prediction.

## Execution
`lane2_matter.py` exit 0, 0.37 s, empty stderr. Exact integer/Fraction
arithmetic except T2 overlaps (256x256 trapezoid, area 1). Qudits: d=13,
3 registers, seed 0, state dim 2197, classical numpy state vector via
`athena_hdqa/core/qudit.py`; qudit count = classical count = 12, sets equal.
No quantum/speedup claim. Nulls behaved: T2 M=0 index 0; perturbed
hypercharge anomaly check failed nonzero as required.

## Mathematics (exact results)
1. **Magnetized T2**: ind(D_L)=M (Atiyah–Singer, Ahat(T2)=1); M=3 → 3 chiral
   zero modes, h1=0.
2. **(T2)^3**: index=M1M2M3. In [-6,6]^3, nonzero, exactly **12 triples**
   give +3 (3 all-positive: permutations of (3,1,1); 9 with two negatives).
   3 is prime, so one factor must carry the 3 — no distributed origin.
3. **CP2 spin-c** (canonical spin-c = Dolbeault; Todd 1+3H/2+H^2 derived in
   code from c=(1+H)^3, formula from knowledge flagged): ind O(k)=
   (k+1)(k+2)/2 verified exactly k=-8..8. Index 3 only at k=1 and k=-4.
   **Kill:** H0(CP2,O(1)) is the 3-dim (anti)fundamental of the SU(3)
   isometry — if that SU(3) is color, this is ONE color triplet, not three
   generations; k=-4 is its H2 dual. Index 3 ≠ 3 generations. This closes
   the naive CP2 rescue of GAUGEC-001's CP2xS2xS1 candidate as a generation
   counter (product versions inherit the representation problem).
4. **T2/Z2** (even M, symmetric phases, zero Wilson lines, j→-j mod M):
   even/odd = M2:2/0, **M4:3/1**, M6:4/2, M8:5/3, M10:6/4. M=4 even sector
   gives 3 modes, but 1 odd mode must be projected/assigned consistently
   across all sectors.
5. **SM anomalies** (assumed 1 generation, LH Weyl, Fractions): SU3^3,
   SU3^2U1, SU2^2U1, U1^3, grav^2U1 all exactly 0; 4 SU2 doublets (Witten
   OK). Null Y_Q=1/5: 1/30, 1/20, 91/4500, 1/5 nonzero. This validates the
   SM spectrum's arithmetic, NOT its derivation — no construction here
   produced the hypercharges (1/6,-2/3,1/3,-1/2,1).
6. **Yukawa overlaps** (single magnetized T2, tau=i, zero Wilson lines,
   fluxes 3,3,6; orthonormality max err 2.2e-16): selection-rule sparse
   matrices; per Higgs mode singular-value ratios are (1, 0.1234, 0.1234)
   or (1, 1, 0.0303). **Failure at the symmetric point:** two generations
   exactly degenerate in every mode, and there are 6 Higgs modes, not 1.
   Real hierarchy needs Wilson lines/moduli/Higgs selection — more
   unspecified data, and then it is a fit until those are derived.

## Theory
- What follows from brane/bundle data (known class, not monograph):
  stacks of N_a, N_b branes give bifundamental zero modes with multiplicity
  |flux-difference index|; gauge group comes from the stacks/bundle.
- What does NOT follow: the monograph's gauge-from-Killing-isometry claim.
  (T2)^3 isometry is U(1)^6 — the flux route that works for matter
  *abandons* isometry gauge emergence. Matter and gauge rows cannot both be
  claimed from these pieces without a new, explicit hybrid. Also unaddressed
  here and in monograph: tadpole/GS anomaly conditions, SUSY/stability of
  fluxes, extra U(1)s, proton decay, moduli.
- Departures from monograph: twisted/spin-c/orbifold operators (monograph:
  plain Dirac, flux mentioned without data), brane stacks, Wilson lines.
- Most promising: magnetized (T2)^3 or T2/Z2 bundle/brane model — a real,
  published model class where 3 generations + reps are constructible, at
  the price of the isometry story and many chosen integers.

## Exact wall + relay problem (for ChatGPT/Copilot)
Specify ONE construction: K, gauge bundle or brane stacks (ranks), flux
matrix per stack per T2 factor, Wilson lines, such that simultaneously:
all five SM sectors have index 3, Higgs sector 1 doublet pair, hypercharges
(1/6,-2/3,1/3,-1/2,1) from U(1) charges, tadpole + anomaly conditions hold,
no extra chiral exotics — and state which integers are derived vs chosen.
Until that table exists, no index computation can move the row.
