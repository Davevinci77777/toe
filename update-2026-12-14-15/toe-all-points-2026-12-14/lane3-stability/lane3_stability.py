#!/usr/bin/env python3
"""Lane 3 stability, bounded screens per SPEC.md. Classical, lightweight."""
import json, sys, itertools
import numpy as np
import sympy as sp
sys.path.insert(0, "/home/hatch/workspace/hdqa")
from athena_hdqa.core.qudit import Qudit, is_unitary, weyl_residual

out = {}

# 1. Scalar KK spectra (unit reference; bulk mass adds m^2 to every level)
spec = {
 "S1":  [{"n":n, "m2":float(n*n), "deg":1 if n==0 else 2} for n in range(8)],
 "S2":  [{"l":l, "m2":float(l*(l+1)), "deg":2*l+1} for l in range(8)],
 "CP2": [{"k":k, "m2":float(4*k*(k+2)), "deg":(k+1)**3} for k in range(8)],
}
t2 = {}
for n1,n2 in itertools.product(range(-4,5), repeat=2):
    t2[n1*n1+n2*n2] = t2.get(n1*n1+n2*n2,0)+1
spec["T2"] = [{"m2":float(m), "deg":t2[m]} for m in sorted(t2)[:8]]
out["scalar_kk"] = {k: {"levels":v, "min_m2":min(x["m2"] for x in v),
                        "all_nonneg": all(x["m2"]>=0 for x in v),
                        "zero_mode_m2_equals_bulk_m2": True} for k,v in spec.items()}

# 2. Moduli potentials, Einstein frame. U in S=(M^2/2)int[R-K(sigma')^2-U]
s,d,R,c,f = sp.symbols('sigma d R_K c f', positive=True)
U_EH = -R*sp.exp(-(d+2)*s)
U_L  = U_EH + c*sp.exp(-d*s)
# EH+Lambda extremum: exp(-2s)=d c/((d+2)R); Hessian there, symbolic
y = sp.symbols('y', positive=True)   # y=exp(-2 sigma), factor exp(-d sigma) out
Upp_L = -(d+2)**2*R*y + d**2*c       # U''/exp(-d sigma)
Upp_L_ext = sp.simplify(Upp_L.subs(y, d*c/((d+2)*R)))
out["moduli"] = {
 "S1_no_potential": {"moduli":1, "U":0, "hessian_eigenvalues":[0.0], "stabilized":False},
 "T2_no_potential": {"moduli":3, "note":"2 radii + angle; R_K=0",
                     "hessian_eigenvalues":[0.0,0.0,0.0], "stabilized":False},
 "positive_curvature_EH_only": {
   "U":str(U_EH), "dU_dsigma":str(sp.diff(U_EH,s)),
   "stationary_point":None, "behaviour":"monotonic; U->-inf as sigma->-inf (collapse), U->0- as sigma->+inf",
   "Upp":str(sp.diff(U_EH,s,2)), "stabilized":False},
 "EH_plus_Lambda_positive": {
   "extremum_exp_minus_2sigma":"d*c/((d+2)*R_K)",
   "Upp_at_extremum_over_exp_minus_dsigma":str(Upp_L_ext),
   "verdict":"U''=-2*d*c*exp(-d sigma) < 0 always: the only extremum is a maximum. Route dead for any d,R_K>0,c>0.",
   "stabilized":False},
}
# CP2 explicit flux stabilization: d=4, R_K=24; solve c,f from U(0)=0, U'(0)=0
cc,ff = sp.symbols('c f')
sol = sp.solve([cc-24+ff, 144-4*cc-8*ff],[cc,ff], dict=True)[0]
c0,f0 = float(sol[cc]), float(sol[ff])
def U(sig,c=c0,f=f0): return c*np.exp(-4*sig)-24*np.exp(-6*sig)+f*np.exp(-8*sig)
def Upp(sig,c=c0,f=f0): return 16*c*np.exp(-4*sig)-36*24*np.exp(-6*sig)+64*f*np.exp(-8*sig)
sig_max = -0.5*np.log(0.5)
sens=[]
for dc,df in [(0,0),(.1,0),(-.1,0),(0,.1),(0,-.1),(.1,.1)]:
    c1,f1=c0*(1+dc),f0*(1+df)
    # U'=0  <=>  8 f1 y^2 -144 y +4 c1 =0, y=exp(-2 sigma); larger y = local min
    disc=144**2-128*f1*c1
    if disc<0:
        sens.append({"dc":dc,"df":df,"local_min":None}); continue
    y=(144+np.sqrt(disc))/(16*f1); sg=-0.5*np.log(y)
    sens.append({"dc":dc,"df":df,"sigma_local_min":round(float(sg),4),
                 "U_local_min":round(float(U(sg,c1,f1)),6),
                 "Upp":round(float(Upp(sg,c1,f1)),4),
                 "note":"U>0 = metastable dS, global infimum 0 at decompactification" if U(sg,c1,f1)>1e-9 else "U<=0"})
out["moduli"]["CP2_flux_Lambda_toy"] = {
 "assumptions":"d=4, FS CP2 R_K=24 (unit ref), internal 2-form flux prop. to Kahler form + Lambda_D; "
               "c=2Lambda_D and flux coeff f SOLVED from U(0)=0,U'(0)=0 (2 tunings); flux integer/normalization, "
               "backreaction on shape, and GB term NOT checked; flux stabilization named in monograph S9.7 and T_AB said to include flux, but whole-file grep found no explicit form-field action/coefficient; this 2-form is this lane's explicit choice",
 "c":c0,"f":f0,"U_at_0":float(U(0.0)),"Upp_at_0":float(Upp(0.0)),
 "kinetic_K_d(d+2)/2":12, "canonical_m2":float(Upp(0.0)/12), "canonical_m":float(np.sqrt(Upp(0.0)/12)),
 "other_extremum":{"sigma":float(sig_max),"U":float(U(sig_max)),"Upp":float(Upp(sig_max)),
                   "type":"maximum; barrier to decompactification U->0+"},
 "sensitivity_10pct":sens, "stabilized_in_toy":True}
out["moduli"]["RS_GoldbergerWise_ledger_only"] = {
 "k_rc":11.55,"Vpp":">0 (ledger)","Lambda_pi_GeV":425,"m1_TeV":1.63,
 "status":"mechanism valid, hierarchy branch LHC-excluded (Gate 5); not rerun, no runner held; not monograph K"}

# 3. GB kinetic condition (known, source-flagged in SPEC; maximally symmetric only)
out["gauss_bonnet"] = {
 "condition":"1+2(D-3)(D-4) alpha_GB K > 0,  K=R/(D(D-1))",
 "flat_background":"K=0 -> coefficient 1: GB contributes nothing at linear order around flat space, no ghost",
 "thresholds_alphaK":{str(D): -1.0/(2*(D-3)*(D-4)) for D in range(5,12)},
 "D4":"GB topological, no dynamics",
 "applies_to_monograph":False,
 "why":"M4 x K is not maximally symmetric; S7.6 writes R+alpha_GB(GB) (relative normalization as used here; that copy drops the minus before 4R_AB R^AB), whole-file grep found alpha_GB only symbolic / ->0 limit, no numeric value or sign"}

# 4. Quadratic scalar
out["quadratic_scalar"] = {"action":"-1/2 int[(grad Phi)^2+m^2 Phi^2] (S2.6)",
 "kinetic_sign":"correct (Z_Phi=1>0) as written, minimal coupling, no GB mixing computed",
 "tachyon":"iff m^2<0; m^2>=0 is an input, not derived",
 "zero_mode":"m_0 = m exactly (Laplacian zero mode), so r_s=1/m_0 is the input bulk mass, not geometry; m=0 gives r_s infinite. Caveat: S9.8 writes (-lap+V(y))f0=m0^2 f0 with V(y) unspecified; a specified V could shift m0, none is given"}

# 5. Qudit classical encoding vs baseline
reg={}
for name,v in spec.items():
    lam=np.array([x["m2"] for x in v],dtype=float); n=len(lam)
    q=Qudit(n, np.ones(n)/np.sqrt(n))
    Uu=np.diag(np.exp(-1j*lam*0.1))
    q2=q.apply(Uu)
    reg[name]={"dimension":n,"eigenvalues":lam.tolist(),"unitary":bool(is_unitary(Uu)),
               "weyl_residual":float(weyl_residual(n)),
               "probabilities_after":np.round(q2.probabilities(),12).tolist(),
               "baseline_match":bool(np.allclose(q2.probabilities(),1/n))}
out["qudit"]={"kind":"classical encoding/integrity only; diagonal phases change no probabilities; no advantage, baseline = direct eigenvalues",
              "registers":reg}

json.dump(out, open("results.json","w"), indent=2)
json.dump(out["qudit"], open("qudit_register.json","w"), indent=2)
print(json.dumps(out,indent=2))
