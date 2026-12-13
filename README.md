# Physics-Informed Tabular Foundation Models for Exoplanet Characterization

Workspace and cloud-ready research scaffold for **Concept 1**: *Physics-Informed Tabular Foundation Models for Exoplanet Mass–Radius Inference and JWST/Ariel Target Prioritization* (target: self-contained 12–14 page *MNRAS* / *AJ* / *MLST* paper).

## Repository Contents
- [`LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md`](LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md) — Literature matrix across 26 full-text downloaded papers (*ApJ*, *ApJL*, *AJ*, *MNRAS*, *A&A*, *TMLR*, NeurIPS) + 9 companion papers, gap synthesis, and 5 vetted concepts.
- [`TOOLSTACK_AND_BOILERPLATES.md`](TOOLSTACK_AND_BOILERPLATES.md) — License-audited open-source libraries, baselines, and GitHub boilerplates.
- [`AGENTS.md`](AGENTS.md) — Project rules, locked RQ1–RQ3, statistical rigor checks, and Modal compute discipline.
- [`.agents/skills/`](.agents/skills/) — Bundled research skills automatically discovered by Antigravity Cloud / Remote Agents (`modal-compute-discipline`, `ml-analysis-rigor`, `research-idea-vetting`, `physics-manuscript-polish`, `research-paper-writing`, `humanizer`).
- [`metadata/`](metadata/) — JSON arXiv search & core paper metadata snapshots. *(Raw downloaded PDFs under `papers/*.pdf` are gitignored to keep the repo fast; all 26 arXiv URLs for re-fetching are listed in `LITERATURE_REVIEW_AND_RESEARCH_IDEAS.md` Section 6.)*
- [`modal_smoketest.py`](modal_smoketest.py) & [`requirements.txt`](requirements.txt) — Minimal single-container Modal GPU + volume persistence smoke test.

## Quickstart in Antigravity Web / Remote Agents + Modal
1. In **Antigravity Web** -> **Remote Environment Settings**, add your Modal credentials as encrypted environment variables / secrets:
   - `MODAL_TOKEN_ID`
   - `MODAL_TOKEN_SECRET`
   *(Optional if loading gated HuggingFace weights such as `TabPFN-2.5`: create a Modal secret or set `HF_TOKEN` securely.)*
2. Verify dependencies & Modal connectivity using the cheap single-T4 smoke test:
   ```bash
   modal run modal_smoketest.py
   ```
3. Before launching any scaled benchmark sweep on Modal, inspect `.agents/skills/modal-compute-discipline/references/run_plan_template.md`, cache all outputs to `modal.Volume("exoplanet-pi-tfm-vol")`, and confirm the Run Plan budget first.
