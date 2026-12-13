# Cloud Handoff & Execution Roadmap (Concept 1)

> **Purpose**: Keep Antigravity Web (Remote Agent) sessions short, cheap on quota, and deterministic by splitting work into 4 lean milestones backed by `modal.Volume("exoplanet-pi-tfm-vol")`.

---

## 1. Current Repository State
- **Locked Scope & RQs**: `AGENTS.md` (*Physics-Informed Tabular Foundation Models for Exoplanet Mass–Radius Inference and JWST/Ariel Target Prioritization*, 12–14 pages, *MNRAS* / *AJ* / *MLST*, minimal/no supplementary).
- **Literature & Toolstack**: `LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md` (26 full-text arXiv PDFs + 9 companion records) and `TOOLSTACK_AND_BOILERPLATES.md` (license-audited stack).
- **Bundled Skills**: `.agents/skills/` (`modal-compute-discipline`, `ml-analysis-rigor`, `research-idea-vetting`, `physics-manuscript-polish`, `research-paper-writing`, `humanizer`).
- **Cloud Smoke Test**: `modal_smoketest.py` & `requirements.txt`.

---

## 2. Four Lean Milestone Sessions (Save Credits!)

Run **one short session per milestone** so conversation context stays small and every expensive Modal prediction is cached once:

### Milestone 1 — Modal Smoke Test & Leakage-Safe Dataset Snapshot
1. Run `modal run modal_smoketest.py` and confirm GPU (`T4`) + imports + volume persistence (`SMOKETEST PASS`).
2. Query date-pinned NASA Exoplanet Archive TAP `ps` table (strict dynamical RV/TTV masses + transit radii, $\sigma_M/M < 0.25$, $\sigma_R/R < 0.08$, excluding catalog-imputed $M$–$R$ rows).
3. Construct and freeze splits:
   - 5-fold × 5-seed `StratifiedGroupKFold` grouped strictly by `hostname`,
   - Prospective temporal split (`disc_year <= 2021` vs. `>= 2022`),
   - OOD holdouts: host spectral types (M / K / FG), long-period frontier ($P > 30$ d), and radius valley ($1.5\text{–}2.0\,R_\oplus$).
4. Cache clean dataset, splits, and Zeng et al. (2019) EOS curves into `modal.Volume("exoplanet-pi-tfm-vol")` alongside `MANIFEST.txt`.

### Milestone 2 — Baselines & Physics-Informed TFMs (RQ1)
1. Fill `.agents/skills/modal-compute-discipline/references/run_plan_template.md` with container counts, GPU/CPU types, and dollar estimate, and get explicit user approval before scaling.
2. Benchmark on identical splits:
   - **Astrophysics & Classical Baselines**: Fitted power law, *ApJ* `Forecaster`, *MNRAS* `SPRIGHT` (on $0.5\text{–}6.5\,R_\oplus$), and default + Optuna-tuned `LightGBM`, `CatBoost`, `RealMLP`.
   - **Raw & Physics-Informed TFMs**: `TabPFN-2.5`, `TabICL`, `TabDPT`, wrapped with Buckingham-$\Pi$ dimensionless covariates ($R_p/R_*$, $a/R_*$, scaled insolation), power-law residuals ($\Delta\log_{10}M_p$), and multi-fidelity Zeng EOS curves (`source=0`).
3. Persist every per-planet point prediction and conditional predictive distribution/quantiles to the Modal Volume.

### Milestone 3 — Calibration, Missingness, OOD & TSM Triage (RQ2 & RQ3)
*(Zero GPU re-runs — compute purely from Milestone 2 cached predictions + CPU evaluation)*:
1. Score full-sample + regime RMSE (`<1.6`, `1.6–4`, `>4 R_Earth`), `CRPS`, `NLPD`, `PIT`, and class-conditional `PICP68/95` (native TFM vs. split conformal vs. radius-stratified Mondrian `crepes`).
2. Run few-shot curves ($k = 8 \dots 256$), native missing-covariate ablation, density-bound violation audit (pure-Fe / H-He limits), and Holm-adjusted paired bootstrap 95% CIs.
3. Propagate calibrated $p(M_p \mid R_p, x)$ into Kempton et al. (2018) $p(\text{TSM} \mid x)$ to measure JWST/Ariel target re-ranking relative to deterministic `Forecaster` plug-ins.

### Milestone 4 — Figures, Tables & 12–14 Page Manuscript
Generate the 5 publication figures + 4 LaTeX tables and draft/audit the self-contained manuscript using `.agents/skills/physics-manuscript-polish` and `.agents/skills/humanizer`.

---

## 3. Opening Prompt for Your First Antigravity Web Session
Paste this once `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET` are set in **Remote Environment Settings**:

> Read `AGENTS.md` and `HANDOFF.md`, verify `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET` are available (never print secrets), run `modal run modal_smoketest.py`, and report the result before we start Milestone 1.
