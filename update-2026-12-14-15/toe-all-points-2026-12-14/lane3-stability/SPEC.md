# Lane 3 Stability — spec frozen before runs (2026-12-14, exploratory/bounded)

Claim under test (monograph §§2.4, 3, 7.6, 12.2): Z>0, m_n^2>=0, no ghosts/tachyons,
stable compactification. No explicit K/warp/flux/BCs are specified there, so this lane
cannot validate the row; it decides bounded sub-questions and kills dead routes.

## Census-challenge (before freeze)
In: exact scalar-Laplacian spectra; Einstein-frame volume-modulus potentials (EH, EH+Lambda_D,
EH+Lambda+2-form flux); RS Goldberger-Wise ledger (read, not rerun — no runner held);
known EGB maximally-symmetric kinetic condition; quadratic scalar.
NOT in (named, not hidden): Lichnerowicz operator on internal metric fluctuations (the
real graviton tachyon risk), Hodge/vector and Dirac spectra, scalar-vector-tensor mixing
under GB on a product background, nonlinear/quantum (Casimir computed from a spectrum,
tunneling), numerical PDE eigen-solves, TDA/geometry imports. Reason: each needs the
explicit background the monograph does not supply; a toy version would not change the grade.

## Frozen computations
1. Scalar KK m^2 (bulk m=0 and m>0), unit reference size, first levels:
   S1 n^2; T2 n1^2+n2^2; S2 l(l+1) deg 2l+1; CP2 4k(k+2) deg (k+1)^3
   (Fubini-Study, holomorphic sectional curvature 4; R_K=24).
   Pass m_n^2>=0. Pre-stated caveat: compact Riemannian Laplacian is PSD by theorem,
   so a pass is automatic and is NOT evidence for the theory.
2. Moduli, Einstein frame ds^2=e^{-d sigma}g4+e^{2 sigma}h_K,
   S=(M^2/2) int [R - d(d+2)/2 (d sigma)^2 - U]:
   U_EH=-R_K e^{-(d+2)sigma}; +Lambda: +2 Lambda_D e^{-d sigma};
   +internal 2-form flux: +f e^{-(d+4)sigma}.
   S1/T2 (R_K=0, no potential): Hessian eigenvalues (T2: 3 metric moduli).
   S2/CP2 EH only and EH+Lambda>0: stationary points + Hessian sign.
   One explicit stabilization: CP2 (d=4,R_K=24) with 2-form flux (Kahler form, H^2=Z)
   + Lambda_D. Coefficients c=2Lambda_D and f are SOLVED from stationarity at sigma=0
   and U(0)=0 — declared tunings, not predictions. Report Hessian, canonical mass
   m^2=U''/(d(d+2)/2), other extremum, and untuned-parameter sensitivity.
   GW: ledger numbers only (k r_c=11.55, V''>0, branch LHC-excluded).
3. GB ghost screen: known EGB condition, maximally symmetric background curvature K
   (R=D(D-1)K), graviton kinetic coefficient 1+2(D-3)(D-4) alpha_GB K > 0
   (Boulware-Deser 1985; Cai 2002; alpha_GB = GB coefficient relative to EH coefficient 1).
   NOT derived here; source-flagged. Thresholds D=5..11; flat-space limit.
   Pre-stated limit: a product M4 x K is not maximally symmetric, so this does not
   decide the monograph background.
4. Quadratic scalar S=-1/2 int[(grad Phi)^2+m^2 Phi^2] (monograph §2.6): tachyon iff m^2<0;
   zero mode m_0=m.
5. Qudit: classical encoding only (athena_hdqa qudit.py) — mode register per candidate,
   diagonal phase unitary from eigenvalues, probabilities vs direct baseline.
   No quantum advantage claimed; encoding/integrity check.

Fail conditions: any m_n^2<0; zero/negative Hessian = not stabilized; kinetic coeff <=0 = ghost.
Lightweight (YM running). No push/outbound.
