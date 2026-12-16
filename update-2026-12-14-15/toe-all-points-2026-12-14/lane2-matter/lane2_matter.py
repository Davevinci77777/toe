#!/usr/bin/env python3
"""Lane 2 matter: exact twisted indices, orbifold counts, anomalies, T2 overlaps.
Classical computation only. Conventions in SPEC.md."""
import json, importlib.util, itertools, os
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "qudit", os.path.expanduser("~/workspace/hdqa/athena_hdqa/core/qudit.py"))
qudit_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(qudit_mod)
R = {}

# 1. Magnetized T2: ind(D_L)=int ch(L)Ahat = M ; M>0: h0=M,h1=0 (RR, Todd=1)
R["T2_index"] = {str(M): M for M in range(-6, 7)}
R["T2_null_M0"] = 0

# 2. (T2)^3 triples, classical vs qudit-encoded register (d=13, 3 qudits)
vals = list(range(-6, 7))
classical = [t for t in itertools.product(vals, repeat=3)
             if all(t) and t[0]*t[1]*t[2] == 3]
d = 13
uniform = np.ones(d, dtype=complex)/np.sqrt(d)
regs = [qudit_mod.Qudit(d, uniform) for _ in range(3)]
state = np.kron(np.kron(regs[0].state, regs[1].state), regs[2].state)
assert abs(np.linalg.norm(state)-1) < 1e-12
marked = []
for idx, amp in enumerate(state):
    a, rem = divmod(idx, d*d); b, c = divmod(rem, d)
    t = (vals[a], vals[b], vals[c])
    if all(t) and t[0]*t[1]*t[2] == 3 and abs(amp) > 0:
        marked.append(t)
R["T6_triples_product3"] = [list(t) for t in classical]
R["T6_count_classical"] = len(classical)
R["T6_count_qudit"] = len(marked)
R["T6_qudit_equals_classical"] = sorted(marked) == sorted(classical)
R["T6_positive_triples"] = [list(t) for t in classical if all(v > 0 for v in t)]
qudit_reg = {"d": d, "count": 3, "seed": 0, "encoding": "flux -6..6 per T2 factor",
             "state_dim": int(state.size), "classical_baseline": len(classical),
             "qudit_result": len(marked), "equal": R["T6_qudit_equals_classical"],
             "note": "classical multi-state encoding (numpy state vector); no quantum hardware, no speedup claim",
             "weyl_residual_d13": float(qudit_mod.weyl_residual(d))}

# 3. CP2 canonical spin-c / Dolbeault O(k). c(T)=(1+H)^3=1+3H+3H^2
# Todd = 1 + c1/2 + (c1^2+c2)/12 = 1+3H/2+H^2 ; ch(O(k))=1+kH+k^2 H^2/2
# index = coeff of H^2. (Formula from knowledge, derived here in code.)
cp2 = {}
for k in range(-8, 9):
    todd = [F(1), F(3,2), F(1)]; ch = [F(1), F(k), F(k*k,2)]
    idx = sum(todd[i]*ch[2-i] for i in range(3))
    assert idx == F((k+1)*(k+2), 2), (k, idx)
    cp2[str(k)] = int(idx)
R["CP2_spinc_index_Ok"] = cp2
R["CP2_k_with_index3"] = [k for k in range(-8,9) if cp2[str(k)] == 3]

# 4. T2/Z2 even flux, reflection j->-j mod M, symmetric phases
orb = {}
for M in (2,4,6,8,10):
    P = np.zeros((M,M))
    for j in range(M): P[(-j) % M, j] = 1
    ev = int(round(np.trace((np.eye(M)+P)/2))); od = int(round(np.trace((np.eye(M)-P)/2)))
    assert ev+od == M and np.allclose(P@P, np.eye(M))
    orb[str(M)] = {"even": ev, "odd": od}
R["T2Z2_projection"] = orb

# 5. SM anomalies, 1 generation LH Weyl: (name, SU3 dim/sign, SU2 dim, Y)
# Q(3,2,1/6) uc(3bar,1,-2/3) dc(3bar,1,1/3) L(1,2,-1/2) ec(1,1,1)
def anomalies(yq=F(1,6)):
    f = [("Q",3,2,yq,+1),("uc",3,1,F(-2,3),-1),("dc",3,1,F(1,3),-1),
         ("L",1,2,F(-1,2),0),("ec",1,1,F(1),0)]
    return {
      "SU3_cubed": str(sum(s*n2 for _,n3,n2,y,s in f if n3==3)),
      "SU3sq_U1": str(sum(F(1,2)*n2*y for _,n3,n2,y,s in f if n3==3)),
      "SU2sq_U1": str(sum(F(1,2)*n3*y for _,n3,n2,y,s in f if n2==2)),
      "U1_cubed": str(sum(n3*n2*y**3 for _,n3,n2,y,s in f)),
      "grav_U1": str(sum(n3*n2*y for _,n3,n2,y,s in f)),
      "SU2_doublets": sum(n3 for _,n3,n2,y,s in f if n2==2)}
R["SM_anomalies_1gen"] = anomalies()
R["SM_anomaly_null_YQ_1over5"] = anomalies(F(1,5))

# 6. Magnetized T2 Landau zero modes, tau=i, area 1, zero Wilson lines
N = 256
x = np.arange(N)/N; y = np.arange(N)/N
def psi(M, j):
    out = np.zeros((N,N), dtype=complex)  # [y,x]
    for n in range(-3,4):
        m = j + M*n
        out += np.outer(np.exp(-np.pi*M*(y-m/M)**2), np.exp(2j*np.pi*m*x))
    return (2*M)**0.25 * out
def inner(a,b): return complex(np.mean(np.conj(a)*b))
modes = {M:[psi(M,j) for j in range(M)] for M in (3,6)}
err = 0.0
for M, ms in modes.items():
    G = np.array([[inner(a,b) for b in ms] for a in ms])
    err = max(err, float(np.max(np.abs(G-np.eye(M)))))
R["T2_orthonormality_max_err"] = err
assert err < 1e-6, err
yuk = {}
for k in range(6):
    Y = np.array([[complex(np.mean(modes[3][i]*modes[3][j]*np.conj(modes[6][k])))
                   for j in range(3)] for i in range(3)])
    sv = np.linalg.svd(Y, compute_uv=False)
    yuk[str(k)] = {"abs_matrix": np.round(np.abs(Y),6).tolist(),
                   "singular_values": [float(v) for v in sv],
                   "sv_ratios_to_max": [float(v/sv[0]) if sv[0] else 0 for v in sv]}
R["Yukawa_T2_3_3_6_per_Higgs_mode"] = yuk

print(json.dumps(R, indent=1))
json.dump(R, open(os.path.join(HERE,"results.json"),"w"), indent=1)
json.dump(qudit_reg, open(os.path.join(HERE,"qudit_register.json"),"w"), indent=1)
print("OK qudit_register:", qudit_reg)
