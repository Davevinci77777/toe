#!/usr/bin/env python3
"""INDEPENDENT AUDIT of athena_nine_dir.py — written fresh, different code path.
Checks: input parse/verify, directions deterministic, refit 9 cells + all-sky,
compare to saved CSV to 1e-6, independent null (2k shuffles, different seed).
"""
import numpy as np, hashlib, json, time
from scipy import linalg, integrate

D = "/home/hatch/workspace/pantheon-plus/"
t0 = time.time()
ok = True
def check(name, cond, detail=""):
    global ok
    print(("PASS" if cond else "FAIL"), name, detail, flush=True)
    if not cond: ok = False

# ---- 1. input bytes ----
dat = open(D+"Pantheon+SH0ES.dat","rb").read()
cov = open(D+"Pantheon+SH0ES_STAT+SYS.cov","rb").read()
check("dat sha256", hashlib.sha256(dat).hexdigest()=="1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8")
check("cov sha256", hashlib.sha256(cov).hexdigest()=="abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc")
check("dat md5", hashlib.md5(dat).hexdigest()=="2049b142e6aad384470b3364aa10f3fa")
check("cov md5", hashlib.md5(cov).hexdigest()=="041bdb6638841794fc2d7caa88dd66eb")
lines = dat.decode("ascii").split("\n")
nlines = len([l for l in lines if l.strip()])
check("dat total lines == 1702", nlines==1702, f"got {nlines}")
header = lines[0].split()
check("dat 47 columns", len(header)==47, f"got {len(header)}")
rows = [l.split() for l in lines[1:] if l.strip()]
check("dat 1701 records", len(rows)==1701, f"got {len(rows)}")
check("dat rows all 47 cols", all(len(r)==47 for r in rows))
check("dat first record", rows[0][0]=="2011fe", rows[0][0])
check("dat last record", rows[-1][0]=="colfax", rows[-1][0])
ih = {c:i for i,c in enumerate(header)}
mu  = np.array([float(r[ih["MU_SH0ES"]]) for r in rows])
zhd = np.array([float(r[ih["zHD"]]) for r in rows])
ra  = np.array([float(r[ih["RA"]]) for r in rows])
dec = np.array([float(r[ih["DEC"]]) for r in rows])
check("finite mu/z", np.all(np.isfinite(mu)) and np.all(np.isfinite(zhd)))
check("zHD range", abs(zhd.min()-0.00122)<1e-5 and abs(zhd.max()-2.26137)<1e-5, f"{zhd.min():.5f}..{zhd.max():.5f}")

# ---- 2. cov parse ----
ctext = cov.decode("ascii").split("\n")
check("cov dim decl 1701", int(ctext[0].strip())==1701)
vals = np.array([float(x) for x in ctext[1:] if x.strip()])
check("cov n values 1701^2", vals.size==1701*1701, f"{vals.size}")
C = vals.reshape(1701,1701)
asym = float(np.max(np.abs(C-C.T)))
check("cov symmetric", asym<1e-6, f"max|M-M^T|={asym:.2e}")
eigmin = float(np.min(linalg.eigvalsh(C)))
check("cov pos-def", eigmin>0, f"min eig={eigmin:.3e}")

# ---- 3. directions deterministic + frozen ----
ga = np.pi*(3-np.sqrt(5))
dirs = np.array([[np.cos(ga*i)*np.sqrt(max(0,1-(1-2*i/8)**2)),
                  np.sin(ga*i)*np.sqrt(max(0,1-(1-2*i/8)**2)),
                  1-2*i/8] for i in range(9)])
saved = np.load(D+"nine_dir_results.npz")
check("dirs match saved", np.allclose(dirs, saved["dirs_xyz"], atol=1e-12))

# ---- 4. independent K(z) via quad ----
OM=0.3; CK=299792.458
def K_of_z(z):
    I,_ = integrate.quad(lambda zp: 1.0/np.sqrt(OM*(1+zp)**3+1-OM), 0, z, epsabs=1e-12, epsrel=1e-10)
    return 5*np.log10(CK*(1+z)*I)+25.0
K = np.array([K_of_z(z) for z in zhd])

def unitv(ra_,de_):
    r=np.radians(ra_); d=np.radians(de_)
    return np.c_[np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)]

def fit(idx):
    idx=np.asarray(idx); r=mu[idx]-K[idx]; Cs=C[np.ix_(idx,idx)]
    L=linalg.cholesky(Cs, lower=True)
    y=linalg.solve_triangular(L, r, lower=True); w=linalg.solve_triangular(L, np.ones(len(idx)), lower=True)
    a=(w@y)/(w@w); sa=1/np.sqrt(w@w)
    H0=10**(-a/5); s=H0*np.log(10)/5*sa
    return H0,s

cell = np.argmax(unitv(ra,dec)@dirs.T, axis=1)
counts = np.bincount(cell, minlength=9)
check("assignment matches saved", np.array_equal(cell, saved["assignment"]))
check("counts match reported", counts.tolist()==[109,166,111,555,246,412,55,19,28], counts.tolist())
check("every SN once", len(np.unique(cell))==9 and counts.sum()==1701)

H0c=np.zeros(9); sc=np.zeros(9)
for i in range(9):
    H0c[i],sc[i]=fit(np.where(cell==i)[0])
H0a,sa=fit(np.arange(1701))
csv=np.genfromtxt(D+"nine_dir_cells.csv", delimiter=",", names=True)
check("H0_cell == csv (1e-6)", np.allclose(H0c, csv["H0"], rtol=0, atol=1e-6),
      f"max|d|={np.max(np.abs(H0c-csv['H0'])):.2e}")
check("sig_cell == csv (1e-6)", np.allclose(sc, csv["sig_H0"], rtol=0, atol=1e-6),
      f"max|d|={np.max(np.abs(sc-csv['sig_H0'])):.2e}")
check("all-sky H0 == config", abs(H0a-73.49966134429255)<1e-6, f"{H0a:.6f}")
check("all-sky sig == config", abs(sa-0.12335155754361093)<1e-8, f"{sa:.6f}")
Tobs=float(np.max(np.abs(H0c-H0a)/sc))
check("T_obs == 2.2886", abs(Tobs-2.2885872793152036)<1e-6, f"{Tobs:.6f}")
mx=float(np.max(np.abs(H0c[:,None]-H0c[None,:])))
check("max pairwise dH0 == 1.3947", abs(mx-1.3947421441915964)<1e-6, f"{mx:.4f}")
zmax=float(np.max(np.abs((H0c-H0a)/sc)))
check("max |z| = 2.29 < Bonferroni 2.77", zmax<2.7729212946086617, f"{zmax:.2f}")

# ---- 5. independent null: different seed, 2000 shuffles ----
SEED2=777; NN=2000
rng=np.random.default_rng(SEED2)
Tn=np.empty(NN)
for k in range(NN):
    perm=rng.permutation(1701)
    ck=np.argmax(unitv(ra[perm],dec[perm])@dirs.T, axis=1)
    best=0.0
    for i in range(9):
        idx=np.where(ck==i)[0]
        h,s=fit(idx)
        best=max(best, abs(h-H0a)/s)
    Tn[k]=best
    if (k+1)%1000==0: print(f"  null {k+1}/{NN}", flush=True)
p2=float(np.mean(Tn>=Tobs))
check("independent null p ~= 0.238", abs(p2-0.238)<0.05, f"p={p2:.4f} (seed {SEED2}, n={NN})")
print(f"independent null: mean T_null={Tn.mean():.3f} (reported null mean 1.94), T_obs={Tobs:.3f}")
print(f"audit wall time: {time.time()-t0:.0f}s")
print("AUDIT", "PASS" if ok else "FAIL")
