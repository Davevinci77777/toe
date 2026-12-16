#!/usr/bin/env python3
"""Lane 6 quantum: frozen SPEC.md predicates (a1)-(b5). Exact linear
algebra, classical simulation of qudit truncations only. Deterministic."""
import importlib.util, json, math, pathlib, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
QUDIT = pathlib.Path.home() / "workspace/hdqa/athena_hdqa/core/qudit.py"
spec = importlib.util.spec_from_file_location("hdqa_qudit", QUDIT)
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)

TOL_ID, TOL_EIG = 1e-10, 1e-8
fro = lambda A: float(np.linalg.norm(A))
comm = lambda A, B: A @ B - B @ A
t0 = time.time()
R = {"spec": "SPEC.md", "seed": None, "simulation": "classical only",
     "qudit_module": str(QUDIT), "a_oscillator": [], "b_su2": [], "b_u1": []}

# ---------- (a) one scalar/KK mode, d Fock levels, hbar=omega=1 ----------
for d in (2, 3, 4, 5, 8, 9, 10, 16, 32):
    a = np.zeros((d, d), complex)
    for n in range(1, d): a[n-1, n] = math.sqrt(n)
    ad = a.conj().T
    x = (a + ad) / math.sqrt(2); p = (a - ad) / (1j * math.sqrt(2))
    Ptop = np.zeros((d, d), complex); Ptop[-1, -1] = 1
    C = comm(a, ad)
    HN = ad @ a + 0.5 * np.eye(d)
    Hxp = (p @ p + x @ x) / 2
    eN = np.linalg.eigvalsh(HN); ex = np.linalg.eigvalsh(Hxp)
    pred_xp = np.sort([n + 0.5 for n in range(d-1)] + [(d-1)/2])
    c = np.array([1.0/math.sqrt(math.factorial(n)) for n in range(d)], complex)
    c /= np.linalg.norm(c)
    state = q.Qudit(d, c)                      # HDQA validation of the probe
    K = 5
    win = (float(np.max(np.abs(ex[:K] - (np.arange(K) + 0.5))))
           if d >= K else None)                # d<5: window cannot be formed
    R["a_oscillator"].append({
        "d": d, "qudits": 1,
        "a1_commutator_identity_residual": fro(C - (np.eye(d) - d*Ptop)),
        "a1_defect_operator_norm": float(np.linalg.norm(d*Ptop, 2)),
        "a1_trace_commutator_xp": [float(np.trace(comm(x, p)).real),
                                   float(np.trace(comm(x, p)).imag)],
        "a2_coherent_alpha1_defect_expectation": float(d*abs(state.state[-1])**2),
        "a3_min_eig_H_N": float(eN[0]), "a3_min_eig_H_xp": float(ex[0]),
        "a4_H_N_spectrum_max_err_vs_n_plus_half":
            float(np.max(np.abs(eN - (np.arange(d) + 0.5)))),
        "a4_H_xp_spectrum_max_err_vs_prediction":
            float(np.max(np.abs(ex - pred_xp))),
        "a4_H_xp_spurious_top_level": (d-1)/2,
        "a4_H_xp_sorted_first5_error": win,
        "a4_window_K5_pass": bool(win is not None and win < TOL_EIG),
        "a5_weyl_residual": float(q.weyl_residual(d)),
        "a5_X_unitary": bool(q.is_unitary(q.shift_operator(d))),
        "a5_Z_unitary": bool(q.is_unitary(q.phase_operator(d)))})

# ---------- (b) SU(2) trivalent vertex, electric truncation ----------
def spin(j):
    ms = [-j + i for i in range(int(2*j) + 1)]; n = len(ms)
    Jz = np.diag(ms).astype(complex); Jp = np.zeros((n, n), complex)
    for i, m in enumerate(ms[:-1]):
        Jp[i+1, i] = math.sqrt(j*(j+1) - m*(m+1))
    return (Jp + Jp.conj().T)/2, (Jp - Jp.conj().T)/(2j), Jz

def block_diag(blocks):
    n = sum(b.shape[0] for b in blocks); M = np.zeros((n, n), complex); o = 0
    for b in blocks:
        M[o:o+b.shape[0], o:o+b.shape[0]] = b; o += b.shape[0]
    return M

for jmax, js, pred_null in ((0.5, [0, 0.5], 4), (1.0, [0, 0.5, 1.0], 11)):
    gens = [spin(j) for j in js]
    J = [block_diag([g[k] for g in gens]) for k in range(3)]
    C2 = block_diag([j*(j+1)*np.eye(int(2*j)+1) for j in js]).astype(complex)
    d = J[0].shape[0]; I = np.eye(d)
    on = lambda M, i: np.kron(np.kron(M if i == 0 else I, M if i == 1 else I),
                              M if i == 2 else I)
    G = [sum(on(J[k], i) for i in range(3)) for k in range(3)]
    HE = 0.5 * sum(on(C2, i) for i in range(3))
    G2 = sum(g @ g for g in G)
    closure = [fro(comm(G[0], G[1]) - 1j*G[2]), fro(comm(G[1], G[2]) - 1j*G[0]),
               fro(comm(G[2], G[0]) - 1j*G[1])]
    w, V = np.linalg.eigh(G2)
    phys = V[:, np.abs(w) < 1e-8]
    entry = {
        "jmax": jmax, "link_d": d, "qudits": 3, "total_dim": d**3,
        "b1_closure_residuals": closure,
        "b2_G2_min_eig": float(w[0]), "b2_G2_max_eig": float(w[-1]),
        "b2_physical_dim": int(phys.shape[1]),
        "b2_predicted_physical_dim": pred_null,
        "b2_first_nonzero_G2_eig": float(w[phys.shape[1]]),
        "b3_HE_G_commutator_residuals": [fro(comm(HE, g)) for g in G],
        "b3_HE_min_eig": float(np.linalg.eigvalsh(HE)[0]),
        "b3_physical_HE_spectrum":
            [round(float(v), 10) for v in
             np.linalg.eigvalsh(phys.conj().T @ HE @ phys)],
        "b5_negative_control_Gz_x1p01_closure_residual":
            fro(comm(G[0], G[1]) - 1j*1.01*G[2])}
    if jmax == 1.0:
        pred = [0, .75, .75, .75, 1.75, 1.75, 1.75, 2, 2, 2, 3]
        entry["b3_predicted_physical_HE_spectrum"] = pred
        entry["b3_physical_spectrum_max_err"] = float(
            np.max(np.abs(np.array(entry["b3_physical_HE_spectrum"]) - pred)))
    R["b_su2"].append(entry)

# ---------- (b4) U(1) single link: unitarity vs algebra ----------
for L in (1, 2, 3, 5):
    d = 2*L + 1; E = np.diag(np.arange(-L, L+1)).astype(complex)
    U = np.zeros((d, d), complex)
    for i in range(d-1): U[i+1, i] = 1
    Ptop = np.zeros((d, d), complex); Ptop[-1, -1] = 1
    X = q.shift_operator(d)
    R["b_u1"].append({
        "L": L, "d": d, "qudits": 1,
        "truncated_U_commutator_residual_EU_minus_U": fro(comm(E, U) - U),
        "truncated_U_unitarity_identity_residual":
            fro(U.conj().T @ U - (np.eye(d) - Ptop)),
        "truncated_U_unitarity_defect_norm":
            float(np.linalg.norm(np.eye(d) - U.conj().T @ U, 2)),
        "cyclic_X_unitary": bool(q.is_unitary(X)),
        "cyclic_X_wrap_defect_frobenius": fro(comm(E, X) - X),
        "cyclic_X_wrap_defect_predicted": 2*L + 1})

A, B, U1 = R["a_oscillator"], R["b_su2"], R["b_u1"]
R["predicates"] = {
 "a1": all(r["a1_commutator_identity_residual"] < TOL_ID
           and abs(r["a1_defect_operator_norm"] - r["d"]) < TOL_EIG for r in A),
 "a2": A[-1]["a2_coherent_alpha1_defect_expectation"] < 1e-30,
 "a3": all(r["a3_min_eig_H_N"] > 0 and r["a3_min_eig_H_xp"] > 0 for r in A),
 "a4_spectra_as_predicted": all(
     r["a4_H_N_spectrum_max_err_vs_n_plus_half"] < TOL_EIG
     and r["a4_H_xp_spectrum_max_err_vs_prediction"] < TOL_EIG for r in A),
 "a4_window_K5_pass_iff_d_ge_10": all(
     r["a4_window_K5_pass"] == (r["d"] >= 10) for r in A),
 "a5": all(r["a5_weyl_residual"] < TOL_ID and r["a5_X_unitary"]
           and r["a5_Z_unitary"] for r in A),
 "b1": all(max(r["b1_closure_residuals"]) < TOL_ID for r in B),
 "b2": all(r["b2_G2_min_eig"] >= -TOL_EIG
           and r["b2_physical_dim"] == r["b2_predicted_physical_dim"] for r in B),
 "b3": all(max(r["b3_HE_G_commutator_residuals"]) < TOL_ID
           and r["b3_HE_min_eig"] >= -TOL_EIG for r in B)
       and B[-1]["b3_physical_spectrum_max_err"] < TOL_EIG,
 "b4": all(r["truncated_U_commutator_residual_EU_minus_U"] < TOL_ID
           and r["truncated_U_unitarity_identity_residual"] < TOL_ID
           and abs(r["truncated_U_unitarity_defect_norm"] - 1) < TOL_EIG
           and r["cyclic_X_unitary"]
           and abs(r["cyclic_X_wrap_defect_frobenius"]
                   - r["cyclic_X_wrap_defect_predicted"]) < TOL_EIG for r in U1),
 "b5_negative_control_detected": all(
     r["b5_negative_control_Gz_x1p01_closure_residual"] > 1e-3 for r in B)}
R["runtime_s"] = round(time.time() - t0, 3)
(HERE / "results.json").write_text(json.dumps(R, indent=2) + "\n")
print(json.dumps({"predicates": R["predicates"], "runtime_s": R["runtime_s"]},
                 indent=2))
print("d  defect_norm  coherent_defect  Hxp_first5_err  spurious")
for r in A:
    print(r["d"], r["a1_defect_operator_norm"],
          f'{r["a2_coherent_alpha1_defect_expectation"]:.3e}',
          r["a4_H_xp_sorted_first5_error"], r["a4_H_xp_spurious_top_level"])
for r in B:
    print("SU2 jmax", r["jmax"], "dim", r["total_dim"], "phys",
          r["b2_physical_dim"], "closure", max(r["b1_closure_residuals"]),
          "HE_phys", r["b3_physical_HE_spectrum"],
          "negctl", r["b5_negative_control_Gz_x1p01_closure_residual"])
for r in U1:
    print("U1 L", r["L"], "U_defect", r["truncated_U_unitarity_defect_norm"],
          "X_wrap", r["cyclic_X_wrap_defect_frobenius"])
sys.exit(0 if all(R["predicates"].values()) else 1)
