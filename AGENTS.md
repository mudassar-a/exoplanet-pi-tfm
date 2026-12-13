# Project Instructions: Exoplanet Physics-Informed TFMs (Concept 1)

## Locked-In Paper Scope & Target
- **Working Title**: *Physics-Informed Tabular Foundation Models for Exoplanet Mass–Radius Inference and JWST/Ariel Target Prioritization*
- **Target Format**: Self-contained **12–14 page** Q1 manuscript (*MNRAS*, *AJ*, or *MLST*) with **minimal to no supplementary material**.
- **Reference Docs**:
  - Literature Matrix & Gaps: `LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md`
  - Licensed Toolstack & Boilerplates: `TOOLSTACK_AND_BOILERPLATES.md`

## Core Research Questions (RQ1–RQ3)
- **RQ1 (Representation & Regime Accuracy)**: Under strict host-star-grouped cross-validation and a prospective discovery-year holdout (pre-2022 -> 2022–2026), do pretrained TFMs (`TabPFN-2.5`, `TabICL`, `TabDPT`)—augmented with Buckingham-Pi dimensionless invariants ($R_p/R_*$, $a/R_*$, scaled insolation), power-law residual wrapping ($\Delta\log_{10} M_p$), and multi-fidelity Zeng et al. (2019) EOS curves (`source=0`)—outperform empirical power laws, *ApJ* `Forecaster`, *MNRAS* `SPRIGHT`, and Optuna-tuned classical/neural baselines (`LightGBM`, `CatBoost`, `RealMLP`) in full-sample accuracy and across $<1.6$, $1.6\text{–}4$, and $>4\,R_\oplus$, or does $1.6\text{–}4\,R_\oplus$ represent an irreducible observational floor?
- **RQ2 (Class-Conditional Calibration & Missingness)**: Do native heteroscedastic TFM predictive distributions (alone and paired with radius-stratified Mondrian recalibration via `crepes`) eliminate the class-conditional coverage failure of split conformal ML ($78\%\text{–}94\%$ low-mass vs. $55\%\text{–}66\%$ giants at nominal $68\%$) and the small-planet under-coverage of *MNRAS* `SPRIGHT` (`PICP68 = 0.50`), while preserving accuracy and calibration under native missing host-star/orbital covariates and scarce few-shot sizes ($k = 8 \dots 256$)?
- **RQ3 (OOD Physical Consistency & JWST/Ariel Target Triage)**: Across held-out host-star spectral types (M/K/FG), long-period frontiers ($P > 30$ d), and the $1.5\text{–}2.0\,R_\oplus$ radius valley, does multi-fidelity EOS context injection reduce unphysical bulk-density predictions (exceeding pure-Fe or below H/He bounds)—and how substantially does propagating calibrated $p(M_p \mid R_p, x)$ into $p(\text{TSM} \mid x)$ change Kempton et al. (2018) JWST/Ariel target prioritization relative to deterministic *ApJ* `Forecaster` plug-ins?

## Statistical & Experimental Rigor Rules
Read `.agents/skills/ml-analysis-rigor/SKILL.md` before designing splits or metrics:
1. **No Multi-Planet System Leakage**: Always split using strict `GroupKFold` / `StratifiedGroupKFold` grouped by `hostname`, alongside a prospective temporal split (discovery year `<= 2021` vs. `>= 2022`).
2. **Inference Discipline**: Report Holm-adjusted $p$-values and paired bootstrap 95% confidence intervals; explicitly distinguish reductions in epistemic/calibration error from the ~0.396 dex astrophysical compositional variance floor.
3. **Fair Baselines**: Include Optuna-tuned GBDT/MLP baselines alongside default configurations, plus external calls to *ApJ* `Forecaster` and *MNRAS* `SPRIGHT`.

## Modal Cloud Compute & Secrets Discipline
Read `.agents/skills/modal-compute-discipline/SKILL.md` BEFORE any `modal` execution:
1. **Smoke Test First**: Always run `modal run modal_smoketest.py` first on a fresh environment.
2. **Approval Gate**: Present a filled Run Plan (entrypoint, container count, GPU/CPU type, estimated dollar cost, cached vs. new artifacts, verification & teardown plan) and obtain explicit user approval before launching any non-smoke Modal sweep.
3. **Volume Caching**: Persist all datasets, shards, predictions, and summary artifacts to `modal.Volume("exoplanet-pi-tfm-vol")` with a `MANIFEST.txt`.
4. **Secrets Safety**: Read `MODAL_TOKEN_ID` / `MODAL_TOKEN_SECRET` / `HF_TOKEN` from environment variables or Modal Secrets only. Never print, echo, log, or commit credentials.
