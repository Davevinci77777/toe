"""Lane 4 Part B: frozen SPARC test. Spec SPEC.md sha256 in SPEC.sha256.
Protocol identical to dv_pilot_v05_holdout.py; new models per spec."""
import json, sys, time
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, '/home/hatch/workspace/hdqa/athena_hdqa/core')
from qudit import Qudit, integrity_report  # noqa

T0 = time.perf_counter(); G_GRAV = 4.3009e-6; A0 = 3700.0

def load_tsv(p):
    rows = []
    for line in open(p):
        if line.startswith('#') or not line.strip(): continue
        parts = line.rstrip('\n').split('\t')
        if parts[0].strip() in ('', 'Name'): continue
        rows.append(parts)
    return rows

t1 = load_tsv('/home/hatch/workspace/harness/sparc/table1.tsv')
t2 = load_tsv('/home/hatch/workspace/harness/sparc/table2.tsv')
gals = []
for r in t1:
    try:
        if int(r[14]) in (1, 2) and int(r[2]) < 5: gals.append(r[0].strip())
    except Exception: pass
pts = {}
for r in t2:
    if r[0].strip() in gals:
        pts.setdefault(r[0].strip(), []).append([float(x) for x in r[2:7]])
DATA = {}
for g in gals:
    if g not in pts: continue
    a = np.array(pts[g]); m = a[:, 2] > 0; a = a[m]
    if len(a) >= 6: DATA[g] = a
print(f"galaxies={len(DATA)} points={sum(len(a) for a in DATA.values())}")

def vbar2(Vg, Vd, ups): return np.sign(Vg)*Vg**2 + ups*Vd**2
def sq_(v2): return np.sqrt(np.maximum(v2, 1e-9))
def m_null(R,Vg,Vd,ups): return sq_(vbar2(Vg,Vd,ups))
def m_yuk(R,Vg,Vd,alpha,rs,ups):
    vb = vbar2(Vg,Vd,ups)
    return sq_(vb + np.maximum(vb,0)*alpha*(1+R/rs)*np.exp(-R/rs))
def m_orig(R,Vg,Vd,Vinf,rs,ups): return sq_(vbar2(Vg,Vd,ups)+Vinf**2*(1-np.exp(-R/rs)))
def m_sq(R,Vg,Vd,Vinf,rs,ups): return sq_(vbar2(Vg,Vd,ups)+Vinf**2*(1-np.exp(-(R/rs)**2)))
def m_burk(R,Vg,Vd,r0,rho0,ups):
    x = R/r0
    me = 2*np.pi*rho0*r0**3*(np.log(1+x)+0.5*np.log(1+x**2)-np.arctan(x))
    return sq_(vbar2(Vg,Vd,ups)+G_GRAV*me/np.maximum(R,1e-9))
def mond_v(R,Vg,Vd,ups,a0):
    gN = np.maximum(vbar2(Vg,Vd,ups),0)/R
    return sq_(R*(gN+np.sqrt(gN**2+4*gN*a0))/2)

def fit(fn, a, p0s, bounds):
    R,Vo,eV,Vg,Vd = a[:,0],a[:,1],a[:,2],a[:,3],a[:,4]; best=None
    for p0 in p0s:
        s = least_squares(lambda p:(fn(R,Vg,Vd,*p)-Vo)/eV, p0, bounds=bounds, max_nfev=3000)
        if best is None or s.cost < best.cost: best = s
    return [float(x) for x in best.x], float(2*best.cost)

DV_P0 = [[150,5,.5],[80,2,.4],[220,10,.6]]; DV_B = ([10,.5,.1],[400,100,2.0])
PER = {  # name: (fn, p0s, bounds, k)
 'null':  (m_null, [[.5],[.3],[.8]], ([.1],[2.0]), 1),
 'yukawa':(m_yuk, [[3,5,.5],[10,20,.4],[1,2,.6]], ([0,.5,.1],[30,100,2.0]), 3),
 'orig':  (m_orig, DV_P0, DV_B, 3),
 'sq':    (m_sq, DV_P0, DV_B, 3),
 'burk':  (m_burk, [[8,1e7,.5],[3,1e6,.4],[20,1e8,.6]], ([.5,1e5,.1],[50,1e9,2.0]), 3),
 'mond_fixed': (lambda R,Vg,Vd,u: mond_v(R,Vg,Vd,u,A0), [[.5],[.3],[.8]], ([.1],[2.0]), 1),
}
res = {g: {'n': int(len(a))} for g,a in DATA.items()}
params = {g: {} for g in DATA}
for name,(fn,p0s,b,k) in PER.items():
    t=time.perf_counter()
    for g,a in DATA.items():
        p,c2 = fit(fn,a,p0s,b); res[g][name]=c2; params[g][name]=p
    print(f"{name} {time.perf_counter()-t:.1f}s total_chi2={sum(res[g][name] for g in DATA):.1f}")

def profile(name, grid, make_fn, p0s, bounds, k):
    t=time.perf_counter(); curve=[]
    for gv in grid:
        tot=0.0; per={}
        for g,a in DATA.items():
            p,c2 = fit(make_fn(gv),a,p0s,bounds); tot+=c2; per[g]=(p,c2)
        curve.append((float(gv), float(tot), per))
    gv,tot,per = min(curve, key=lambda z:z[1])
    for g,(p,c2) in per.items(): res[g][name]=c2; params[g][name]=p
    print(f"{name} {time.perf_counter()-t:.1f}s best_global={gv} total_chi2={tot:.1f}")
    return gv, [(v,c) for v,c,_ in curve]

rs_grid = np.logspace(np.log10(0.5), 2, 41)
best_rs, rs_curve = profile('orig_universal_rs', rs_grid,
    lambda rs: (lambda R,Vg,Vd,V,u: m_orig(R,Vg,Vd,V,rs,u)),
    [[150,.5],[80,.4],[220,.6]], ([10,.1],[400,2.0]), 2)
a0_grid = np.logspace(np.log10(500), np.log10(15000), 25)
best_a0, a0_curve = profile('mond_global_a0', a0_grid,
    lambda a0: (lambda R,Vg,Vd,u: mond_v(R,Vg,Vd,u,a0)),
    [[.5],[.3],[.8]], ([.1],[2.0]), 1)
vu_grid = np.arange(10, 401, 5.0)
best_vu, vu_curve = profile('exp_universal_V', vu_grid,
    lambda Vu: (lambda R,Vg,Vd,u: sq_(vbar2(Vg,Vd,u)+Vu**2)),
    [[.5],[.3],[.8]], ([.1],[2.0]), 1)

K = {'null':1,'yukawa':3,'orig':3,'sq':3,'burk':3,'mond_fixed':1,
     'orig_universal_rs':2,'mond_global_a0':1,'exp_universal_V':1}
GLOBAL = {'orig_universal_rs':1,'mond_global_a0':1,'exp_universal_V':1}
N=len(DATA); NPTS=sum(len(a) for a in DATA.values())
summary={}
for name,k in K.items():
    med=float(np.median([res[g][name]/(res[g]['n']-k) for g in DATA]))
    tot=float(sum(res[g][name] for g in DATA)); kt=k*N+GLOBAL.get(name,0)
    summary[name]={'median_chi2_dof':med,'total_chi2':tot,'k_total':kt,
                   'AIC':tot+2*kt,'mean_chi2_dof':float(np.mean([res[g][name]/(res[g]['n']-k) for g in DATA]))}
wins={n:0 for n in K}
for g in DATA: wins[min(K, key=lambda n: res[g][n])]+=1
for n in K: summary[n]['wins_by_chi2']=wins[n]
rs_per=[params[g]['orig'][1] for g in DATA]; vinf_per=[params[g]['orig'][0] for g in DATA]
yuk_rs=[params[g]['yukawa'][1] for g in DATA]; yuk_al=[params[g]['yukawa'][0] for g in DATA]
bars={
 'B-YUK_yukawa_median<=3.0': bool(summary['yukawa']['median_chi2_dof']<=3.0),
 'B-UNI_universal_rs_median<=3.0': bool(summary['orig_universal_rs']['median_chi2_dof']<=3.0),
 'B-MOND_mond_fixed_median<=3.0': bool(summary['mond_fixed']['median_chi2_dof']<=3.0),
 'B-EXP_exp_universal_V_median<=3.0': bool(summary['exp_universal_V']['median_chi2_dof']<=3.0),
 'B-AIC_mond_fixed_AIC<yukawa_AIC': bool(summary['mond_fixed']['AIC']<summary['yukawa']['AIC']),
 'CONTROL_null_median>=10x_sq': bool(summary['null']['median_chi2_dof']>=10*summary['sq']['median_chi2_dof']),
}
out={'n_galaxies':N,'n_points':NPTS,'summary':summary,'bars':bars,
 'best_universal_rs_kpc':best_rs,'best_global_a0':best_a0,'best_universal_V_km_s':best_vu,
 'universal_rs_degradation_median_ratio': summary['orig_universal_rs']['median_chi2_dof']/summary['orig']['median_chi2_dof'],
 'pergalaxy_orig_rs_kpc':{'min':min(rs_per),'median':float(np.median(rs_per)),'max':max(rs_per),
   'p16':float(np.percentile(rs_per,16)),'p84':float(np.percentile(rs_per,84))},
 'pergalaxy_orig_Vinf':{'min':min(vinf_per),'median':float(np.median(vinf_per)),'max':max(vinf_per)},
 'yukawa_alpha':{'min':min(yuk_al),'median':float(np.median(yuk_al)),'max':max(yuk_al)},
 'yukawa_rs_kpc':{'min':min(yuk_rs),'median':float(np.median(yuk_rs)),'max':max(yuk_rs)},
 'rs_profile_curve':rs_curve,'a0_profile_curve':a0_curve,'vu_profile_curve':vu_curve,
 'per_galaxy_chi2':res,'per_galaxy_params':params,'runtime_s':time.perf_counter()-T0}
json.dump(out, open('results.json','w'), indent=2)

# Qudit register: classical Akaike-weight encoding, d=8
models=['null','yukawa','orig','sq','orig_universal_rs','mond_fixed','exp_universal_V','burk']
aics=np.array([summary[m]['AIC'] for m in models]); d=aics-aics.min()
w=np.exp(-d/2); w=w/w.sum()
state=np.sqrt(w).astype(complex); state=state/np.linalg.norm(state)
qd=Qudit(8, state); uni=Qudit(8, np.ones(8,dtype=complex)/np.sqrt(8))
reg={'dimension':8,'basis_models':models,
 'parameters_per_basis':{m:{'k_per_galaxy':K[m],'global':GLOBAL.get(m,0),
   'AIC':summary[m]['AIC'],'median_chi2_dof':summary[m]['median_chi2_dof']} for m in models},
 'delta_AIC':d.tolist(),'akaike_weights':w.tolist(),
 'state_amplitudes_real':[float(z.real) for z in qd.state],
 'probabilities':[float(x) for x in qd.probabilities()],
 'uniform_baseline_probabilities':[float(x) for x in uni.probabilities()],
 'integrity':{str(k):{kk:(bool(vv) if isinstance(vv,(bool,np.bool_)) else float(vv)) for kk,vv in v.items()} for k,v in integrity_report((8,)).items()},
 'note':'Classical evidence-weight bookkeeping in a qudit register. No quantum advantage or quantum-physics claim; weights collapse if AIC gaps are large, which is itself the result.'}
json.dump(reg, open('qudit_register.json','w'), indent=2)

print(f"\nN={N} points={NPTS}")
for n,s in summary.items():
    print(f"{n:20s} median={s['median_chi2_dof']:.2f} mean={s['mean_chi2_dof']:.2f} "
          f"total_chi2={s['total_chi2']:.1f} k={s['k_total']} AIC={s['AIC']:.1f} wins={s['wins_by_chi2']}")
print('bars', json.dumps(bars, indent=2))
print(f"best rs={best_rs:.3f} kpc  best a0={best_a0:.0f}  best Vu={best_vu} km/s")
print('pergal rs', out['pergalaxy_orig_rs_kpc']); print('pergal Vinf', out['pergalaxy_orig_Vinf'])
print('yuk alpha', out['yukawa_alpha'], 'rs', out['yukawa_rs_kpc'])
print('akaike weights', dict(zip(models, np.round(w,6))))
print(f"TOTAL {time.perf_counter()-T0:.1f}s DONE")
