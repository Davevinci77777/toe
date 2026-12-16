"""Lane 4 Part A symbolic checks. Spec: SPEC.md (frozen before runs)."""
import json, sympy as sp

r, rs, G, M, alpha, Vinf, a0, lam, Mpl, beta, V0, Q, m, c = sp.symbols(
    'r r_s G M alpha V_inf a0 lambda M_Pl beta V0 Q m c', positive=True)
out = {}

# A1/A2 point-source forms (distributed-source bounds are proved in REPORT.md)
U_yuk = -G*M/r - alpha*G*M*sp.exp(-r/rs)/r
v2_yuk = sp.simplify(r*sp.diff(U_yuk, r))
out['yukawa_v2'] = str(v2_yuk)
out['yukawa_correction'] = str(sp.simplify(v2_yuk - G*M/r))
out['yukawa_correction_limit_r_inf'] = str(sp.limit(v2_yuk - G*M/r, r, sp.oo))
U_massless = -(1+alpha)*G*M/r
out['massless_v2'] = str(sp.simplify(r*sp.diff(U_massless, r)))
out['massless_v2_limit'] = str(sp.limit(r*sp.diff(U_massless, r), r, sp.oo))
# spectral kernel bound ingredient: (1+x)e^-x <= 1 for x>=0, max at 0
x = sp.symbols('x', nonnegative=True)
out['kernel_(1+x)exp(-x)_deriv'] = str(sp.simplify(sp.diff((1+x)*sp.exp(-x), x)))
out['kernel_at_0'] = str(((1+x)*sp.exp(-x)).subs(x, 0))
# linear scalar own energy density, massless exterior phi=Q/r
phi_lin = Q/r
out['linear_massless_rho_phi'] = str(sp.simplify(sp.diff(phi_lin, r)**2/2))

# A3 what saturation requires
for name, v2 in [('orig', Vinf**2*(1-sp.exp(-r/rs))),
                 ('sq',   Vinf**2*(1-sp.exp(-(r/rs)**2)))]:
    Menc = r*v2/G
    rho = sp.simplify(sp.diff(Menc, r)/(4*sp.pi*r**2))
    out[f'{name}_Menc'] = str(sp.simplify(Menc))
    out[f'{name}_rho_eff'] = str(rho)
    out[f'{name}_r2_rho_limit_inf'] = str(sp.limit(r**2*rho, r, sp.oo))
    out[f'{name}_rho_series_r0'] = str(sp.series(rho, r, 0, 2))
    out[f'{name}_Menc_limit_inf'] = str(sp.limit(Menc, r, sp.oo))

# A4 static canonical scalar halo identity.
# phi(r), V(r) arbitrary; scalar eq (flat space): V'(r) = phi'*(phi''+2 phi'/r)
# rho = phi'^2/2 + V.  Claim: d/dr [r^2 (V - phi'^2/2)] = 2 r rho.
phi = sp.Function('phi')(r); V = sp.Function('V')(r)
ph1, ph2 = sp.diff(phi, r), sp.diff(phi, r, 2)
lhs = sp.diff(r**2*(V - ph1**2/2), r)
lhs = lhs.subs(sp.diff(V, r), ph1*(ph2 + 2*ph1/r))
rho_g = ph1**2/2 + V
out['halo_identity_residual'] = str(sp.simplify(lhs - 2*r*rho_g))
# power-law illustration phi' = a r^-q  ->  rho = a^2 (q-1)/q r^(-2q) (+const)
a, q = sp.symbols('a q', positive=True)
u = a*r**(-q)
Vp_r = u*(sp.diff(u, r) + 2*u/r)          # dV/dr
V_pow = sp.integrate(Vp_r, r)
out['powerlaw_V'] = str(sp.simplify(V_pow))
out['powerlaw_rho'] = str(sp.simplify(u**2/2 + V_pow))

# A5(i) AQUAL simple IF: mu(g/a0) g = gN, mu(x)=x/(1+x)
g, gN = sp.symbols('g g_N', positive=True)
sol = sp.solve(sp.Eq(g**2/(g+a0), gN), g)
out['mond_g_solutions'] = [str(sp.simplify(s)) for s in sol]
g_sol = (gN + sp.sqrt(gN**2 + 4*gN*a0))/2
out['mond_g_check_residual'] = str(sp.simplify(g_sol**2/(g_sol+a0) - gN))
# deep limit, point mass gN=GM/r^2: v^2 = r g -> sqrt(G M a0)
v2_mond = r*(G*M/r**2 + sp.sqrt((G*M/r**2)**2 + 4*(G*M/r**2)*a0))/2
out['mond_v2_limit_inf'] = str(sp.simplify(sp.limit(v2_mond, r, sp.oo)))
out['mond_Vinf4'] = str(sp.simplify(sp.limit(v2_mond, r, sp.oo)**2))

# A5(ii) exponential potential exact log solution (c=1)
# V(phi) = -V0 exp(-lam phi/Mpl); static eq laplacian phi = V'(phi)
# phi = (2 Mpl/lam) ln(r/r0), r0^2 = 2 Mpl^2/(lam^2 V0)
r0 = sp.sqrt(2)*Mpl/(lam*sp.sqrt(V0))
phi_e = (2*Mpl/lam)*sp.log(r/r0)
lap = sp.simplify(sp.diff(phi_e, r, 2) + 2*sp.diff(phi_e, r)/r)
Vp = sp.simplify(V0*(lam/Mpl)*sp.exp(-lam*phi_e/Mpl))
out['exp_laplacian'] = str(lap); out['exp_Vprime'] = str(sp.simplify(Vp.rewrite(sp.Pow)))
out['exp_ode_residual'] = str(sp.simplify(lap - Vp))
V_e = sp.simplify(-V0*sp.exp(-lam*phi_e/Mpl))
out['exp_phi_prime'] = str(sp.diff(phi_e, r))
out['exp_rho_phi'] = str(sp.simplify(sp.diff(phi_e, r)**2/2 + V_e))
out['exp_p_r'] = str(sp.simplify(sp.diff(phi_e, r)**2/2 - V_e))
out['exp_v2_correction_beta_over_Mpl_times_r_phiprime'] = str(
    sp.simplify((beta/Mpl)*r*sp.diff(phi_e, r)))

# A6 explicit-metric branch only: GR + singular isothermal halo, v_c const
# alpha = 2 pi v_c^2 / c^2 ; numeric for 200 km/s
import math
vc = 200.0; cc = 299792.458
out['SIS_deflection_rad_v200'] = 2*math.pi*vc**2/cc**2
out['SIS_deflection_arcsec_v200'] = 2*math.pi*vc**2/cc**2*206265.0
out['a0_1.2e-10_m_s2_in_(km/s)^2/kpc'] = 1.2e-10 / (1e6/3.0856775814913673e19)

print(json.dumps(out, indent=2))
with open('math_results.json', 'w') as f:
    json.dump(out, f, indent=2)
print('MATH CHECKS DONE')
