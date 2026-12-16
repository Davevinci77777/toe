#!/usr/bin/env python3
"""Lane 7: explicit bounded candidates only. Spec: SPEC_FROZEN.md (frozen first).
Classical arithmetic; qudit register is a classical simulation / encoding check."""
import json, math, sys, hashlib
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path.home()/"workspace/hdqa"))
from athena_hdqa.core.qudit import Qudit, is_unitary, weyl_residual, shift_operator, phase_operator

OUT = Path(__file__).resolve().parent
HBARC_eV_m = 1.973269804e-7      # hbar*c
H_eV_s     = 4.135667696e-15     # Planck constant
KPC_m      = 3.08567758149137e19
MPC_m      = 1e3*KPC_m
AU_m       = 1.495978707e11
ALPHA_MAX  = 1e-4                # frozen generous lane bar, NOT a quoted limit
CASSINI    = {"gamma_minus_1": 2.1e-5, "sigma": 2.3e-5}   # verified by search
RS_KPC = [0.5, 1, 3, 10, 30, 100]
F_GRID = [0.1, 1, 2, 5]
MC_GeV, BAR_TeV, F_GW = 472.3, 10.0, 100.0

rows=[]
for rs in RS_KPC:
    lam = rs*KPC_m
    m0_eV = HBARC_eV_m/lam
    for f in F_GRID:
        a_best = f                      # alpha>=f anywhere (x=0 best case)
        a_rs   = f*math.e/2             # to get extra/baryonic=f at r=r_s
        gam    = -2*a_best/(1+a_best)   # local PPN gamma-1, best-case alpha
        rows.append(dict(
            r_s_kpc=rs, f=f, m0_eV=m0_eV,
            alpha_best_case=a_best, alpha_at_r_s=a_rs,
            alpha_best_over_bar=a_best/ALPHA_MAX,
            alpha_rs_over_bar=a_rs/ALPHA_MAX,
            gamma_minus_1_best_case=gam,
            cassini_sigma_best_case=(gam-CASSINI["gamma_minus_1"])/CASSINI["sigma"],
            eta_slip_at_r_s=(1-f/2)/(1+f/2),          # alpha*e^-1 = f/2
            lensing_over_newtonian=1.0,               # (Phi+Psi)/2 = Phi_N
            isl_shape_dev_1AU=abs(math.expm1(-AU_m/lam)+(AU_m/lam)*math.exp(-AU_m/lam)),
            isl_shape_dev_50um=abs(math.expm1(-50e-6/lam)+(50e-6/lam)*math.exp(-50e-6/lam)),
            hierarchy_Mc_over_m0=(MC_GeV*1e9)/m0_eV,
            verdict_C1="FAIL" if a_best>ALPHA_MAX else "PASS"))

kk = dict(M_c_GeV=MC_GeV, frozen_bar_TeV=BAR_TeV,
          bar_over_Mc=(BAR_TeV*1e3)/MC_GeV,
          length_m=HBARC_eV_m/(MC_GeV*1e9),
          frequency_Hz=(MC_GeV*1e9)/H_eV_s,
          frequency_over_100Hz=((MC_GeV*1e9)/H_eV_s)/F_GW,
          lab_scale_50um_over_length=50e-6/(HBARC_eV_m/(MC_GeV*1e9)),
          verdict="FAIL frozen M_c>10TeV bar" if MC_GeV<=BAR_TeV*1e3 else "PASS")
gw = dict(f_Hz=F_GW, photon_E_eV=H_eV_s*F_GW,
          tensor_zero_mode="c_T=c, mu_leak=0 by construction (minimal compact reduction)",
          massive_mode_vg_over_c_minus_1={str(rs): -0.5*((HBARC_eV_m/(rs*KPC_m))/(H_eV_s*F_GW))**2
                                          for rs in RS_KPC},
          illustrative_mu_leak_per_Mpc={f"{p}% loss over 40 Mpc": -math.log(1-p/100)/40
                                        for p in (1,10)},
          note="dispersion = magnitude for a massive extra mode, amplitude unspecified; "
               "mu values illustrative, not bounds; GB c_T shift undefined")

# --- qudit register encoding (d=24) + classical baseline ---
logs=[math.log10(r["alpha_rs_over_bar"]) for r in rows]
assert all(0<=v<=6 for v in logs), "phase range would clip"
d=len(rows); theta=np.array([math.pi*v/6 for v in logs])
q0=Qudit(d, np.ones(d)/math.sqrt(d))
U=np.diag(np.exp(1j*theta)).astype(np.complex128)
q1=q0.apply(U)
decoded=[float(np.angle(q1.state[i])*6/math.pi) for i in range(d)]
baseline_hash=hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()
qudit=dict(dimension=d, cells=[dict(index=i,r_s_kpc=r["r_s_kpc"],f=r["f"],
             log10_alpha_rs_over_bar=logs[i], phase_rad=float(theta[i]),
             decoded_log10=decoded[i]) for i,r in enumerate(rows)],
  norm=float(np.linalg.norm(q1.state)), diagonal_unitary=bool(is_unitary(U)),
  shift_unitary=bool(is_unitary(shift_operator(d))),
  phase_unitary=bool(is_unitary(phase_operator(d))),
  weyl_residual_d24=float(weyl_residual(d)),
  max_roundtrip_error=max(abs(a-b) for a,b in zip(logs,decoded)),
  probabilities_unchanged=bool(np.allclose(q0.probabilities(),q1.probabilities())),
  classical_baseline_sha256=baseline_hash,
  honesty="classical simulation of a d=24 register; encoding/bookkeeping integrity "
          "only, no quantum hardware, speedup, or physical evidence")
res=dict(spec="SPEC_FROZEN.md", alpha_max_lane_bar=ALPHA_MAX, cassini=CASSINI,
         C1_unscreened=rows, C5_KK=kk, C6_GW=gw,
         undefined=dict(C0_free="no fifth force, no sourced profile (beta=0)",
           C2_literal_trace="EP composition factor not derived; no MICROSCOPE number/verdict",
           C3_screened_dark_nonlocal="not in monograph as written; UNPOSED",
           C4_saturating="no Psi defined; alpha/slip UNDEFINED",
           GB_cT="alpha_GB+background unspecified"))
(OUT/"results.json").write_text(json.dumps(res,indent=2)+"\n")
(OUT/"qudit_register.json").write_text(json.dumps(qudit,indent=2)+"\n")
print(f"C1 cells={d} all FAIL={all(r['verdict_C1']=='FAIL' for r in rows)}")
for f in F_GRID:
    r=[x for x in rows if x['f']==f][0]
    print(f" f={f}: alpha_best={r['alpha_best_case']} ({r['alpha_best_over_bar']:.0f}x bar) "
          f"alpha(r_s)={r['alpha_at_r_s']:.4f} gamma-1={r['gamma_minus_1_best_case']:.4f} "
          f"Cassini {r['cassini_sigma_best_case']:.0f} sigma  eta(r_s)={r['eta_slip_at_r_s']:.4f}")
for rs in RS_KPC:
    r=[x for x in rows if x['r_s_kpc']==rs][0]
    print(f" r_s={rs} kpc: m0={r['m0_eV']:.3e} eV  ISLdev(1AU)={r['isl_shape_dev_1AU']:.3e} "
          f"M_c/m0={r['hierarchy_Mc_over_m0']:.3e}  GWdisp={gw['massive_mode_vg_over_c_minus_1'][str(rs)]:.3e}")
print("KK", json.dumps(kk,indent=1)); print("GW mu illustrative", gw["illustrative_mu_leak_per_Mpc"])
print(f"qudit d={d} unitary={qudit['diagonal_unitary']} weyl={qudit['weyl_residual_d24']:.3e} "
      f"roundtrip={qudit['max_roundtrip_error']:.3e} probs_unchanged={qudit['probabilities_unchanged']}")
print("OK")
