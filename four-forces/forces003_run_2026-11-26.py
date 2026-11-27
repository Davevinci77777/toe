"""FORCES-003 — couplings computed from the geometry — 2026-11-26.

Prereg: FORCES-003_PREREG_FROZEN_2026-11-26.md (frozen before this run).
David's directive: "we change how its created mathematically";
"If it works add it — mathematical unified and coherent"; "must be correct".

Coupling rule: alpha_i(M_c) ~ kappa_i / R_i^2, K = CP^2 x S^2 x S^1,
a = CP^2 radius -> SU(3) (alpha_3), b = S^2 -> SU(2) (alpha_2),
c = S^1 -> U(1) (alpha_1, GUT-normalized as in FORCES-001/002).

kappa_i = Killing-vector norm averages on the UNIT factor spaces,
generators normalized Tr_fund T^a T^b = (1/2) delta^ab:
  kappa_1 (S^1): |d/dtheta|^2 = 1 on unit circle            -> 1
  kappa_2 (S^2): round unit sphere, rotation Killing vectors,
                 <|K^a|^2> = <sin^2 theta> = 2/3             -> 2/3
  kappa_3 (CP^2): FS metric from Hopf S^5 (Vol = pi^2/2),
                 T = lambda_3/2: E|Tz|^2 - E<z,Tz>^2
                 = Tr(T^2)/3 - 1/24 = 1/6 - 1/24             -> 1/8

CORRECTED ratio relations (alpha_i ~ kappa_i/R_i^2):
  alpha_3/alpha_2 = (kappa_3/kappa_2)(b/a)^2
  alpha_1/alpha_2 = (kappa_1/kappa_2)(b/c)^2
  alpha_1/alpha_3 = (kappa_1/kappa_3)(a/c)^2
NOTE: FORCES-002's script stated alpha_1/alpha_2 = (c/b)^2 and
alpha_1/alpha_3 = (c/a)^2, inverted vs its own alpha ~ 1/R^2 rule
(the solved scales stand; the c-assignments in B/C were reciprocal).
The null control below reproduces FORCES-002 AS IMPLEMENTED to
validate this code; Step 1+ uses the corrected relations. The
correction is reported, originals preserved.

Running: 1-loop SM, inputs at M_Z = 91.19 GeV: (59.0, 29.57, 8.47),
b = (41/10, -19/6, -7). Gravity: V_K = 4 pi^4 a^4 b^2 c (length^7),
M_Pl^2 = V_K M_D^9 (D = 11), same as FORCES-002.

Step 2 thresholds (schematic): Delta(1/alpha_i) at M_c from KK gauge
modes of factor i with m < M_D: -(11/6pi) * sum_modes ln(M_D/m_mode).
Mode masses (unit-space eigenvalues / R_i):
  S^1: n, n = 1,2,...        (degeneracy 2 per n>0, +/- n)
  S^2: sqrt(l(l+1)), l = 1,2,...  (degeneracy 2l+1)
  CP^2: sqrt(4k(k+2)), k = 1,2,... (degeneracy (k+1)^3 - k^3 = 3k^2+3k+1,
        scalar-Laplacian schematic for gauge modes, stated)
Thresholds shift the couplings AT M_c: 1/alpha_i(M_c+) =
1/alpha_i(M_c-) + Delta_i, i.e. the geometry must produce
alpha_i(M_c-) = 1/(1/alpha_i^run(M_c) - Delta_i) to land on the
running values. Implemented by solving ratios on the shifted values.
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

def MD_from_radii(Mc, a, b, c):
    # a,b,c dimensionless (R_i = r_i / Mc); V_K in GeV^-7
    VK = 4 * np.pi**4 * a**4 * b**2 * c / Mc**7
    return (VK * MPL**2) ** (1 / 9), VK

# ---------------------------------------------------------------- null control
print("=" * 70)
print("NULL CONTROL: FORCES-002 as implemented (kappa=1, its relations)")
print("Must reproduce: B M_c=304.5, b/a=1.7536, c/a=1.2626, M_D/M_c=1.51")
T = 0.72**2
def solve_ratio(i, j, target, lo=1e2, hi=1e25):
    f = lambda l: alpha(np.exp(l))[i] / alpha(np.exp(l))[j] - target
    try:
        return np.exp(brentq(f, np.log(lo), np.log(hi)))
    except ValueError:
        return None

McB = solve_ratio(0, 1, T)
al = alpha(McB)
ba = np.sqrt(al[2] / al[1])
MD, VK = MD_from_radii(McB, 1.0, ba, 0.72 * ba)
print(f"  B: M_c={McB:.1f} GeV, b/a={ba:.4f}, c/a={0.72*ba:.4f}, M_D/M_c={MD/McB:.2f}")
ok = abs(McB - 304.5) < 1.0 and abs(ba - 1.7536) < 1e-3 and abs(MD / McB - 1.51) < 0.01
print(f"  control: {'PASS' if ok else 'FAIL — RUN VOID'}")
if not ok:
    raise SystemExit(1)

# ---------------------------------------------------------------- step 1
KAP = np.array([1.0, 2 / 3, 1 / 8])   # kappa_1, kappa_2, kappa_3
print("\n" + "=" * 70)
print(f"STEP 1: computed kappa = (1, 2/3, 1/8); corrected relations")
print("Placements: 0.72 as a radius ratio; solve M_c from the ratio")
print("the placement fixes; remaining radii predicted by running.")

def placement_step1(name, fixed_pair, target_ratio):
    # fixed_pair: (i, j) coupling ratio alpha_i/alpha_j at M_c set by geometry
    Mc = solve_ratio(fixed_pair[0], fixed_pair[1], target_ratio)
    if Mc is None:
        print(f"\n--- {name}: no solution below 1e25 GeV (FAIL, dead)")
        return None
    al = alpha(Mc)
    # radii from ratios: alpha3/alpha2 = (k3/k2)(b/a)^2 etc.
    ba = np.sqrt((al[2] / al[1]) * (KAP[1] / KAP[2]))
    bc = np.sqrt((al[0] / al[1]) * (KAP[1] / KAP[0]))   # b/c
    cb = 1.0 / bc
    MD, VK = MD_from_radii(Mc, 1.0, ba, ba * cb)
    print(f"\n--- {name}: M_c = {Mc:.3e} GeV")
    print(f"    couplings at M_c: a1^-1={1/al[0]:.2f} a2^-1={1/al[1]:.2f} a3^-1={1/al[2]:.2f}")
    print(f"    radii ratios: b/a={ba:.4f}  c/b={cb:.4f}  c/a={ba*cb:.4f}")
    print(f"    M_D = {MD:.3e} GeV (M_D/M_c = {MD/Mc:.2f})")
    bars = []
    bars.append(("M_c > 10 TeV", Mc > 1e4))
    bars.append(("gravity 0.1<=M_D/M_c<=10", 0.1 <= MD / Mc <= 10))
    near = [x for x in (ba, cb, ba * cb) if any(abs(x - v) / v < 0.10 for v in (0.5, 0.72, 1.0))]
    bars.append(("a predicted ratio within 10% of 0.5/0.72/1", len(near) > 0))
    for nm, v in bars:
        print(f"    bar [{nm}]: {'PASS' if v else 'FAIL'}")
    return Mc, ba, cb, MD

# A: b/a = 0.72 -> alpha3/alpha2 = (k3/k2)(0.72)^2
placement_step1("A (b/a = 0.72)", (2, 1), (KAP[2] / KAP[1]) * 0.72**2)
# B: c/b = 0.72 -> alpha1/alpha2 = (k1/k2)(b/c)^2 = (k1/k2)/0.72^2
placement_step1("B (c/b = 0.72)", (0, 1), (KAP[0] / KAP[1]) / 0.72**2)
# C: c/a = 0.72 -> alpha1/alpha3 = (k1/k3)(a/c)^2 = (k1/k3)/0.72^2
placement_step1("C (c/a = 0.72)", (0, 2), (KAP[0] / KAP[2]) / 0.72**2)

# free solve scan (Step 1): for each M_c, radii ratios from running;
# gravity closes where M_D = M_c.
print("\n--- Free solve scan (Step 1): M_D/M_c vs M_c ---")
def free_ratios(Mc):
    al = alpha(Mc)
    ba = np.sqrt((al[2] / al[1]) * (KAP[1] / KAP[2]))
    bc = np.sqrt((al[0] / al[1]) * (KAP[1] / KAP[0]))
    return ba, 1.0 / bc
def MD_ratio(Mc):
    ba, cb = free_ratios(Mc)
    MD, _ = MD_from_radii(Mc, 1.0, ba, ba * cb)
    return MD / Mc
try:
    Mc_star = np.exp(brentq(lambda l: np.log(MD_ratio(np.exp(l))),
                            np.log(1e2), np.log(1e18)))
    ba, cb = free_ratios(Mc_star)
    print(f"    gravity closes (M_D = M_c) at M_c = {Mc_star:.3e} GeV")
    print(f"    radii ratios there: b/a={ba:.4f}  c/b={cb:.4f}  c/a={ba*cb:.4f}")
    print(f"    bars: M_c>10TeV: {'PASS' if Mc_star>1e4 else 'FAIL'}; "
          f"gravity: PASS by construction")
except ValueError:
    print("    M_D/M_c does not cross 1 in [1e2, 1e18] GeV")
    for Mc in (1e3, 1e6, 1e10, 1e14, 1e17):
        ba, cb = free_ratios(Mc)
        print(f"    M_c={Mc:.0e}: M_D/M_c={MD_ratio(Mc):.3f}  b/a={ba:.3f} c/b={cb:.3f}")

# ---------------------------------------------------------------- step 2
print("\n" + "=" * 70)
print("STEP 2: + KK threshold shifts at M_c (schematic, stated in header)")

def thresholds(Mc, a, b, c, MD):
    # modes with m < MD; masses in GeV: eigenvalue * Mc / r_i
    D = np.zeros(3)
    # S^1 (alpha_1): m = n*Mc/c, degeneracy 2
    n = 1
    while n * Mc / c < MD and n < 10000:
        D[0] += 2 * np.log(MD / (n * Mc / c)); n += 1
    # S^2 (alpha_2): m = sqrt(l(l+1))*Mc/b, degeneracy 2l+1
    l = 1
    while np.sqrt(l * (l + 1)) * Mc / b < MD and l < 10000:
        D[1] += (2 * l + 1) * np.log(MD / (np.sqrt(l * (l + 1)) * Mc / b)); l += 1
    # CP^2 (alpha_3): m = sqrt(4k(k+2))*Mc/a, degeneracy 3k^2+3k+1
    k = 1
    while np.sqrt(4 * k * (k + 2)) * Mc / a < MD and k < 10000:
        D[2] += (3 * k * k + 3 * k + 1) * np.log(MD / (np.sqrt(4 * k * (k + 2)) * Mc / a)); k += 1
    return -(11 / (6 * np.pi)) * D

def free_ratios_thr(Mc):
    # iterate: ratios -> MD -> thresholds -> shifted target couplings -> ratios
    ba, cb = free_ratios(Mc)
    for _ in range(5):
        MD, _ = MD_from_radii(Mc, 1.0, ba, ba * cb)
        D = thresholds(Mc, 1.0, ba, ba * cb, MD)
        ainv_target = ainv(Mc) - D      # geometry must produce these at M_c-
        al = 1.0 / ainv_target
        if np.any(ainv_target <= 0):
            return None
        ba = np.sqrt((al[2] / al[1]) * (KAP[1] / KAP[2]))
        bc = np.sqrt((al[0] / al[1]) * (KAP[1] / KAP[0]))
        cb = 1.0 / bc
    MD, _ = MD_from_radii(Mc, 1.0, ba, ba * cb)
    return ba, cb, MD, D

print("--- Free solve scan (Step 2) ---")
def MD_ratio_thr(Mc):
    r = free_ratios_thr(Mc)
    return None if r is None else r[2] / Mc
try:
    Mc_star2 = np.exp(brentq(lambda l: np.log(MD_ratio_thr(np.exp(l))),
                             np.log(1e3), np.log(1e17)))
    ba, cb, MD, D = free_ratios_thr(Mc_star2)
    print(f"    gravity closes at M_c = {Mc_star2:.3e} GeV (M_D/M_c = {MD/Mc_star2:.2f})")
    print(f"    radii ratios: b/a={ba:.4f}  c/b={cb:.4f}  c/a={ba*cb:.4f}")
    print(f"    threshold shifts Delta(1/alpha) = ({D[0]:.3f}, {D[1]:.3f}, {D[2]:.3f})")
    print(f"    bars: M_c>10TeV: {'PASS' if Mc_star2>1e4 else 'FAIL'}")
except (ValueError, TypeError):
    print("    no gravity-closing point found in [1e3, 1e17] GeV with thresholds")
    for Mc in (1e4, 1e8, 1e12, 1e16):
        r = free_ratios_thr(Mc)
        if r:
            print(f"    M_c={Mc:.0e}: M_D/M_c={r[2]/Mc:.3f}  b/a={r[0]:.3f} c/b={r[1]:.3f} "
                  f"Delta=({r[3][0]:.2f},{r[3][1]:.2f},{r[3][2]:.2f})")

print("\nFORCES-003 done.")
