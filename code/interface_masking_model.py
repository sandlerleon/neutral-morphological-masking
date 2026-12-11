#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minimal model of neutral interface masking and incidental lysine burial (Box 1, Figure 2).

Each lineage carries a protein assembly with N_LYS surface lysines, all solvent exposed at
generation 0, and a count C of masked interface contacts.  Per generation:
  * a neutral protrusion arises with probability P_MUT; it is masked by a complementary
    recess in a partner subunit with probability P_MASK (C += 1) or purged as structurally
    disruptive (no change).  Nothing in this step depends on glycation.
  * each new masked contact covers one still-exposed lysine with probability Q (the single
    structural unknown of the hypothesis).
  * an existing masked contact is lost only if protrusion and recess both revert, which we
    take to happen with the small probability P_LOSS per contact per generation; a lost
    contact re-exposes the lysine it covered, if any.
The glycation rate constant is proportional to the number of exposed lysines,
    k_glyc = K0 * exposed / N_LYS,
so it is a readout, never a target, of the lineage dynamics.  Under a glucose shock G the
fraction of damaged (order-lost) units follows dI/dt = k_glyc*G*(1 - I) - R*I, I(0) = 0.
All parameters are illustrative.  Run: python interface_masking_model.py
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 20261211
N_LINEAGES, N_GEN = 300, 1000
P_MUT, P_MASK, P_LOSS = 0.06, 0.55, 0.002
N_LYS, K0 = 12, 0.28
Q_VALUES = (0.0, 0.1, 0.3, 0.6)
Q_MAIN = 0.3
G_SHOCK, R_REPAIR, T_SHOCK = 2.5, 0.35, 8.0
HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)


def run(q, rng):
    C = np.zeros((N_GEN + 1, N_LINEAGES), int)
    exposed = np.zeros((N_GEN + 1, N_LINEAGES), int)
    contacts = [[] for _ in range(N_LINEAGES)]      # per contact: True if it covers a lysine
    exp_now = np.full(N_LINEAGES, N_LYS)
    exposed[0] = exp_now
    for g in range(1, N_GEN + 1):
        for i in range(N_LINEAGES):
            cs = contacts[i]
            if cs:                                    # rare double reversion
                lost = rng.random(len(cs)) < P_LOSS
                if lost.any():
                    exp_now[i] += sum(c for c, l in zip(cs, lost) if l)
                    contacts[i] = cs = [c for c, l in zip(cs, lost) if not l]
            if rng.random() < P_MUT and rng.random() < P_MASK:
                covers = exp_now[i] > 0 and rng.random() < q
                cs.append(bool(covers))
                exp_now[i] -= int(covers)
            C[g, i] = len(cs)
        exposed[g] = exp_now
    return C, K0 * exposed / N_LYS


def damage(k, t):
    a = k * G_SHOCK + R_REPAIR
    return k * G_SHOCK / a * (1 - np.exp(-a * t))


def main():
    rng = np.random.default_rng(SEED)
    res = {q: run(q, rng) for q in Q_VALUES}
    C, k = res[Q_MAIN]
    gens = np.arange(N_GEN + 1)
    t = np.linspace(0, T_SHOCK, 400)

    plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(1, 3, figsize=(6.7, 2.3), dpi=300)
    for j in range(8):
        ax[0].plot(gens, C[:, j], lw=0.6, color="0.65")
    ax[0].plot(gens, C.mean(1), color="#1f4e9a", lw=1.6, label="mean of 300 lineages")
    ax[0].set(xlabel="Generation", ylabel="Masked contacts, C")
    ax[0].legend(frameon=False, fontsize=6.5, loc="upper left")
    cols = {0.0: "0.4", 0.1: "#8fb3e0", 0.3: "#1f4e9a", 0.6: "#0b2350"}
    for q in Q_VALUES:
        ax[1].plot(gens, res[q][1].mean(1) / K0, color=cols[q], lw=1.3, label=f"q = {q}")
    ax[1].set(xlabel="Generation", ylabel=r"$k_{glyc}/k_0$ (mean)", ylim=(0, 1.05))
    ax[1].legend(frameon=False, fontsize=6.5, loc="lower left")
    out = {}
    for gen, c, lab in ((0, "0.4", "ancestor (gen 0)"), (200, "#8fb3e0", "gen 200"), (1000, "#1f4e9a", "gen 1000")):
        I = np.array([damage(kk, t) for kk in k[gen]])
        ax[2].plot(t, I.mean(0), color=c, lw=1.3, label=lab)
        out[gen] = {"mean_k_over_k0": float(k[gen].mean() / K0), "I_end_mean": float(I[:, -1].mean())}
    ax[2].set(xlabel="Time after glucose shock (a.u.)", ylabel="Damaged fraction, I")
    ax[2].legend(frameon=False, fontsize=6.5, loc="lower right")
    for a, l in zip(ax, "abc"):
        a.text(-0.3, 1.04, l, transform=a.transAxes, fontweight="bold", fontsize=10)
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    for ext in ("png", "tif"):
        fig.savefig(os.path.join(FIG, f"Figure2_masking_model.{ext}"), dpi=800 if ext == "tif" else 300,
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)

    dC = np.diff(C, axis=0)
    summary = {
        "parameters": dict(SEED=SEED, N_LINEAGES=N_LINEAGES, N_GEN=N_GEN, P_MUT=P_MUT, P_MASK=P_MASK, P_LOSS=P_LOSS,
                           N_LYS=N_LYS, K0=K0, Q_MAIN=Q_MAIN, G_SHOCK=G_SHOCK, R_REPAIR=R_REPAIR, T_SHOCK=T_SHOCK,
                           note="illustrative values, not fitted to any measurement"),
        "C_final_mean": float(C[-1].mean()), "C_final_sd": float(C[-1].std()),
        "gain_events": int((dC > 0).sum()), "loss_events": int((dC < 0).sum()),
        "k_over_k0_final_by_q": {str(q): float(res[q][1][-1].mean() / K0) for q in Q_VALUES},
        "shock_q_main": out,
    }
    with open(os.path.join(HERE, "..", "interface_masking_results.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
