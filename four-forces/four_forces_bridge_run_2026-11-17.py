"""FOUR-FORCES BRIDGE RUN — 2026-11-17. David's order: unify the four
forces first; use common sense to verify 0.5; use 0.72 to bridge forces.

READINGS FIXED BEFORE THE RUN (stated here so the scan cannot be tuned):
- 0.5 = delta_res, David's phase-matching / reconciliation factor
  (June record: F = alpha_i * H0 * delta_res / rho_v, delta_res = 0.5).
  Common-sense verification = look for the factor 1/2 in the measured
  force couplings themselves, in the normalization unification uses.
- 0.72 = David's bridge number, given 2026-11-17 (no prior definition
  in the record). Reading applied: at the bridge (compactification)
  scale mu_b, the weak-to-strong coupling ratio alpha_2/alpha_3 = 0.72.
  The run solves for mu_b, then checks the third ratio at mu_b as the
  consistency test the construction must pass or fail on its own.

Method: 1-loop SM running, GUT-normalized alpha_1.
alpha_i^-1(mu) = alpha_i^-1(M_Z) - (b_i / 2pi) * ln(mu / M_Z),
b = (41/10, -19/6, -7). Inputs at M_Z = 91.19 GeV (standard values):
alpha_1^-1 = 59.0, alpha_2^-1 = 29.57, alpha_3^-1 = 8.47
(alpha_s(M_Z) = 0.118). Schematic by design: 1-loop, no thresholds,
no SUSY, no KK tower corrections. Results are graded at that level.
"""
import numpy as np
from scipy.optimize import brentq

MZ = 91.19
A0 = np.array([59.0, 29.57, 8.47])          # alpha_i^-1 at M_Z
B = np.array([41 / 10, -19 / 6, -7.0])      # 1-loop beta coefficients

def ainv(mu):
    return A0 - (B / (2 * np.pi)) * np.log(mu / MZ)

def alpha(mu):
    return 1.0 / ainv(mu)

# --- Check 1: the 0.5 in the measured couplings (at M_Z, where we measure)
a_mz = alpha(MZ)
r12_mz = a_mz[0] / a_mz[1]
print(f"CHECK 1  alpha_1/alpha_2 at M_Z = {r12_mz:.4f}   (delta_res = 0.5; "
      f"deviation {abs(r12_mz - 0.5) / 0.5 * 100:.2f}%)")
# same ratio with the raw (non-GUT-normalized) hypercharge coupling:
aY_inv = A0[0] * 5 / 3
print(f"         raw hypercharge ratio alpha_Y/alpha_2 = "
      f"{(1 / aY_inv) / a_mz[1]:.4f}  (normalization caveat, stated)")

# --- Check 2: solve the bridge scale from alpha_2/alpha_3 = 0.72
f = lambda lmu: alpha(np.exp(lmu))[1] / alpha(np.exp(lmu))[2] - 0.72
lmu_b = brentq(f, np.log(1e3), np.log(1e18))
mu_b = np.exp(lmu_b)
a_b = alpha(mu_b)
print(f"CHECK 2  bridge scale mu_b (alpha_2/alpha_3 = 0.72): {mu_b:.3e} GeV")
print(f"         at mu_b: alpha_1^-1={1/a_b[0]:.2f} alpha_2^-1={1/a_b[1]:.2f} "
      f"alpha_3^-1={1/a_b[2]:.2f}")
print(f"         third ratio alpha_1/alpha_2 at mu_b = {a_b[0]/a_b[1]:.4f}")
print(f"         third ratio alpha_1/alpha_3 at mu_b = {a_b[0]/a_b[2]:.4f}")
print(f"         bridge product check 0.5 x 0.72 = 0.36 vs alpha_1/alpha_3 "
      f"{a_b[0]/a_b[2]:.4f}")

# --- Check 3: context — where would pairs meet exactly (classic near-miss)?
for (i, j, nm) in [(0, 1, 'a1=a2'), (1, 2, 'a2=a3'), (0, 2, 'a1=a3')]:
    g = lambda lmu: ainv(np.exp(lmu))[i] - ainv(np.exp(lmu))[j]
    try:
        l = brentq(g, np.log(MZ), np.log(1e19))
        print(f"CHECK 3  {nm} at mu = {np.exp(l):.3e} GeV")
    except ValueError:
        print(f"CHECK 3  {nm}: no crossing below 1e19 GeV")

# --- Check 4: where does alpha_1/alpha_2 = 0.5 exactly on the running?
h = lambda lmu: alpha(np.exp(lmu))[0] / alpha(np.exp(lmu))[1] - 0.5
try:
    l05 = brentq(h, np.log(MZ), np.log(1e6))
    print(f"CHECK 4  alpha_1/alpha_2 = 0.5 exactly at mu = {np.exp(l05):.1f} GeV")
except ValueError:
    print("CHECK 4  alpha_1/alpha_2 = 0.5: no solution in [M_Z, 1e6 GeV] "
          "(ratio moves away from 0.5 upward)")

# --- Gravity context: bridge scale vs Planck and vs the RS KK scale
MPL = 1.22e19
print(f"CONTEXT  mu_b / M_Pl = {mu_b / MPL:.2e};  mu_b vs RS m_1 = 1.63 TeV: "
      f"{mu_b / 1.63e3:.2e} x higher")
print("FOUR-FORCES BRIDGE RUN done.")
