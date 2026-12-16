"""Lane 1 geometry+gauge, 2026-12-14. Spec: SPEC.md (written before this run).
Tree EH KK reduction audit + corrected CP2xS2xS1 solve + flux/interval/orbifold
screen + qudit-encoded discrete register (classical simulation only)."""
import itertools, json, math, sys, time
sys.path.insert(0, "/home/hatch/workspace/hdqa")
import numpy as np
from athena_hdqa.core.qudit import Qudit, shift_operator, phase_operator, is_unitary

t0 = time.time()
MZ, MPL = 91.19, 1.22e19
A0 = [59.0, 29.57, 8.47]          # alpha^-1 (U1,SU2,SU3) at MZ
B = [41/10, -19/6, -7.0]
KAP = [1.0, 2/3, 1/8]
R = {}

def ainv(mu): return [A0[i] - B[i]/(2*math.pi)*math.log(mu/MZ) for i in range(3)]
def alpha(mu): return [1/x for x in ainv(mu)]
def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = (lo+hi)/2
        if (f(mid) > 0) == (flo > 0): lo = mid
        else: hi = mid
    return (lo+hi)/2

# ---- null control: prior FORCES-003 code as implemented (inverted V, kappa num.)
def prior_ratios(Mc):
    al = alpha(Mc)
    ba = math.sqrt((al[2]/al[1])*(KAP[1]/KAP[2]))
    bc = math.sqrt((al[0]/al[1])*(KAP[1]/KAP[0]))
    return ba, 1/bc
def prior_MD(Mc):
    ba, cb = prior_ratios(Mc)
    VK = 4*math.pi**4 * ba**2 * (ba*cb) / Mc**7
    return (VK*MPL**2)**(1/9), VK, ba, cb
Mc_prior = math.exp(bisect(lambda l: math.log(prior_MD(math.exp(l))[0]/math.exp(l)),
                           math.log(1e2), math.log(1e18)))
_, VKp, ba_p, cb_p = prior_MD(Mc_prior)
R["null_prior_code"] = dict(Mc_GeV=Mc_prior, b_over_a=ba_p, c_over_b=cb_p,
    c_over_a=ba_p*cb_p, reproduced_472=abs(Mc_prior-472.3) < 2.0,
    dim_check="V_K[GeV^-7]*M_Pl^2[GeV^2]=GeV^-5, ^(1/9) is not GeV; "
              "M_Pl^2/V_K=GeV^9, ^(1/9)=GeV",
    volume_factor_prior_code_to_10TeV_fixed_ratios=(1e4/Mc_prior)**16,
    scaling_prior_code="M_c ~ W^(1/16) at fixed ratios (M_D=M_c imposed)",
    scaling_corrected="M_c ~ W^(-1/2), M_D ~ W^(-1/2), M_D/M_c W-invariant "
                      "at fixed couplings (radii ~ sqrt(W), V ~ W^(7/2))")

# ---- corrected solve: alpha_i = 4W/(M_Pl^2 kappa_i R_i^2); M_D^9=M_Pl^2/(W V)
def solve_Mc(W=1.0):
    f = lambda l: math.log(alpha(math.exp(l))[2]) - math.log(4*W*math.exp(2*l)/(KAP[2]*MPL**2))
    return math.exp(bisect(f, math.log(1e3), math.log(1e22)))
def radii(Mc, W, mode, kap1=1.0):
    al = alpha(Mc); a = 1/Mc; kap = [kap1, KAP[1], KAP[2]]
    if mode == "fitted":
        c = math.sqrt(4*W/(MPL**2*kap[0]*al[0])); b = math.sqrt(4*W/(MPL**2*kap[1]*al[1]))
    elif mode == "equal": b = c = a
    elif mode == "prior_ratios": b = ba_p*a; c = ba_p*cb_p*a
    return a, b, c
def evaluate(W=1.0, mode="fitted", kap1=1.0, interval=False):
    Mc = solve_Mc(W); a, b, c = radii(Mc, W, mode, kap1)
    V = 2*math.pi**3*a**5*b**2 if interval else 4*math.pi**4*a**4*b**2*c
    MD = (MPL**2/(W*V))**(1/9)
    kap = [kap1, KAP[1], KAP[2]]; rad = [c, b, a]
    al_pred = [4*W/(MPL**2*kap[i]*rad[i]**2) for i in range(3)]
    ainv_MZ = [1/al_pred[i] + B[i]/(2*math.pi)*math.log(Mc/MZ) for i in range(3)]
    err = [(ainv_MZ[i]-A0[i])/A0[i]*100 for i in range(3)]
    return dict(W=W, mode=mode, Mc_GeV=Mc, MD_GeV=MD, MD_over_Mc=MD/Mc,
        a_GeVinv=a, b_GeVinv=b, c_GeVinv=c, b_over_a=b/a, c_over_a=c/a, c_over_b=c/b,
        inv_radii_GeV=[1/a, 1/b, 1/c], R_times_MD=[a*MD, b*MD, (a if interval else c)*MD],
        ainv_run_at_Mc=ainv(Mc), ainv_MZ_pred=ainv_MZ, ainv_MZ_err_pct=err,
        frozen_bars=dict(Mc_gt_10TeV=Mc > 1e4, MD_Mc_in_0p1_10=0.1 <= MD/Mc <= 10,
                         couplings_5pct=all(abs(e) <= 5 for e in err)),
        lightest_nominal_KK_GeV=1/max(a, b, c),
        first_KK_scalar_schematic_GeV=dict(CP2_sqrt12_over_a=math.sqrt(12)/a,
            S2_sqrt2_over_b=math.sqrt(2)/b, S1_1_over_c=1/c),
        ricci_eigenvalues_GeV2=dict(CP2_6_over_a2=6/a**2, S2_1_over_b2=1/b**2, S1=0.0, Minkowski4=0.0),
        ricci_CP2_over_S2=(6/a**2)/(1/b**2))

R["A_corrected_unwarped"] = evaluate()
R["A_equal_radii"] = evaluate(mode="equal")
R["A_prior_ratios"] = evaluate(mode="prior_ratios")
R["A_warp_formal"] = {f"log10W={w}": {k: evaluate(W=10.0**w)[k] for k in
    ("Mc_GeV", "MD_GeV", "MD_over_Mc", "R_times_MD")} for w in (-4, -2, 0, 2, 4)}
R["A_kappa1_sensitivity"] = {str(k): {x: evaluate(kap1=k)[x] for x in
    ("Mc_GeV", "MD_over_Mc", "c_over_a")} for k in (3/5, 1.0, 5/3)}
R["A_warp_isometry"] = ("Nonconstant invariant A(y) impossible: SU(3), SO(3), U(1) "
    "act transitively on CP2, S2, S1. Constant A is absorbed in g4. Warped A dead "
    "as a gauge-preserving deformation; formal W scan above only prices scale.")

# ---- B: spin-c flux index on CP2xS2
def index6(m, n): return ((m+1)*(m+2)//2)*(n+1)
R["B_flux"] = dict(
    index_formula="((m+1)(m+2)/2)(n+1), O(m) on CP2 x O(n) on S2, canonical spin-c",
    abs_index_3_in_m_n_m4_4=[[m, n, index6(m, n)] for m in range(-4, 5)
                             for n in range(-4, 5) if abs(index6(m, n)) == 3],
    reading="m=1,n=0: index 3 is ONE SU(3) antifundamental (H0(CP2,O(1))=C^3*), "
            "not 3 generations; m=0,n=2: SU(3) singlet x SO(3) triplet. Single line "
            "bundle gives one irrep, multiplicity 1. xS1: odd internal dim, no 4D "
            "chiral index. Flux leaves tree gauge kinetics at fixed radii unchanged.")

# ---- C: RS interval CP2xS2x(S1/Z2), L=a
R["C_interval"] = {}
for kL in (0.0, 1.0, 5.0, 11.55):
    W = 1.0 if kL == 0 else (1-math.exp(-2*kL))/(2*kL)
    e = evaluate(W=W, interval=True)
    R["C_interval"][f"kL={kL}"] = dict(W=W, **{k: e[k] for k in
        ("Mc_GeV", "MD_GeV", "MD_over_Mc", "b_over_a", "R_times_MD")},
        gauge="SU(3)xSO(3) only; U(1) isometry lost -> joint FAIL")
R["D_orbifold_brane"] = ("T^6/Z3 / magnetized tori: no continuous isometry, so no "
    "gauge group from the monograph mechanism (S9.4). Brane stacks add an action, "
    "tensions and a gauge origin the monograph does not contain; free tensions can "
    "fit any couplings, so no numerical fit is reported. Departure, needs David's ruling.")

# ---- qudit register (classical simulation; shift-stepped basis states)
registers = dict(candidate=["A", "B", "C", "D"], m=list(range(-4, 5)),
                 n=list(range(-4, 5)), log10W=[-4, -2, 0, 2, 4],
                 mode=["fitted", "equal", "prior_ratios"])
def qudit_values(vals):
    d = len(vals); q = Qudit(d, np.eye(d)[0]); X = shift_operator(d); out = []
    for _ in range(d):
        out.append(vals[int(np.argmax(q.probabilities()))]); q = q.apply(X)
    return out
qvals = {k: qudit_values(v) for k, v in registers.items()}
assert qvals == registers
integrity = {str(len(v)): dict(shift_unitary=bool(is_unitary(shift_operator(len(v)))),
             phase_unitary=bool(is_unitary(phase_operator(len(v))))) for v in registers.values()}

cache = {}
def screen(cand, m, n, lw, mode):
    W = 10.0**lw
    if cand == "D": return (False, False, "no continuous isometry / brane departure")
    if cand in "AB" and lw != 0: return (False, False, "nonconstant warp breaks isometry")
    if cand == "A" and (m, n) != (0, 0): return (False, False, "not canonical A (flux is B)")
    if cand == "C" and ((m, n) != (0, 0) or lw > 0): return (False, False, "C: no flux here, RS W<=1")
    key = (cand, lw, mode)
    if key not in cache: cache[key] = evaluate(W=W, mode=mode, interval=(cand == "C"))
    e = cache[key]; bars = all(e["frozen_bars"].values())
    if cand == "C": return (False, False, "U(1) missing")
    gauge = bars
    joint = False  # A: no chiral index; B: xS1 odd dim, index3 = one irrep not 3 gens
    return (gauge, joint, f"6D index {index6(m,n)}" if cand == "B" else "no chiral index")

def search(vals):
    g, j, total = [], [], 0
    for t in itertools.product(vals["candidate"], vals["m"], vals["n"], vals["log10W"], vals["mode"]):
        total += 1; gauge, joint, why = screen(*t)
        if gauge: g.append([*t, why])
        if joint: j.append([*t, why])
    return total, g, j
total_q, gauge_q, joint_q = search(qvals)
total_c, gauge_c, joint_c = search(registers)
qudit = dict(registers={k: dict(dimension=len(v), values=v) for k, v in registers.items()},
    total_basis_tuples=total_q, seed=None, deterministic=True,
    code="~/workspace/hdqa/athena_hdqa/core/qudit.py (Qudit, shift_operator, phase_operator)",
    integrity=integrity, classical_baseline_match=(total_q, gauge_q, joint_q) == (total_c, gauge_c, joint_c),
    gauge_bar_survivors=gauge_q, joint_gauge_plus_3gen_chiral_survivors=joint_q,
    claim="classical simulation / explicit multi-state encoding only; evaluation is "
          "classical per basis index; no quantum, speedup, or evidence-by-qudit claim")
R["register_summary"] = dict(total=total_q, gauge_survivors=len(gauge_q),
    joint_survivors=len(joint_q), baseline_match=qudit["classical_baseline_match"])
R["runtime_s"] = time.time()-t0

with open("results.json", "w") as f: json.dump(R, f, indent=2)
with open("qudit_register.json", "w") as f: json.dump(qudit, f, indent=2)
print(json.dumps(R, indent=2))
print(f"\nregister: {total_q} tuples, gauge survivors {len(gauge_q)}, "
      f"joint {len(joint_q)}, baseline match {qudit['classical_baseline_match']}")
print("gauge survivors:", gauge_q)
print(f"runtime {R['runtime_s']:.3f} s")
