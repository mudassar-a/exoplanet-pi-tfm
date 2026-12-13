# Libraries, Tools, License Audit & Free-to-Use Boilerplates

> **Reference Companion** to [`LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md`](file:///c:/Users/Mudassar/Music/Foundation%20models%20for%20exoplanet/LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md).  
> Every library and boilerplate below was checked for open-source / academic usage licensing so your 10–15 page astrophysics + foundation-model project stays clean for peer review, arXiv, and public GitHub release.

---

## 1. License Quick-Check (Code vs. Weights)

| License Category | Practical Implications for Your Paper & Public Repo | Representative Packages |
| :--- | :--- | :--- |
| **OSI Permissive (`MIT` / `Apache-2.0` / `BSD-3`)** | Free for academic **and** commercial use, modification, redistribution, and open GitHub release with attribution. | `tabicl`, `TabDPT`, `lazy-tfm` (wrapper), `tabDensityComparisons`, `astroquery`, `astropy`, `forecaster`, `TauREx3`, `sbi`, `MAPIE`, `crepes`, `pytabkit`, `AstroCLIP`, `AION`, `SpecCLIP`, `AstroM3` (code) |
| **Academic-Free / Non-Commercial Weights** | Library code is `Apache-2.0`, **free for academic research & benchmarks**, but pretrained model weights restrict commercial deployment without a separate agreement. *(Safe to benchmark; document weight license in Data/Code Availability and never redistribute weights directly.)* | `TabPFN` (v2 / 2.5 / 3 / 3.5 weights under Prior Labs / TabPFN License), `mackelab/npe-pfn`, `LimiX` |
| **OSI Copyleft (`GPL-3.0`)** | Free to install, run, and compare against in your paper; if you **copy or modify** their source into your repo, derivative code must also be `GPL-3.0`. Calling them via external `pip` / subprocess wrapper keeps your own repo cleanly `MIT`/`Apache-2.0`. | `spright` (*MNRAS* 2024), `mrexo` (*ApJ* 2023) |

---

## 2. Core Libraries & Tools by Stack Layer

### A. Tabular Foundation Models (TFMs) & Training-Free SBI
- **`tabicl`** (`pip install tabicl`) · https://github.com/soda-inria/tabicl — **BSD-3-Clause** (fully free code + weights; fast two-stage column-then-row attention ICL for regression/classification).
- **`TabDPT`** · https://github.com/layer6ai-labs/TabDPT-inference — **Apache-2.0** (fully free code + real-data pretrained weights).
- **`tabpfn`** (`pip install tabpfn`) · https://github.com/PriorLabs/TabPFN — **Apache-2.0 (code)** / **Prior Labs Non-Commercial (weights)** (free for academic research; native bar-distribution/quantile predictive densities and native missing-value handling).
- **`sbi`** (`pip install sbi`) · https://github.com/sbi-dev/sbi — **Apache-2.0** (standard Simulation-Based Inference suite: NPE, FMPE, SBC rank uniformity checks, and posterior predictive checks for Concepts 2 & 5).

### B. Astrophysics Data Access, Exoplanet $M$–$R$, & Atmospheric Retrieval
- **`astroquery`** (`pip install astroquery`) · https://github.com/astropy/astroquery — **BSD-3-Clause** (`NasaExoplanetArchive.query_criteria(...)` TAP client for date-pinned, reproducible catalog snapshots).
- **`astropy`** (`pip install astropy`) — **BSD-3-Clause** (physical constants, units, and dimensional consistency checks for Buckingham-$\Pi$ invariants).
- **`forecaster`** · https://github.com/chenjj2/forecaster — **MIT** (Chen & Kipping 2017 *ApJ* hierarchical Bayesian $M$–$R$ baseline).
- **`spright`** (`pip install spright`) · https://github.com/hpparvi/spright — **GPL-3.0** (Parviainen et al. 2024 *MNRAS* 3-component Student-$t$ small-planet baseline).
- **`mrexo`** (`pip install mrexo`) · https://github.com/shbhuk/mrexo — **GPL-3.0** (Kanodia et al. 2023 *ApJ* nonparametric multidimensional $M$–$R$ baseline).
- **`TauREx 3`** (`pip install taurex`) · https://github.com/ucl-exoplanets/TauREx3_public — **BSD-3-Clause** (open forward radiative-transfer simulator & nested-sampling retrieval engine for Concept 2).

### C. Calibration, Conformal Prediction, Proper Scoring & Classical ML Baselines
- **`MAPIE`** (`pip install mapie`) · https://github.com/scikit-learn-contrib/MAPIE — **BSD-3-Clause** (split conformal & conformalized quantile regression).
- **`crepes`** (`pip install crepes`) · https://github.com/henrikbostrom/crepes — **MIT** (fast **Mondrian / radius-stratified conformal prediction** to fix the class-conditional coverage failure documented in Alizadehsabegh et al., 2026).
- **`scoringrules` / `properscoring`** — **Apache-2.0** (CRPS, log-score, and proper scoring metrics).
- **`pytabkit`** (`pip install pytabkit`) · https://github.com/dholzmueller/pytabkit — **MIT / Apache-2.0** (strong `RealMLP` & `TabM` deep tabular baselines out of the box).
- **`lightgbm`** (**MIT**), **`catboost`** (**Apache-2.0**), **`xgboost`** (**Apache-2.0**), **`optuna`** (**MIT**), **`scikit-learn`** (**BSD-3-Clause**, `GroupKFold`), **`shap`** (**MIT**), **`corner`** (**BSD-2-Clause**).

---

## 3. Ready-to-Use GitHub Boilerplates (Fork & Adapt Fast)

| Boilerplate Repo | License | Best Concept Fit | What You Reuse Immediately |
| :--- | :--- | :--- | :--- |
| **`biprateep/lazy-tfm`**<br>https://github.com/biprateep/lazy-tfm | **MIT** *(wrapper)* | **Concepts 1 & 3** | Unified wrapper for frozen TFMs (`TabPFN`, `TabICL`/Kumo, `LimiX`), common-grid conditional PDF extraction, bagging ensembles, and `CDE` loss scoring (Dey & Speagle, Oct 2026). |
| **`rizbicki/tabDensityComparisons`**<br>https://github.com/rizbicki/tabDensityComparisons | **Apache-2.0** | **Concepts 1, 3 & 4** | End-to-end conditional density benchmark harness comparing TFMs vs. `FlexZBoost`, `MDN`, and `Flow-Spline` across `CRPS`, `NLPD`, `CDE` loss, `PIT` calibration, and runtime (Izbicki & Rodrigues, *TMLR* 2026). |
| **`DeltaFloflo/exoplanet_imputation`**<br>https://github.com/DeltaFloflo/exoplanet_imputation | **Open Source** *(verify `LICENSE` file)* | **Concept 1** | NASA Exoplanet Archive ingestion, cleaning, missingness masking, and probabilistic mass-imputation scripts (Lalande et al., 2024). |
| **`mackelab/npe-pfn`**<br>https://github.com/mackelab/npe-pfn | **Academic / Prior Labs terms** | **Concepts 2 & 5** | Ready-made training-free autoregressive `NPE-PFN` and sequential `TSNPE-PFN` pipeline with SBC & posterior evaluation (Vetter et al., 2025). |
| **`PolymathicAI/AstroCLIP`**<br>https://github.com/PolymathicAI/AstroCLIP | **MIT** | **Concept 3** | *MNRAS* cross-modal galaxy image/spectrum embedding & zero-shot regression boilerplate. |
| **`PolymathicAI/AION`**<br>https://github.com/PolymathicAI/AION | **MIT** | **Concepts 3 & 4** | Omnimodal astronomical tokenization & downstream probing scaffolding. |
| **`Xiaosheng-Zhao/SpecCLIP`**<br>https://github.com/Xiaosheng-Zhao/SpecCLIP | **MIT** | **Concept 4** | *ApJ* stellar spectral FM embeddings (`LAMOST`/`Gaia XP`) + SBI downstream heads. |
| **`M-Rizhko/AstroM3`**<br>https://github.com/M-Rizhko/AstroM3 | **MIT** *(code)* / **CC BY 4.0** *(weights)* | **Concept 4** | *AJ* trimodal photometry + spectra + metadata alignment & few-shot probing template. |

---

## 4. Free Journal LaTeX Templates (10–15 Page Manuscripts)

- **MNRAS Official LaTeX Template**: `mnras.cls` (free academic template via CTAN / Oxford University Press).
- **AASTeX v6.3.1 / v7** (*ApJ* / *ApJL* / *AJ*): LPPL free official AAS template via https://journals.aas.org/aastexguide/.
- **MLST / IOP**: `iopart` or REVTeX 4-2 (LPPL free).

---

## 5. Recommended Minimal Starter Stack (Concept 1 Fast-Track)

If starting with **Concept 1 (*Physics-Informed TFMs for Exoplanet Mass–Radius & JWST/Ariel Prioritization*)**, keep your repository cleanly **`MIT` / `Apache-2.0`** while comparing against all *ApJ*/*MNRAS* baselines:

1. **Benchmark Harness**: Adapt `rizbicki/tabDensityComparisons` (`Apache-2.0`) + `biprateep/lazy-tfm` (`MIT`) for unified `CRPS`, `NLPD`, `PIT`, and `PICP68/95` evaluation under strict `GroupKFold(hostname)`.
2. **Data & Physics Layer**: `astroquery` + `astropy` (`BSD-3-Clause`) for NASA TAP queries and Buckingham-$\Pi$ nondimensional ratios ($R_p/R_*$, Keplerian $a/R_*$, scaled insolation) + Zeng et al. (2019) EOS curves as `source=0` multi-fidelity anchors.
3. **Model & Baseline Suite**: `tabicl` (`BSD-3`), `TabDPT` (`Apache-2.0`), `tabpfn` (`Apache-2.0` code / academic-free weights), `pytabkit` / `lightgbm` / `catboost` / `optuna` (`MIT` / `Apache-2.0`), plus unmodified external baseline evaluations of `forecaster` (`MIT`) and `spright` (`GPL-3.0`, imported as external package rather than vendored).
4. **Calibration Layer**: `crepes` (`MIT`) for radius-stratified Mondrian conformal baselines alongside native TFM predictive quantiles.
