"""DV-PILOT: D-Vector rotation curve vs SPARC data, head-to-head vs NFW + null.
Pre-reg: ~/workspace/harness/dv_pilot_prereg.md. Seed 20261015.
Benchmarks: wall time for load + each model fit, per galaxy and total.
"""
import time, hashlib
import numpy as np
from scipy.optimize import least_squares

T0 = time.perf_counter()
rng = np.random.default_rng(20261015)

def load_tsv(path):
    rows = []
    with open(path) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.rstrip('\n').split('\t')
            if parts[0].strip() in ('', 'Name'):  # header/units/blank rows
                continue
            rows.append(parts)
    return rows

t1 = load_tsv('/home/hatch/workspace/harness/sparc/table1.tsv')
t2 = load_tsv('/home/hatch/workspace/harness/sparc/table2.tsv')
# table1 cols: Name Nvel Type Dist f_Dist i L3.6 Reff SBeff Rdisk SBdisk MHI RHI Vflat Qual ...
# table2 cols: Name Dist Rad Vobs e_Vobs Vgas Vdisk SBdisk
T_LOAD = time.perf_counter() - T0

gals = []
for r in t1:
    try:
        if int(r[14]) == 1 and int(r[2]) >= 5:
            gals.append(r[0].strip())
    except (ValueError, IndexError):
        pass
gals = gals[:15]
print(f"pilot galaxies ({len(gals)}): {', '.join(gals)}")

pts = {}
for r in t2:
    name = r[0].strip()
    if name in gals:
        pts.setdefault(name, []).append([float(x) for x in r[2:7]])
# r[2]=Rad, r[3]=Vobs, r[4]=e_Vobs, r[5]=Vgas, r[6]=Vdisk

def v_baryon_sq(R, Vgas, Vdisk, ups=0.5):
    vg2 = np.sign(Vgas) * Vgas**2   # SPARC convention for negative Vgas
    return vg2 + ups * Vdisk**2

def v_dv(R, Vgas, Vdisk, Vinf, rs):
    v2 = v_baryon_sq(R, Vgas, Vdisk) + Vinf**2 * (1 - np.exp(-R / rs))
    return np.sqrt(np.maximum(v2, 1e-9))

def v_nfw(R, Vgas, Vdisk, V200, c):
    r200 = V200 / 0.7  # kpc, H0=70: r200 = V200/(10*H0) Mpc -> kpc
    x = R / r200
    fc = np.log(1 + c) - c / (1 + c)
    with np.errstate(divide='ignore', invalid='ignore'):
        prof = (np.log(1 + c * x) - c * x / (1 + c * x)) / (x * fc)
    prof = np.nan_to_num(prof, nan=0.0, posinf=0.0, neginf=0.0)
    v2 = v_baryon_sq(R, Vgas, Vdisk) + V200**2 * np.maximum(prof, 0.0)
    return np.sqrt(np.maximum(v2, 1e-9))

def fit(model, R, Vo, eV, Vg, Vd, p0_list, bounds):
    best = None
    for p0 in p0_list:
        sol = least_squares(lambda p: (model(R, Vg, Vd, *p) - Vo) / eV,
                            p0, bounds=bounds, max_nfev=2000)
        if best is None or sol.cost < best.cost:
            best = sol
    return best.x, 2 * best.cost

results = []
bench = {'dv': 0.0, 'nfw': 0.0, 'null': 0.0}
for g in gals:
    a = np.array(pts[g])
    R, Vo, eV, Vg, Vd = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4]
    m = eV > 0
    R, Vo, eV, Vg, Vd = R[m], Vo[m], eV[m], Vg[m], Vd[m]
    n = len(R)
    row = {'gal': g, 'n': n}
    t = time.perf_counter()
    p, chi2 = fit(v_dv, R, Vo, eV, Vg, Vd,
                  [[150, 5], [80, 2], [220, 10]], ([10, 0.5], [400, 50]))
    bench['dv'] += time.perf_counter() - t
    row.update(dv_chi2dof=chi2 / (n - 2), Vinf=p[0], rs=p[1])
    t = time.perf_counter()
    p, chi2 = fit(v_nfw, R, Vo, eV, Vg, Vd,
                  [[150, 8], [80, 4], [220, 15]], ([10, 1], [400, 40]))
    bench['nfw'] += time.perf_counter() - t
    row.update(nfw_chi2dof=chi2 / (n - 2), V200=p[0], conc=p[1])
    t = time.perf_counter()
    Vb = np.sqrt(np.maximum(v_baryon_sq(R, Vg, Vd), 1e-9))
    chi2null = float(np.sum(((Vo - Vb) / eV) ** 2))
    bench['null'] += time.perf_counter() - t
    row.update(null_chi2dof=chi2null / n)
    results.append(row)

print(f"\n{'galaxy':<12}{'n':>4}{'DV x2/dof':>11}{'Vinf':>8}{'rs':>7}{'NFW x2/dof':>11}{'V200':>8}{'c':>6}{'null':>9}")
for r in results:
    print(f"{r['gal']:<12}{r['n']:>4}{r['dv_chi2dof']:>11.2f}{r['Vinf']:>8.1f}{r['rs']:>7.2f}"
          f"{r['nfw_chi2dof']:>11.2f}{r['V200']:>8.1f}{r['conc']:>6.1f}{r['null_chi2dof']:>9.1f}")

med_dv = float(np.median([r['dv_chi2dof'] for r in results]))
med_nfw = float(np.median([r['nfw_chi2dof'] for r in results]))
med_null = float(np.median([r['null_chi2dof'] for r in results]))
print(f"\nmedian chi2/dof: DV={med_dv:.2f}  NFW={med_nfw:.2f}  null={med_null:.2f}")
print(f"H1 (median DV < 3.0): {'PASS' if med_dv < 3.0 else 'FAIL'}")
print(f"null/DV ratio: {med_null / med_dv:.1f}x (need >=10x)")

T_TOT = time.perf_counter() - T0
print(f"\n== benchmarks (wall) ==")
print(f"data load:            {T_LOAD*1000:8.1f} ms")
print(f"DV fits total:        {bench['dv']*1000:8.1f} ms  ({bench['dv']/len(gals)*1000:.1f} ms/galaxy)")
print(f"NFW fits total:       {bench['nfw']*1000:8.1f} ms  ({bench['nfw']/len(gals)*1000:.1f} ms/galaxy)")
print(f"null eval total:      {bench['null']*1000:8.1f} ms")
print(f"TOTAL runtime:        {T_TOT:8.2f} s")
print("DV-PILOT done.")
