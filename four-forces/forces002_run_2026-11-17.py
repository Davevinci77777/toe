"""FORCES-002 — 2026-11-17. David's directive: unify the four forces.
0.72 placed where a pure number lives in Kaluza-Klein: as a GEOMETRY
ratio of the internal factor radii of K = CP^2 x S^2 x S^1
(a = CP^2 radius -> SU(3); b = S^2 radius -> SU(2); c = S^1 radius
-> U(1)). Gravity already seated: 1/G_4 ~ V_K / kappa_D^2.

Coupling rule (monograph 9.5 in product form): with the Killing
normalization int_K sqrt(h) h^ab xi_i xi_j = c_i delta_ij, the 4D
coupling obeys g_i^2 ~ kappa_D^2 / (V_K <|xi_i|^2>), and for a round
factor <|xi_i|^2> ~ R_i^2 up to group constants kappa_i of order
unity. Baseline run: kappa_i = 1 (pure radii); the group-constant
correction each placement would NEED is reported as an output.
=> alpha_i(M_c) ~ 1/R_i^2, so alpha_3/alpha_2 = (b/a)^2,
alpha_1/alpha_2 = (c/b)^2, alpha_1/alpha_3 = (c/a)^2.

PLACEMENTS FIXED BEFORE THE RUN (0.72 as a radius ratio):
  A: b/a = 0.72  ->  alpha_3/alpha_2 = 0.5184 at M_c; solve M_c.
  B: c/b = 0.72  ->  alpha_1/alpha_2 = 0.5184 at M_c; solve M_c.
  C: c/a = 0.72  ->  alpha_1/alpha_3 = 0.5184 at M_c; solve M_c.
Each placement then PREDICTS the remaining radii ratio(s) from the
running at its M_c. Running: 1-loop SM, GUT-normalized alpha_1,
same inputs as FORCES-001 (M_Z: 59.0, 29.57, 8.47; b=(41/10,-19/6,-7)).

PASS BAR (stated in advance): a placement passes only if
 (i) M_c < M_Pl = 1.22e19 GeV,
 (ii) the predicted remaining radii ratio lands within 10% of a
      number already in play (0.5, 0.72, or 1), OR the group-constant
      correction needed to make it so is within a factor of 2,
 (iii) the implied fundamental scale M_D (from M_Pl^2 = V_K/kappa_D^2,
      kappa_D^2 = M_D^-9, D=11) lands within a factor of 10 of M_c.
Schematic level: 1-loop, no thresholds, kappa_i = 1 baseline.
"""
import numpy as np
from scipy.optimize import brentq

MZ = 91.19
A0 = np.array([59.0, 29.57, 8.47])
B = np.array([41 / 10, -19 / 6, -7.0])
MPL = 1.22e19

def ainv(mu):
    return A0 - (B / (2 * np.pi)) * np.log(mu / MZ)

def alpha(mu):
    return 1.0 / ainv(mu)

def solve_ratio(i, j, target, lo=1e2, hi=1e25):
    f = lambda l: alpha(np.exp(l))[i] / alpha(np.exp(l))[j] - target
    try:
        return np.exp(brentq(f, np.log(lo), np.log(hi)))
    except ValueError:
        return None

def report(name, Mc, radii):
    a, b, c = radii          # in units of 1/Mc (R_i = radii_i / Mc)
    print(f"\n--- Placement {name}: M_c = {Mc:.3e} GeV "
          f"({'below' if Mc < MPL else 'ABOVE'} M_Pl)")
    al = alpha(Mc)
    print(f"    couplings at M_c: a1^-1={1/al[0]:.2f} a2^-1={1/al[1]:.2f} "
          f"a3^-1={1/al[2]:.2f}")
    print(f"    radii ratios: b/a={b/a:.4f}  c/b={c/b:.4f}  c/a={c/a:.4f}")
    # geometry -> fundamental scale: V_K = 4 pi^4 a^4 b^2 c (length^7)
    VK = 4 * np.pi**4 * a**4 * b**2 * c / Mc**7     # GeV^-7
    MD = (VK * (MPL**2)) ** (1 / 9) * 1.0          # kappa_D^2 = M_D^-9; M_Pl^2 = V_K M_D^9
    MD = (VK * MPL**2) ** (1 / 9)
    print(f"    V_K = {VK:.3e} GeV^-7 -> M_D = {MD:.3e} GeV "
          f"(M_D/M_c = {MD / Mc:.2f})")
    return MD

T = 0.72**2
# A: b/a = 0.72 -> alpha3/alpha2 = T
McA = solve_ratio(2, 1, T)
if McA:
    al = alpha(McA)
    cb = np.sqrt(al[0] / al[1])          # c/b from alpha1/alpha2 = (c/b)^2
    report('A (b/a = 0.72)', McA, (1.0, 0.72, 0.72 * cb))
else:
    print("\n--- Placement A: alpha_3/alpha_2 never reaches 0.5184 below 1e25 GeV")
# B: c/b = 0.72 -> alpha1/alpha2 = T
McB = solve_ratio(0, 1, T)
al = alpha(McB)
ba = np.sqrt(al[2] / al[1])              # b/a from alpha3/alpha2 = (b/a)^2
report('B (c/b = 0.72)', McB, (1.0, ba, 0.72 * ba))
# C: c/a = 0.72 -> alpha1/alpha3 = T
McC = solve_ratio(0, 2, T)
al = alpha(McC)
ba = np.sqrt(al[2] / al[1])
cb = np.sqrt(al[0] / al[1])
report('C (c/a = 0.72)', McC, (1.0, ba, 0.72))

# context: at each solved scale, does any OTHER ratio hit 0.5 or 0.72?
print("\n--- cross-checks (observed, not fitted) ---")
for nm, Mc in (('A', McA), ('B', McB), ('C', McC)):
    if not Mc:
        continue
    al = alpha(Mc)
    print(f"at M_c({nm}) = {Mc:.2e}: a1/a2={al[0]/al[1]:.4f} a2/a3={al[1]/al[2]:.4f} "
          f"a1/a3={al[0]/al[2]:.4f}")
print("FORCES-002 done.")
