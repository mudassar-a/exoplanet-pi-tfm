# Project Instructions: RadiusPFN (Superseded Protocol v1.0)

> **Superseding Notice**: `RadiusPFN/` is the active, strict study design and controller specification (`RadiusPFN/AGENTS.md` and `RadiusPFN/Protocol.md`), replacing the earlier exploratory Concept 1 draft (`Zeng EOS synthetic rows` are **disallowed** under `RadiusPFN`). Read `RadiusPFN/AGENTS.md` and `RadiusPFN/Protocol.md` before any experiment, data access, or Modal invocation.

## Locked Research Question (`RadiusPFN/Protocol.md`)
> *Can orbital period and host-star properties improve forecasts of small-planet masses ($1 \le R < 4\,R_\oplus$) beyond radius alone, when every predictor must predate the first published mass?*

- **Partitions**: Development `D` (first RV mass public $\le$ 2021-12-31), Sealed Primary Holdout `H` (transiting by 2021-12-31, first RV mass 2022-01-01 to 2026-12-13), External `X` (TESS–Keck Survey XX hosts), Discovery Stress `S` (2022–2026 discoveries).
- **Primary Test**: Paired host-mean 99-quantile pinball loss (approximating CRPS in dex) on `H`: `F-PFN` minus `R-PFN` upper 95% bootstrap bound $< -0.010$ dex, plus Holm-adjusted paired tests (`F-PFN` vs. `F-CatBoost`, flux-hinge control, and `R-PFN` MAE) and sub-Neptune ($1.6 \le R < 4\,R_\oplus$) Kempton `TSM > 90` shortlist exercise.
- **Target Output**: Self-contained $\le$ 14-page PDF (zero SI, Extended Data, or hidden appendices).

## Hard Scientific & Safety Gates
1. **No Synthetic/Example Observations**: Strictly no generated EOS rows, fake labels, or mock datasets anywhere in science, pipelines, or demos.
2. **Stage Progression (`E00`–`E13`)**: Execute in strict order (`python RadiusPFN/src/plan.py stage EXX`). Complete `E00–E02` locally before any cloud run.
3. **Human Gates**:
   - Explicit human sign-off required for default `TabPFN-2.5` synthetic pretraining before `E03`/`E05`.
   - Custodian-only access to sealed `H`/`X` RV outcomes until `E11`.
4. **Modal `$40` Envelope**: User authorized up to **USD 40** (`$24` stage caps + `$8` shared overhead + `$8` untouched reserve). Follow `RadiusPFN/templates/run_plan.md` + `.agents/skills/modal-compute-discipline/SKILL.md`: verify pinned `modal_smoketest.py`, gross cap $\le \$32$, single container sequentially, and log every attempt in `RadiusPFN/state/events.csv`.
5. **Live Progress Tracker**: Always run `python RadiusPFN/src/sync_tracker.py` after updating `RadiusPFN/state/` so `tracker/index.html` and Google-Sheets CSVs stay current.
