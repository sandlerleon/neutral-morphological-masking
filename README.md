# Neutral Morphological Masking

Leon Sandler, Independent Researcher — sandler.leon@gmail.com

Constructive Neutral Evolution of Chiral Scaffolds for Information-Maintaining
Artificial Cells. Revised manuscript prepared for resubmission to *Artificial
Life* (Manuscript ARTL-2026-0197).

## Summary

An artificial-life framework in which glycation robustness emerges as an
unselected byproduct of neutrally evolving interlocking structure. The
original proposal (Sandler, 2026b, ARTL-2026-0197) specified a
stress–state–repair module for a synthetic cell — chiral order U&chi; as a
programmable memory, D-glucose glycation as a stress channel, circular
dichroism as a sensor — but treated the robustness that protects U&chi; as a
static, hand-designed surface property, u_s. This revision fuses that module
with Constructive Neutral Evolution (CNE), the framework in which biological
complexity accumulates through selectively neutral steps rather than adaptive
design (Stoltzfus, 1999), and specifically with the interlocking-masking
mechanism formalized for multi-subunit complexes in the Quandary Den
artificial-life model (Walsh, 2026). Geometric surface uniformity, u_s, is
reframed as an emergent, unselected byproduct of a masking ratchet rather
than a design input.

## Contents

- `manuscript/` — full revised manuscript (Word) and resubmission cover
  letter, CC BY 4.0.
- `code/` — Python/NumPy/SciPy simulation code, MIT license:
  - `stress_repair_lattice.py` — lattice kinetic Monte Carlo + site-diluted
    XY-model validation of the retained stress–state–repair physics (Section
    5–6.1): a fivefold stress-magnitude sweep fit to the closed-form governing
    ODE, a surface-uniformity fold-change sweep (u_s: 0→1), and a
    stereochemical D/L/racemic handedness-split check. Produces `FigA`,
    `FigB`, `FigC` in `figures/` and `stress_repair_results.json`.
  - `masking_ratchet_toy_model.py` — the new toy simulation of the CNE
    masking ratchet (Section 6.2, Figure 2): 300 lineages over 400
    generations with no direct selection for glycation resistance,
    demonstrating ratchet accumulation of interlocking complexity C(t), the
    resulting incidental decline in the emergent glycation-rate constant, and
    accidental cross-protection against a novel glucose shock in
    high-complexity lineages. Produces `Fig2AB`, `Fig2C` in `figures/` and
    `masking_ratchet_results.json`.
- `figures/` — regenerated figures from the above scripts.
- `stress_repair_results.json`, `masking_ratchet_results.json` —
  machine-readable output of each run (all numeric results quoted in the
  manuscript).

Run with `python code/stress_repair_lattice.py` and
`python code/masking_ratchet_toy_model.py` (requires `numpy`, `scipy`,
`matplotlib`; see `requirements.txt`) from inside the `code/` directory —
reproduces every quantitative result and figure in the manuscript to within
the stated Monte Carlo / random-seed noise. All kinetic constants are
illustrative and order-of-magnitude only, not fitted to any measured
chemistry, exactly as stated throughout the manuscript.

## License

Code: MIT (see `LICENSE` at repo root — the top-level `LICENSE` file applies
to `code/`). Manuscript: CC BY 4.0 (see `manuscript/LICENSE`).
