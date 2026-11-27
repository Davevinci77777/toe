#!/usr/bin/env python3
"""S_TOE Step B-1 run — per FROZEN prereg stoe_stepB1_prereg_FROZEN_2026-11-16.md
(sha256 8be34458345fceecd0407815c2dd3a58f7d1d8b18ce919b68e0f684e8b8ba90f).
Phi-sector capacity test, labeled S1 realization. No changes after freeze.
"""
import numpy as np, csv, sys
from scipy.integrate import solve_ivp

C_KMS = 299792.458
DAT = '/home/hatch/workspace/pantheon-plus/Pantheon+SH0ES.dat'
COV = '/home/hatch/workspace/pantheon-plus/Pantheon+SH0ES_STAT+SYS.cov'
rows = []
with open(DAT) as f:
    hdr = f.readline().split()
    zi, mi = hdr.index('zHD'), hdr.index('MU_SH0ES')
    for line in f:
        p = line.split()
        rows.append((float(p[zi]), float(p[mi])))
z = np.array([r[0] for r in rows]); mu_obs = np.array([r[1] for r in rows])
N = len(z)
with open(COV) as f:
    n = int(f.readline()); C = np.fromfile(f, sep=' ').reshape(n, n)
Cinv = np.linalg.inv(C)
one = np.ones(N); Cinv1 = Cinv @ one; den = one @ Cinv1

def chi2_shape(mu_shape):
    r = mu_obs - mu_shape; Cir = Cinv @ r
    return r @ Cir - (one @ Cir) ** 2 / den

OMB = 0.049
H0_AGE = 13.397  # 1/H0 in Gyr at H0=73
ZG = np.linspace(0.0, 2.3, 2301)

def run_point(mu, phi_i):
    # state: a, phi, psi ; tau in 1/H0 units; E algebraic
    def rhs(tau, y):
        a, phi, psi = y
        E2 = OMB * a**-3 + psi**2 / 6.0 + mu**2 * phi**2 / 6.0
        E = np.sqrt(max(E2, 1e-30))
        return [a * E, psi, -3.0 * E * psi - mu**2 * phi]
    def ev(tau, y): return y[0] - 1.0
    ev.terminal = True; ev.direction = 1
    a_i = 1e-4
    sol = solve_ivp(rhs, [0, 5.0], [a_i, phi_i, 0.0], method='LSODA',
                    rtol=1e-9, atol=1e-12, events=ev, dense_output=False,
                    max_step=0.02)
    if sol.t_events[0].size == 0:
        return None  # did not reach a=1 within tau=5 (age > 67 Gyr) — record as such
    tau0 = sol.t_events[0][0]
    a_s, phi_s, psi_s = sol.y
    E_s = np.sqrt(OMB * a_s**-3 + psi_s**2 / 6.0 + mu**2 * phi_s**2 / 6.0)
    E1 = E_s[-1]
    age = tau0 * H0_AGE  # a<a_i tail ~4e-5 Gyr, neglected per prereg log note
    # E(z) on grid for mu
    zg_s = 1.0 / a_s - 1.0
    order = np.argsort(zg_s)
    Egrid = np.interp(ZG, zg_s[order], E_s[order])
    integ = np.concatenate([[0.0], np.cumsum(0.5 * (1.0/Egrid[1:] + 1.0/Egrid[:-1]) * np.diff(ZG))])
    dc = (C_KMS / 1.0) * integ  # H0=1 for shape (offset absorbs scale)
    dl = np.interp(z, ZG, (1.0 + ZG) * dc)
    mu_shape = 5.0 * np.log10(dl) + 25.0
    chi2 = chi2_shape(mu_shape)
    return dict(mu=mu, phi_i=phi_i, E1=E1, age=age, chi2=chi2,
                valid=abs(E1 - 1.0) <= 0.01)

mus = np.logspace(0, 2.5, 20)
phi_is = np.linspace(0.1, 3.0, 24)
results = []
for mu in mus:
    for phi_i in phi_is:
        try:
            r = run_point(float(mu), float(phi_i))
        except Exception as e:
            r = None
            print(f"ERR mu={mu:.3f} phi_i={phi_i:.2f}: {e}", flush=True)
        if r is None:
            results.append(dict(mu=float(mu), phi_i=float(phi_i), E1=np.nan,
                                age=np.nan, chi2=np.nan, valid=False, norun=True))
        else:
            r['norun'] = False
            results.append(r)
    print(f"mu={mu:.3f} done", flush=True)

with open('/home/hatch/workspace/harness/stoe_stepB1_scan.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['mu', 'phi_i', 'E1', 'age_gyr', 'chi2_shape', 'valid', 'norun'])
    for r in results:
        w.writerow([r['mu'], r['phi_i'], r['E1'], r['age'], r['chi2'], r['valid'], r['norun']])

valid = [r for r in results if r['valid']]
out = []
out.append(f"total points: {len(results)}; valid (|E1-1|<=0.01): {len(valid)}; norun: {sum(r['norun'] for r in results)}")
PASS = [r for r in valid if 13.1 <= r['age'] <= 14.5 and r['chi2'] <= 1768.97]
out.append(f"PASS points (age 13.1-14.5 AND chi2<=1768.97): {len(PASS)}")
for r in PASS:
    out.append(f"  PASS mu={r['mu']:.3f} phi_i={r['phi_i']:.3f} age={r['age']:.3f} chi2={r['chi2']:.2f} E1={r['E1']:.4f}")
if valid:
    bage = max(valid, key=lambda r: r['age'])
    bchi = min(valid, key=lambda r: r['chi2'])
    out.append(f"max-age valid: mu={bage['mu']:.3f} phi_i={bage['phi_i']:.3f} age={bage['age']:.3f} chi2={bage['chi2']:.2f}")
    out.append(f"min-chi2 valid: mu={bchi['mu']:.3f} phi_i={bchi['phi_i']:.3f} age={bchi['age']:.3f} chi2={bchi['chi2']:.2f}")
    inband = [r for r in valid if r['chi2'] <= 1768.97]
    out.append(f"valid points inside chi2 band: {len(inband)}; their age range: "
               + (f"{min(r['age'] for r in inband):.3f} .. {max(r['age'] for r in inband):.3f}" if inband else "n/a"))
txt = "\n".join(out)
print(txt)
with open('/home/hatch/workspace/harness/stoe_stepB1_results.txt', 'w') as f:
    f.write(txt + "\n")
