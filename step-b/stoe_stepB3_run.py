#!/usr/bin/env python3
"""S_TOE Step B-3 run — per FROZEN prereg stoe_stepB3_prereg_FROZEN_2026-11-25.md
(sha256 4d8e8f56bb1d79f0e83e42e8814687f9669b21ec86622272680f7a5ec7000cda).
Sector = Phi + Lambda_D (sec. 2.6), anchor H0 = 72.5. No changes after freeze.
Authorized by David 2026-11-25 02:24 PST ("Let it run").
"""
import numpy as np, csv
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
H0_AGE = 13.489  # 1/H0 in Gyr at H0=72.5
ZG = np.linspace(0.0, 2.3, 2301)

def integrate(mu, phi_i, OL):
    def rhs(tau, y):
        a, phi, psi = y
        E2 = OMB * a**-3 + psi**2 / 6.0 + mu**2 * phi**2 / 6.0 + OL
        E = np.sqrt(max(E2, 1e-30))
        return [a * E, psi, -3.0 * E * psi - mu**2 * phi]
    def ev(tau, y): return y[0] - 1.0
    ev.terminal = True; ev.direction = 1
    sol = solve_ivp(rhs, [0, 5.0], [1e-4, phi_i, 0.0], method='LSODA',
                    rtol=1e-9, atol=1e-12, events=ev, max_step=0.02)
    if sol.t_events[0].size == 0:
        return None
    return sol

def run_point(mu, phi_i):
    OL = 0.685
    sol = None; converged = False
    for _ in range(60):
        sol = integrate(mu, phi_i, OL)
        if sol is None:
            return dict(mu=mu, phi_i=phi_i, OL=np.nan, age=np.nan, chi2=np.nan,
                        cat='norun')
        a_e, phi_e, psi_e = sol.y[:, -1]
        OL_new = 1.0 - OMB - psi_e**2 / 6.0 - mu**2 * phi_e**2 / 6.0
        if abs(OL_new - OL) < 1e-8:
            OL = OL_new; converged = True; break
        OL = OL_new
    if not converged:
        return dict(mu=mu, phi_i=phi_i, OL=OL, age=np.nan, chi2=np.nan,
                    cat='nonconverged')
    if OL < 0:
        return dict(mu=mu, phi_i=phi_i, OL=OL, age=np.nan, chi2=np.nan,
                    cat='negative')
    tau0 = sol.t_events[0][0]
    age = tau0 * H0_AGE
    a_s, phi_s, psi_s = sol.y
    E_s = np.sqrt(OMB * a_s**-3 + psi_s**2 / 6.0 + mu**2 * phi_s**2 / 6.0 + OL)
    zg_s = 1.0 / a_s - 1.0
    order = np.argsort(zg_s)
    Egrid = np.interp(ZG, zg_s[order], E_s[order])
    integ = np.concatenate([[0.0], np.cumsum(0.5 * (1.0/Egrid[1:] + 1.0/Egrid[:-1]) * np.diff(ZG))])
    dc = (C_KMS / 1.0) * integ
    dl = np.interp(z, ZG, (1.0 + ZG) * dc)
    chi2 = chi2_shape(5.0 * np.log10(dl) + 25.0)
    return dict(mu=mu, phi_i=phi_i, OL=OL, age=age, chi2=chi2, cat='valid')

mus = np.logspace(0, 2.5, 20)
phi_is = np.linspace(1.865, 1.991, 24)  # B-3 shell only; B-2 step was 0.126
results = []
for mu in mus:
    for phi_i in phi_is:
        try:
            results.append(run_point(float(mu), float(phi_i)))
        except Exception as e:
            results.append(dict(mu=float(mu), phi_i=float(phi_i), OL=np.nan,
                                age=np.nan, chi2=np.nan, cat='error'))
            print(f"ERR mu={mu:.3f} phi_i={phi_i:.2f}: {e}", flush=True)
    print(f"mu={mu:.3f} done", flush=True)

with open('/home/hatch/workspace/harness/stoe_stepB3_scan.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['mu', 'phi_i', 'Omega_LambdaD', 'age_gyr', 'chi2_shape', 'category'])
    for r in results:
        w.writerow([r['mu'], r['phi_i'], r['OL'], r['age'], r['chi2'], r['cat']])

from collections import Counter
cats = Counter(r['cat'] for r in results)
valid = [r for r in results if r['cat'] == 'valid']
out = [f"total: {len(results)}; categories: {dict(cats)}"]
PASS = [r for r in valid if 13.1 <= r['age'] <= 14.5 and r['chi2'] <= 1768.97]
out.append(f"PASS points: {len(PASS)}")
for r in PASS:
    out.append(f"  PASS mu={r['mu']:.3f} phi_i={r['phi_i']:.3f} OL={r['OL']:.4f} age={r['age']:.3f} chi2={r['chi2']:.2f}")
if valid:
    bage = max(valid, key=lambda r: r['age']); bchi = min(valid, key=lambda r: r['chi2'])
    out.append(f"max-age valid: mu={bage['mu']:.3f} phi_i={bage['phi_i']:.3f} OL={bage['OL']:.4f} age={bage['age']:.3f} chi2={bage['chi2']:.2f}")
    out.append(f"min-chi2 valid: mu={bchi['mu']:.3f} phi_i={bchi['phi_i']:.3f} OL={bchi['OL']:.4f} age={bchi['age']:.3f} chi2={bchi['chi2']:.2f}")
    inband = [r for r in valid if r['chi2'] <= 1768.97]
    out.append(f"valid in chi2 band: {len(inband)}; age range: "
               + (f"{min(r['age'] for r in inband):.3f} .. {max(r['age'] for r in inband):.3f}" if inband else "n/a"))
txt = "\n".join(out)
print(txt)
with open('/home/hatch/workspace/harness/stoe_stepB3_results.txt', 'w') as f:
    f.write(txt + "\n")
