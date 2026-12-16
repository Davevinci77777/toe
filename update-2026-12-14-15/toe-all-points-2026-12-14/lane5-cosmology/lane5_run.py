#!/usr/bin/env python3
"""Lane 5 cosmology per SPEC.md frozen 2026-12-14. No retuning."""
import csv, json, sys, math
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, '/home/hatch/workspace/hdqa')
from athena_hdqa.core.qudit import Qudit, weyl_residual, shift_operator, phase_operator, is_unitary

OUT='/home/hatch/workspace/goals/unified-physics-theory-d-vector-framework/files/toe-all-points-2026-12-14/lane5-cosmology'
C=299792.458; H0=72.5; DH=C/H0; OMB=0.049; h=0.725
OMG=2.473e-5/h**2; OMR=OMG*(1+0.2271*3.044); SIG8=0.811
RSD=[(0.38,0.497,0.045),(0.51,0.459,0.038),(0.70,0.473,0.041),(0.85,0.315,0.095),(1.48,0.462,0.045)]
DV=[(0.295,7.93,0.15),(1.491,26.07,0.67)]
ANISO=[(0.510,13.62,0.25,20.98,0.61),(0.706,16.85,0.32,20.08,0.60),(0.930,21.71,0.28,17.88,0.35),
       (1.317,27.79,0.69,13.82,0.42),(2.330,39.71,0.94,8.52,0.17)]
ZSTAR=1089.92; ZD=1060.0; THETA100=1.04092

rows=list(csv.DictReader(open('/home/hatch/workspace/harness/stoe_stepB3_scan.csv')))
surv=[dict(mu=float(r['mu']),phi_i=float(r['phi_i']),OL=float(r['Omega_LambdaD']),
           age_csv=float(r['age_gyr']),chi2_csv=float(r['chi2_shape']))
      for r in rows if r['category']=='valid' and 13.1<=float(r['age_gyr'])<=14.5 and float(r['chi2_shape'])<=1768.97]
print(f"survivors={len(surv)} Omega_gamma={OMG:.6e} Omega_r={OMR:.6e} DH={DH:.2f} Mpc")

def background(mu,phi_i,OL,rad):
    ai=1e-7 if rad else 1e-4; xi=math.log(ai); Or=OMR if rad else 0.0
    def rhs(x,y):
        phi,psi,tau,I,J=y; a=math.exp(x)
        E2=OMB*a**-3+Or*a**-4+(psi**2+mu**2*phi**2)/6+OL; E=math.sqrt(E2)
        R=3*OMB*a/(4*OMG); cs=1/math.sqrt(3*(1+R))
        return [psi/E,-3*psi-mu**2*phi/E,1/E,math.exp(-x)/E,math.exp(-x)*cs/E]
    s=solve_ivp(rhs,[xi,0.0],[phi_i,0,0,0,0],method='LSODA',rtol=1e-9,atol=1e-12,dense_output=True,max_step=0.05)
    assert s.success, s.message
    return s,Or,ai

def quantities(s,mu,OL,Or):
    def at(x):
        phi,psi,tau,I,J=s.sol(x); a=math.exp(x); T=(psi**2+mu**2*phi**2)/6
        E2=OMB*a**-3+Or*a**-4+T+OL
        dE2=-3*OMB*a**-3-4*Or*a**-4-psi**2
        return dict(phi=float(phi),psi=float(psi),tau=float(tau),I=float(I),J=float(J),
                    a=a,Tphi=float(T),E=math.sqrt(E2),E2=float(E2),dlnE=float(dE2/(2*E2)))
    return at

def growth(at,clustering=False):
    xi=math.log(1e-3)
    def rhs(x,y):
        q=at(x); S=OMB*q['a']**-3+(q['Tphi'] if clustering else 0.0)
        return [y[1],-(2+q['dlnE'])*y[1]+1.5*S/q['E2']*y[0]]
    s=solve_ivp(rhs,[xi,0.0],[1e-3,1e-3],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True,max_step=0.02)
    assert s.success
    D0=float(s.sol(0.0)[0])
    def fs8(z):
        D,Dp=s.sol(math.log(1/(1+z))); return float((Dp/D)*SIG8*D/D0),float(Dp/D),float(D/D0)
    return fs8,D0

def lcdm(rad):
    Or=OMR if rad else 0.0; Om=0.315; OL=0.685; ai=1e-7 if rad else 1e-4
    def E2f(x):
        a=math.exp(x); return Om*a**-3+Or*a**-4+OL
    def rhs(x,y):
        a=math.exp(x); E=math.sqrt(E2f(x)); R=3*OMB*a/(4*OMG)
        return [1/E,math.exp(-x)/E,math.exp(-x)/(E*math.sqrt(3*(1+R)))]
    s=solve_ivp(rhs,[math.log(ai),0.0],[0,0,0],method='LSODA',rtol=1e-10,atol=1e-13,dense_output=True)
    def at(x):
        tau,I,J=s.sol(x); a=math.exp(x); E2=E2f(x)
        return dict(tau=float(tau),I=float(I),J=float(J),a=a,Tphi=0.0,E=math.sqrt(E2),E2=E2,
                    dlnE=(-3*Om*a**-3-4*Or*a**-4)/(2*E2),Om=Om)
    return at

def lcdm_growth(at):
    xi=math.log(1e-3)
    def rhs(x,y):
        q=at(x); return [y[1],-(2+q['dlnE'])*y[1]+1.5*0.315*q['a']**-3/q['E2']*y[0]]
    s=solve_ivp(rhs,[xi,0.0],[1e-3,1e-3],method='LSODA',rtol=1e-9,atol=1e-12,dense_output=True)
    D0=float(s.sol(0.0)[0])
    return (lambda z: (float(s.sol(math.log(1/(1+z)))[1]/s.sol(math.log(1/(1+z)))[0]*SIG8*s.sol(math.log(1/(1+z)))[0]/D0),
                       float(s.sol(math.log(1/(1+z)))[1]/s.sol(math.log(1/(1+z)))[0]))),D0

def distances(at,rd):
    I0=at(0.0)['I']
    def DM(z): return DH*(I0-at(math.log(1/(1+z)))['I'])
    def Hz(z): return H0*at(math.log(1/(1+z)))['E']
    dv={str(z): float((C*z*DM(z)**2/Hz(z))**(1/3)) for z,_,_ in DV}
    return DM,Hz,dv

results=[]
for i,p in enumerate(surv):
    mu,phi_i,OL=p['mu'],p['phi_i'],p['OL']
    s1,_,_=background(mu,phi_i,OL,False); at1=quantities(s1,mu,OL,0.0)
    s2,Or,ai=background(mu,phi_i,OL,True); at2=quantities(s2,mu,OL,Or)
    q0=at1(0.0); age=q0['tau']*13.489
    fs8,D0=growth(at1,False); fs8u,_=growth(at1,True)
    rsd=[dict(z=z,model=fs8(z)[0],f=fs8(z)[1],Dnorm=fs8(z)[2],obs=o,err=e,pull=(fs8(z)[0]-o)/e) for z,o,e in RSD]
    rsdu=[dict(z=z,model=fs8u(z)[0],f=fs8u(z)[1]) for z,o,e in RSD]
    chi_g=sum(r['pull']**2 for r in rsd)
    tail=ai/(math.sqrt(OMR)*math.sqrt(3))
    rstar=DH*(at2(math.log(1/(1+ZSTAR)))['J']+tail)
    rd=DH*(at2(math.log(1/(1+ZD)))['J']+tail)
    DM2,Hz2,_=distances(at2,rd); DM1,Hz1,dv=distances(at1,rd)
    # BAO primary: T1 late distances, model r_d from T2 (stated in spec tracks)
    bao=[dict(z=z,DV=dv[str(z)],ratio=dv[str(z)]/rd,ratio_fixed147=dv[str(z)]/147.09,obs=o,err=e,pull=(dv[str(z)]/rd-o)/e) for z,o,e in DV]
    chi_b=sum(b['pull']**2 for b in bao)
    aniso=[dict(z=z,DM_rd=DM1(z)/rd,DM_obs=dm,DH_rd=(C/Hz1(z))/rd,DH_obs=dh) for z,dm,_,dh,_ in ANISO]
    dmstar=DM2(ZSTAR); theta=rstar/dmstar
    kJ0=(H0/C)*(6*q0['Tphi']*mu**2)**0.25
    qh=at1(math.log(2/3)); kJh=(2/3)*(H0/C)*(6*qh['Tphi']*mu**2)**0.25
    # roll epoch diagnostic: first grid x where E<=mu
    xs=np.linspace(math.log(1e-4),0,2001); roll=None
    for x in xs:
        if at1(float(x))['E']<=mu: roll=float(math.exp(-x)-1); break
    r=dict(**p,age_T1=age,age_diff=age-p['age_csv'],E1_T1=q0['E'],E1_T2=at2(0.0)['E'],
        Tphi0=q0['Tphi'],m_eV=mu*(H0*1000/3.0856775814913673e22)*6.582119569e-16,
        kJ0_Mpc=kJ0,k_over_kJ0=0.10/kJ0,kJ_z05=kJh,k_over_kJ_z05=0.10/kJh,roll_z_Eeqmu=roll,
        D0_from_1em3=D0,f0=fs8(0.0)[1],rsd=rsd,rsd_upper_clustering=rsdu,chi2_growth=chi_g,
        bao_DV=bao,chi2_bao=chi_b,aniso=aniso,r_star=rstar,r_d=rd,DM_star=dmstar,
        theta100=100*theta,l_A=math.pi/theta,theta_frac_err=(100*theta-THETA100)/THETA100,
        z_eq_baryon_rad=OMB/OMR-1,
        passes=dict(growth=bool(chi_g<=11.07),bao=bool(chi_b<=5.99),cmb=bool(abs((100*theta-THETA100)/THETA100)<=0.01)))
    r['survives']=all(r['passes'].values()); results.append(r)
    print(f"{i+1}/43 mu={mu:.3f} phi={phi_i:.4f} age={age:.3f} d={r['age_diff']:+.4f} E1={q0['E']:.6f} Tphi0={q0['Tphi']:.3f} "
          f"f0={r['f0']:.3f} chiG={chi_g:.1f} rd={rd:.1f} chiB={chi_b:.1f} 100th={100*theta:.4f} k/kJ={0.1/kJ0:.1f} surv={r['survives']}",flush=True)

# LCDM comparator
al1=lcdm(False); al2=lcdm(True); lfs8,lD0=lcdm_growth(al1)
tail=1e-7/(math.sqrt(OMR)*math.sqrt(3))
l_rstar=DH*(al2(math.log(1/(1+ZSTAR)))['J']+tail); l_rd=DH*(al2(math.log(1/(1+ZD)))['J']+tail)
lDM2,_,_=distances(al2,l_rd); lDM1,lHz1,ldv=distances(al1,l_rd); ltheta=l_rstar/lDM2(ZSTAR)
lcdm_out=dict(H0=H0,Om=0.315,age_T1=al1(0.0)['tau']*13.489,D0_from_1em3=lD0,
  rsd=[dict(z=z,model=lfs8(z)[0],f=lfs8(z)[1],obs=o,err=e,pull=(lfs8(z)[0]-o)/e) for z,o,e in RSD],
  r_star=l_rstar,r_d=l_rd,DM_star=lDM2(ZSTAR),theta100=100*ltheta,l_A=math.pi/ltheta,
  bao_DV=[dict(z=z,DV=ldv[str(z)],ratio=ldv[str(z)]/l_rd,ratio_fixed147=ldv[str(z)]/147.09,obs=o) for z,o,e in DV],
  aniso=[dict(z=z,DM_rd=lDM1(z)/l_rd,DM_obs=dm,DH_rd=(C/lHz1(z))/l_rd,DH_obs=dh) for z,dm,_,dh,_ in ANISO],
  z_eq=0.315/OMR-1)
lcdm_out['chi2_growth']=sum(r['pull']**2 for r in lcdm_out['rsd'])
print("LCDM",json.dumps(lcdm_out,indent=1))

order=sorted(range(len(results)),key=lambda i:(results[i]['mu'],results[i]['phi_i']))
reps=dict(min_chi2=int(np.argmin([r['chi2_csv'] for r in results])),
          max_mu=int(np.argmax([r['mu'] for r in results])),median_mu=int(order[len(order)//2]))
summary=dict(n=len(results),reps=reps,
  max_abs_age_diff=max(abs(r['age_diff']) for r in results),
  max_abs_E1_T1_minus1=max(abs(r['E1_T1']-1) for r in results),
  E1_T2_range=[min(r['E1_T2'] for r in results),max(r['E1_T2'] for r in results)],
  n_pass_growth=sum(r['passes']['growth'] for r in results),n_pass_bao=sum(r['passes']['bao'] for r in results),
  n_pass_cmb=sum(r['passes']['cmb'] for r in results),n_survive=sum(r['survives'] for r in results),
  chi2_growth_range=[min(r['chi2_growth'] for r in results),max(r['chi2_growth'] for r in results)],
  chi2_bao_range=[min(r['chi2_bao'] for r in results),max(r['chi2_bao'] for r in results)],
  theta100_range=[min(r['theta100'] for r in results),max(r['theta100'] for r in results)],
  r_d_range=[min(r['r_d'] for r in results),max(r['r_d'] for r in results)],
  f0_range=[min(r['f0'] for r in results),max(r['f0'] for r in results)],
  k_over_kJ0_range=[min(r['k_over_kJ0'] for r in results),max(r['k_over_kJ0'] for r in results)],
  D0_range=[min(r['D0_from_1em3'] for r in results),max(r['D0_from_1em3'] for r in results)])
print("SUMMARY",json.dumps(summary,indent=1))
json.dump(dict(summary=summary,lcdm=lcdm_out,results=results),open(f'{OUT}/results.json','w'),indent=1)

# Qudit classical register
chi=np.array([r['chi2_csv'] for r in results]); w=np.exp(-(chi-chi.min())/2); w=w/w.sum()
d=len(results); q=Qudit(d,np.sqrt(w).astype(complex)); u=Qudit(d,np.ones(d)/math.sqrt(d))
reg=dict(dimension=d,encoding='amplitudes sqrt(w), w propto exp(-(chi2_B3-min)/2); classical encoding only',
  survivors=[dict(mu=r['mu'],phi_i=r['phi_i'],OL=r['OL'],chi2_csv=r['chi2_csv'],weight=float(wi)) for r,wi in zip(results,w)],
  norm=float(np.linalg.norm(q.state)),prob_max_abs_err_vs_classical=float(np.max(np.abs(q.probabilities()-w))),
  entropy_nats=float(-np.sum(w*np.log(w))),effective_n=float(np.exp(-np.sum(w*np.log(w)))),
  uniform_baseline_entropy_nats=float(math.log(d)),uniform_norm=float(np.linalg.norm(u.state)),
  weyl_residual_d43=float(weyl_residual(d)),X_unitary=bool(is_unitary(shift_operator(d))),
  Z_unitary=bool(is_unitary(phase_operator(d))),claim='none: bookkeeping register, no quantum advantage, not used in verdict')
json.dump(reg,open(f'{OUT}/qudit_register.json','w'),indent=1)
print("QUDIT",{k:v for k,v in reg.items() if k!='survivors'})
