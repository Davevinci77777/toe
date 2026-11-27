#!/usr/bin/env python3
"""
ATHENA nine-direction Pantheon+SH0ES anisotropy protocol — EXECUTION NODE.

Pipeline: FROZEN 9 DIRECTIONS -> SPHERICAL VORONOI -> ASSIGN 1701 SNe
  -> FULL COVARIANCE SUBMATRICES -> 9 FITS -> ALL-SKY REFERENCE
  -> NULL SHUFFLES -> MULTIPLE-TEST CORRECTION -> AUDIT.

Frozen design decisions (recorded, not optimized against data):
  * 9 directions: deterministic Fibonacci sphere, N=9. Computed BEFORE any
    data contact. No post-hoc adjustment (ATHENA rule).
  * Assignment: each SN -> nearest direction (max dot product) => 9 spherical
    Voronoi cells, each SN assigned exactly once.
  * Data vector: MU_SH0ES (Pantheon+SH0ES distance moduli, global SH0ES
    absolute calibration). Redshift: zHD.
  * Model: flat LCDM, Omega_m = 0.3 fixed for ALL fits (no directional
    cosmological parameters). mu_th(z;H0) = 5*log10(d_L(z;H0)) + 25.
    Since mu_th = -5*log10(H0) + K(z), the fit is generalized least squares
    in a = -5*log10(H0): exact analytic solution, uncertainty from covariance.
  * Covariance: full 1701x1701 stat+sys; directional fits use the exact
    submatrix for the cell's SN indices. Never diagonalized.
  * Null: permute sky positions (RA/DEC) among SNe, keep (mu, C) fixed by SN
    index; re-assign to Voronoi cells; refit. Redshifts, distance moduli,
    uncertainties, SN identities unaltered.
  * Test statistic: T = max_i |H0,i - H0,all| / sigma_i  (max over 9 cells).
    Using the max IS the family-wise multiple-testing correction.
  * N_NULL = 10000, RNG seed fixed. Empirical p = #{T_null >= T_obs} / N.

Outputs: raw npz + csv, this code, config JSON, SHA-256 of inputs and outputs.
"""

import numpy as np
import hashlib
import json
import time
from scipy import linalg

# ================= FROZEN CONFIG =================
SEED = 20261007
N_NULL = 10000
OMEGA_M = 0.3
N_DIR = 9
C_KMS = 299792.458
DAT_SHA256 = "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8"
COV_SHA256 = "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc"
DAT_FILE = "Pantheon+SH0ES.dat"
COV_FILE = "Pantheon+SH0ES_STAT+SYS.cov"
# ================================================

t_start = time.time()
failures = []

# ---- STEP 0: FROZEN DIRECTIONS (before any data contact) ----
def fibonacci_sphere(n):
    """Deterministic near-uniform points on S^2. Documented algorithm:
    y_i = 1 - 2*i/(n-1), r = sqrt(1-y^2), phi_i = i * golden_angle."""
    pts = np.zeros((n, 3))
    golden_angle = np.pi * (3.0 - np.sqrt(5.0))
    for i in range(n):
        y = 1.0 - (i / (n - 1)) * 2.0
        r = np.sqrt(max(0.0, 1.0 - y * y))
        phi = golden_angle * i
        pts[i] = [np.cos(phi) * r, np.sin(phi) * r, y]
    return pts

DIRS_XYZ = fibonacci_sphere(N_DIR)
DIRS_RA = np.degrees(np.arctan2(DIRS_XYZ[:, 1], DIRS_XYZ[:, 0])) % 360.0
DIRS_DEC = np.degrees(np.arcsin(np.clip(DIRS_XYZ[:, 2], -1.0, 1.0)))

# ---- STEP 1: LOAD + VERIFY INPUT BYTES ----
dat_bytes = open(DAT_FILE, "rb").read()
cov_bytes = open(COV_FILE, "rb").read()
dat_hash = hashlib.sha256(dat_bytes).hexdigest()
cov_hash = hashlib.sha256(cov_bytes).hexdigest()
assert dat_hash == DAT_SHA256, "dat hash mismatch"
assert cov_hash == COV_SHA256, "cov hash mismatch"
print("input hashes verified", flush=True)

names = open(DAT_FILE).readline().split()
d = np.genfromtxt(DAT_FILE, names=True, dtype=None, encoding="utf-8")
N = len(d)
assert N == 1701, N
mu = np.asarray(d["MU_SH0ES"], dtype=float)
zhd = np.asarray(d["zHD"], dtype=float)
ra = np.asarray(d["RA"], dtype=float)
dec = np.asarray(d["DEC"], dtype=float)
assert np.all(np.isfinite(mu)) and np.all(np.isfinite(zhd))

raw = cov_bytes.decode("ascii").split("\n")
dim = int(raw[0].strip())
assert dim == 1701
vals = np.array([float(x) for x in raw[1:] if x.strip()], dtype=np.float64)
assert vals.size == 1701 * 1701
C = vals.reshape(1701, 1701)
print("data + covariance loaded", flush=True)

# ---- STEP 2: MODEL K(z) ----
zg = np.linspace(0.0, 3.0, 200001)
Eg = 1.0 / np.sqrt(OMEGA_M * (1 + zg) ** 3 + (1 - OMEGA_M))
cum = np.concatenate([[0.0], np.cumsum(0.5 * (Eg[1:] + Eg[:-1]) * np.diff(zg))])
I_z = np.interp(zhd, zg, cum)  # dimensionless comoving integral
K = 5.0 * np.log10(C_KMS * (1.0 + zhd) * I_z) + 25.0  # mu = -5log10(H0) + K

def unit_vec(ra_deg, dec_deg):
    ra_ = np.radians(ra_deg)
    dec_ = np.radians(dec_deg)
    return np.stack([np.cos(dec_) * np.cos(ra_),
                     np.cos(dec_) * np.sin(ra_),
                     np.sin(dec_)], axis=1)

def assign_cells(uv):
    return np.argmax(uv @ DIRS_XYZ.T, axis=1)

def fit_H0(idx):
    """Generalized least squares for a = -5 log10(H0). Returns (H0, sigma)."""
    idx = np.asarray(idx)
    r = mu[idx] - K[idx]
    Cs = C[np.ix_(idx, idx)]
    try:
        cho = linalg.cho_factor(Cs)
    except linalg.LinAlgError:
        failures.append({"stage": "fit", "n": len(idx)})
        return np.nan, np.nan
    ones = np.ones(len(idx))
    Cinv1 = linalg.cho_solve(cho, ones)
    Cinvr = linalg.cho_solve(cho, r)
    denom = float(ones @ Cinv1)
    a_hat = float(ones @ Cinvr) / denom
    sig_a = 1.0 / np.sqrt(denom)
    H0 = 10.0 ** (-a_hat / 5.0)
    sig_H0 = H0 * np.log(10.0) / 5.0 * sig_a
    return H0, sig_H0

# ---- STEP 3: OBSERVED ASSIGNMENT + FITS ----
SN_UV = unit_vec(ra, dec)
cell = assign_cells(SN_UV)
cell_counts = np.bincount(cell, minlength=N_DIR)
print("cell counts:", cell_counts.tolist(), flush=True)
assert cell_counts.min() > 0, "empty cell!"

H0_cell = np.zeros(N_DIR)
sig_cell = np.zeros(N_DIR)
for i in range(N_DIR):
    H0_cell[i], sig_cell[i] = fit_H0(np.where(cell == i)[0])
    print(f"cell {i}: n={cell_counts[i]} H0={H0_cell[i]:.3f} +- {sig_cell[i]:.3f}", flush=True)

H0_all, sig_all = fit_H0(np.arange(N))
print(f"ALL-SKY: H0={H0_all:.3f} +- {sig_all:.3f}", flush=True)

resid = H0_cell - H0_all
T_obs = float(np.max(np.abs(resid) / sig_cell))
print(f"T_obs (max |dH0|/sigma) = {T_obs:.4f}", flush=True)

# pairwise differences
pair_dH0 = H0_cell[:, None] - H0_cell[None, :]
pair_sig = np.sqrt(sig_cell[:, None] ** 2 + sig_cell[None, :] ** 2)
pair_z = pair_dH0 / pair_sig
imax = int(np.argmax(np.abs(pair_dH0)))
eff_pair = (int(imax // N_DIR), int(imax % N_DIR))
print(f"max pairwise |dH0| = {abs(pair_dH0[eff_pair]):.3f} km/s/Mpc "
      f"(cells {eff_pair[0]}-{eff_pair[1]}, z={pair_z[eff_pair]:.2f})", flush=True)

# ---- STEP 4: NULL (sky permutation) ----
rng = np.random.default_rng(SEED)
T_null = np.empty(N_NULL)
for k in range(N_NULL):
    perm = rng.permutation(N)
    cell_k = assign_cells(unit_vec(ra[perm], dec[perm]))
    Tk = 0.0
    for i in range(N_DIR):
        idx = np.where(cell_k == i)[0]
        if len(idx) == 0:
            failures.append({"stage": "null", "realization": k, "cell": i})
            continue
        h, s = fit_H0(idx)
        Tk = max(Tk, abs(h - H0_all) / s)
    T_null[k] = Tk
    if (k + 1) % 2000 == 0:
        print(f"null {k+1}/{N_NULL}", flush=True)

p_emp = float(np.mean(T_null >= T_obs))
p_pseudo = float((1 + np.sum(T_null >= T_obs)) / (1 + N_NULL))
print(f"p_empirical = {p_emp:.5f}  p_(1+k)/(1+N) = {p_pseudo:.5f}", flush=True)

# per-cell z vs all-sky (descriptive; formal correction is the max-T test)
z_cell = resid / sig_cell
# Bonferroni reference threshold for 9 two-sided tests at alpha=0.05
from scipy.stats import norm
bonf_thresh = float(norm.isf(0.05 / 2 / N_DIR))

# ---- STEP 5: SAVE ----
np.savez("nine_dir_results.npz",
         dirs_xyz=DIRS_XYZ, dirs_ra=DIRS_RA, dirs_dec=DIRS_DEC,
         assignment=cell, cell_counts=cell_counts,
         H0_cell=H0_cell, sig_cell=sig_cell,
         H0_allsky=H0_all, sig_allsky=sig_all,
         resid_vs_allsky=resid, T_obs=T_obs,
         pair_dH0=pair_dH0, pair_z=pair_z,
         T_null=T_null, p_empirical=p_emp, p_pseudocount=p_pseudo,
         z_cell_vs_allsky=z_cell, bonferroni_z_thresh=bonf_thresh,
         seed=SEED, n_null=N_NULL, omega_m=OMEGA_M,
         mu=mu, zhd=zhd, ra=ra, dec=dec)

with open("nine_dir_cells.csv", "w") as f:
    f.write("cell,dir_ra_deg,dir_dec_deg,n_sn,H0,sig_H0,resid_vs_allsky,z_vs_allsky\n")
    for i in range(N_DIR):
        f.write(f"{i},{DIRS_RA[i]:.6f},{DIRS_DEC[i]:.6f},{cell_counts[i]},"
                f"{H0_cell[i]:.6f},{sig_cell[i]:.6f},{resid[i]:.6f},{z_cell[i]:.4f}\n")

config = {
    "protocol": "ATHENA nine-direction Pantheon+SH0ES anisotropy",
    "directions": {"n": N_DIR, "method": "fibonacci_sphere",
                   "detail": "y_i=1-2*i/(n-1), phi_i=i*golden_angle; computed BEFORE data contact; frozen, no post-hoc adjustment"},
    "assignment": "nearest direction by max dot product (spherical Voronoi); each SN exactly once",
    "data_vector": "MU_SH0ES", "redshift": "zHD",
    "model": "flat LCDM, Omega_m=0.3 fixed for all fits; mu_th=-5log10(H0)+K(z); GLS analytic fit",
    "covariance": "full 1701x1701 stat+sys; exact submatrix per cell; never diagonalized",
    "null": {"method": "permute sky positions, keep (mu,C) fixed by SN index",
             "n_realizations": N_NULL, "seed": SEED,
             "statistic": "T=max_i |H0,i-H0,all|/sigma_i (max-T = FWER multiple-testing correction)"},
    "inputs": {"dat": DAT_FILE, "dat_sha256": dat_hash,
               "cov": COV_FILE, "cov_sha256": cov_hash},
    "results": {"H0_allsky": float(H0_all), "sig_allsky": float(sig_all),
                "T_obs": T_obs, "p_empirical": p_emp, "p_pseudocount": p_pseudo,
                "max_pairwise_dH0": float(abs(pair_dH0[eff_pair])),
                "max_pairwise_cells": [int(eff_pair[0]), int(eff_pair[1])],
                "bonferroni_z_thresh_0.05": bonf_thresh},
    "failures_exclusions": failures,
    "numpy": np.__version__,
}
with open("nine_dir_config.json", "w") as f:
    json.dump(config, f, indent=2)

hashes = {}
for fn in ["nine_dir_results.npz", "nine_dir_cells.csv", "nine_dir_config.json",
           "athena_nine_dir.py"]:
    h = hashlib.sha256(open(fn, "rb").read()).hexdigest()
    hashes[fn] = h
    print(f"sha256({fn}) = {h}")
with open("nine_dir_hashes.json", "w") as f:
    json.dump(hashes, f, indent=2)

print(f"done in {time.time()-t_start:.1f}s; failures: {len(failures)}", flush=True)
