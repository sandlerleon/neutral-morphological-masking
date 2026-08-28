#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""New toy simulation of the Constructive-Neutral-Evolution masking ratchet (Sandler,
"Neutral Morphological Masking", Section 6.2, Figure 2).

A population of `n_lineages` independent lineages, each carrying a scalar
masked-interlocking-complexity count C(t), starting at C(0) = 0. Per generation, each
lineage independently:
  1. With probability p_mut, a neutral protrusion mutation arises.
  2. If it arises, it is tested for masking: with probability p_mask it is successfully
     masked by a complementary, neutrally co-occurring recess in a partner subunit, and is
     retained irreversibly (C += 1). With probability (1 - p_mask) it is NOT masked; an
     unmasked protrusion is structurally disruptive and is purged (C unchanged). This is a
     real filtering step acting on structural viability -- it is not a filter on glycation
     resistance, and no term anywhere in this update rule depends on k_glyc.

The emergent glycation-rate constant is a pure readout of accumulated complexity,
    k_glyc(t) = k0 * exp(-alpha * C(t)),
consistent with the steric-occlusion picture of Section 5 (masking events physically bury
glycation-vulnerable amine sites), but nothing in the lineage-update rule above rewards or
selects for a low value of k_glyc -- any decline is a side effect of structural filtering.

Three panels reproduced here, matching the manuscript (Figure 2):
  A. C(t) accumulates monotonically across lineages -- a ratchet, not a random walk, because
     masking events are retained rather than reversed.
  B. The emergent k_glyc(t) falls as an incidental byproduct.
  C. Lineages frozen at generation 50 (low C) and generation 400 (high C) are both exposed to
     an identical, novel glucose shock at t=0 using their own frozen k_glyc; the high-C group
     shows markedly slower information loss (accidental cross-protection against a stressor
     that played no role in accumulating C in the first place).

All parameters illustrative, order-of-magnitude only -- exactly as in stress_repair_lattice.py
and the earlier ferroelectric-switching-kinetics precedent. Fully reproducible:
python masking_ratchet_toy_model.py (writes figures/ and prints a results summary).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RNG = np.random.default_rng(20260828)

N_LINEAGES = 300
N_GENERATIONS = 400
P_MUT = 0.06          # per-generation probability a neutral protrusion mutation arises
P_MASK = 0.55         # probability an arising protrusion is successfully masked (else purged)
K0_GLYC = 0.28         # baseline glycation rate constant, matches stress_repair_lattice.py
ALPHA = 0.09           # k_glyc(t) = k0 * exp(-alpha * C(t))
FIG_DIR = "../figures"
os.makedirs(FIG_DIR, exist_ok=True)

# Shock-exposure parameters (Panel C), matching the two-state relaxation model of
# stress_repair_lattice.py so the "novel glucose shock" is the same physical process.
G_SHOCK = 2.5          # a genuinely "novel" (larger) stress magnitude than baseline
R_REPAIR = 0.35
DT = 0.01
T_SHOCK = 8.0
FREEZE_GENS = (50, 400)


def run_masking_ratchet():
    C = np.zeros((N_GENERATIONS + 1, N_LINEAGES))
    for g in range(1, N_GENERATIONS + 1):
        mutated = RNG.random(N_LINEAGES) < P_MUT
        masked = mutated & (RNG.random(N_LINEAGES) < P_MASK)
        C[g] = C[g - 1] + masked.astype(float)   # irreversible: only ever increases
    k_glyc = K0_GLYC * np.exp(-ALPHA * C)
    return C, k_glyc


def check_monotonic_ratchet(C):
    diffs = np.diff(C, axis=0)
    non_decreasing = np.all(diffs >= 0)
    return non_decreasing


def panel_A_B(C, k_glyc):
    gens = np.arange(N_GENERATIONS + 1)
    C_mean, C_std = C.mean(axis=1), C.std(axis=1)
    k_mean, k_std = k_glyc.mean(axis=1), k_glyc.std(axis=1)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    axes[0].plot(gens, C_mean, color="darkorange")
    axes[0].fill_between(gens, C_mean - C_std, C_mean + C_std, color="darkorange", alpha=0.2)
    axes[0].set_xlabel("generation")
    axes[0].set_ylabel(r"interlocking complexity $C(t)$")
    axes[0].set_title("A. Ratchet accumulation (mean ± s.d., N=300 lineages)")

    axes[1].plot(gens, k_mean, color="teal")
    axes[1].fill_between(gens, k_mean - k_std, k_mean + k_std, color="teal", alpha=0.2)
    axes[1].set_xlabel("generation")
    axes[1].set_ylabel(r"emergent $k_{glyc}(t)$")
    axes[1].set_title("B. Glycation-rate decline (incidental byproduct)")
    fig.tight_layout()
    fig.savefig(f"{FIG_DIR}/Fig2AB_masking_ratchet.png", dpi=160)
    plt.close(fig)
    return C_mean, k_mean


def sample_theta(state_ordered, n, kappa=40.0):
    from scipy.stats import vonmises
    theta = np.empty(n)
    n_ord = state_ordered.sum()
    n_dis = n - n_ord
    if n_ord:
        theta[state_ordered] = vonmises.rvs(kappa, loc=0.0, size=n_ord, random_state=RNG)
    if n_dis:
        theta[~state_ordered] = RNG.uniform(-np.pi, np.pi, size=n_dis)
    return theta


def run_shock_response(k_glyc_frozen, n=2000):
    """Given a population of lineages each with its own frozen k_glyc, expose ALL of them to
    an identical novel glucose shock (G_SHOCK) starting from a fully ordered state, and return
    the population-averaged I(t) trajectory (mean information loss across lineages)."""
    n_steps = int(T_SHOCK / DT)
    t = np.arange(n_steps + 1) * DT
    I_traj = np.zeros((n_steps + 1, len(k_glyc_frozen)))
    for li, k in enumerate(k_glyc_frozen):
        p_glyc = 1.0 - np.exp(-k * G_SHOCK * DT)
        p_repair = 1.0 - np.exp(-R_REPAIR * DT)
        ordered = np.ones(n, dtype=bool)
        theta = sample_theta(ordered, n)
        I_traj[0, li] = 1.0 - np.abs(np.mean(np.exp(1j * theta)))
        for step in range(1, n_steps + 1):
            hits = ordered & (RNG.random(n) < p_glyc)
            fixes = (~ordered) & (RNG.random(n) < p_repair)
            ordered[hits] = False
            ordered[fixes] = True
            theta = sample_theta(ordered, n)
            I_traj[step, li] = 1.0 - np.abs(np.mean(np.exp(1j * theta)))
    return t, I_traj.mean(axis=1), I_traj.std(axis=1)


def panel_C(C, k_glyc):
    gen_lo, gen_hi = FREEZE_GENS
    # Subsample lineages at each freeze generation to keep the shock-response MC affordable
    # while still averaging over meaningful population spread in frozen k_glyc.
    n_sample = 40
    idx = RNG.choice(N_LINEAGES, size=n_sample, replace=False)
    k_lo = k_glyc[gen_lo, idx]
    k_hi = k_glyc[gen_hi, idx]

    t_lo, I_lo_mean, I_lo_std = run_shock_response(k_lo)
    t_hi, I_hi_mean, I_hi_std = run_shock_response(k_hi)

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    ax.plot(t_lo, I_lo_mean, color="firebrick",
            label=f"frozen @ gen {gen_lo} (low C, mean k_glyc={k_lo.mean():.4f})")
    ax.fill_between(t_lo, I_lo_mean - I_lo_std, I_lo_mean + I_lo_std, color="firebrick", alpha=0.15)
    ax.plot(t_hi, I_hi_mean, color="forestgreen",
            label=f"frozen @ gen {gen_hi} (high C, mean k_glyc={k_hi.mean():.4f})")
    ax.fill_between(t_hi, I_hi_mean - I_hi_std, I_hi_mean + I_hi_std, color="forestgreen", alpha=0.15)
    ax.set_xlabel("time since novel glucose shock (arb. units)")
    ax.set_ylabel(r"$I(t) = 1 - U_\chi(t)$")
    ax.set_title("C. Accidental cross-protection against a novel stressor\n"
                 "(no term in the lineage model ever selected for glycation resistance)",
                 fontsize=10.5)
    ax.legend(fontsize=7, loc="lower right")
    fig.tight_layout()
    fig.savefig(f"{FIG_DIR}/Fig2C_cross_protection.png", dpi=160)
    plt.close(fig)

    final_I_lo = I_lo_mean[-1]
    final_I_hi = I_hi_mean[-1]
    protection_ratio = final_I_lo / final_I_hi if final_I_hi > 0 else float("inf")
    return k_lo.mean(), k_hi.mean(), final_I_lo, final_I_hi, protection_ratio


if __name__ == "__main__":
    C, k_glyc = run_masking_ratchet()

    print("=== Panel A: ratchet accumulation ===")
    is_ratchet = check_monotonic_ratchet(C)
    print(f"C(t) non-decreasing across ALL 300 lineages, ALL 400 generations: {is_ratchet}")
    print(f"final generation C: mean={C[-1].mean():.2f}  std={C[-1].std():.2f}  "
          f"min={C[-1].min():.0f}  max={C[-1].max():.0f}")

    print("\n=== Panel B: incidental glycation-rate decline ===")
    C_mean, k_mean = panel_A_B(C, k_glyc)
    print(f"k_glyc(t=0) = {k_mean[0]:.4f}   k_glyc(t=400) = {k_mean[-1]:.4f}   "
          f"decline = {(1 - k_mean[-1]/k_mean[0])*100:.1f}%")

    print("\n=== Panel C: accidental cross-protection vs. novel shock ===")
    k_lo, k_hi, I_lo, I_hi, ratio = panel_C(C, k_glyc)
    print(f"mean k_glyc frozen @ gen {FREEZE_GENS[0]}: {k_lo:.4f}  -> final I = {I_lo:.4f}")
    print(f"mean k_glyc frozen @ gen {FREEZE_GENS[1]}: {k_hi:.4f}  -> final I = {I_hi:.4f}")
    print(f"cross-protection ratio (I_lo/I_hi): {ratio:.2f}x slower information loss, high-C group")

    print("\n=== SUMMARY ===")
    print(f"Ratchet (monotonic C, all lineages): {is_ratchet}")
    print(f"Glycation-rate decline over 400 generations: {(1 - k_mean[-1]/k_mean[0])*100:.1f}%")
    print(f"Cross-protection ratio, high-C vs low-C under identical novel shock: {ratio:.2f}x")

    import json
    results = {
        "panel_A_ratchet": {"monotonic_all_lineages": bool(is_ratchet),
                             "final_C_mean": float(C[-1].mean()),
                             "final_C_std": float(C[-1].std())},
        "panel_B_glycation_decline": {"k_glyc_t0": float(k_mean[0]),
                                       "k_glyc_t400": float(k_mean[-1]),
                                       "percent_decline": float((1 - k_mean[-1]/k_mean[0]) * 100)},
        "panel_C_cross_protection": {"freeze_generations": list(FREEZE_GENS),
                                      "mean_k_glyc_low_C": float(k_lo),
                                      "mean_k_glyc_high_C": float(k_hi),
                                      "final_I_low_C": float(I_lo),
                                      "final_I_high_C": float(I_hi),
                                      "cross_protection_ratio": float(ratio)},
        "parameters": {"N_LINEAGES": N_LINEAGES, "N_GENERATIONS": N_GENERATIONS,
                       "P_MUT": P_MUT, "P_MASK": P_MASK, "K0_GLYC": K0_GLYC, "ALPHA": ALPHA,
                       "G_SHOCK": G_SHOCK,
                       "note": "All parameters illustrative, order-of-magnitude only."},
    }
    with open("../masking_ratchet_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nWrote ../masking_ratchet_results.json")
