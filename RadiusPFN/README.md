# RadiusPFN • proposed research design

Start with AGENTS.md, then Protocol.md. The formatted copy is RadiusPFN_Design.pdf. Scope is a study design and implementation starter, not an authorized autonomous deployment. No labels, generated examples, results, credentials, model weights or installed environment are included. This is a separate proposed revision. It preserves the earlier upload.

## Immediate use
With Python 3.11 or newer, run these locally in this folder.

    python src/plan.py check
    python src/plan.py stage E00
    python src/expand.py
    python src/plan.py pages RadiusPFN_Design.pdf

The page check needs pdfinfo. The expansion prints the maximum planned fit IDs to standard output. The precomputed registry/planned_fits.csv already contains them, so avoid sending the full list to a model. It covers fits only. Add actual inference, extraction, audit, trial error, pilot, calibration check, external reference and control invocations to the attempt log. A selected refit equal to the default is a verified cache hit, never a fabricated extra run. Stage prefixes distinguish the feature set H from the holdout H. See Reuse.md for upstream sources.

## Agent handoff
Give the researcher this folder and the following first instruction.

> Read AGENTS.md. Begin E00 only. Document the closest competing full texts, date-aware novelty and checkpoint provenance. Return the evidence table and missing approvals. Do not call Modal, retrieve test labels, use example observations or publish. Continue to later stages only under the recorded authority and gates.

## What remains before experiments
The investigators must verify novelty, access and historical counts, approve the expanded range and thresholds, and resolve upstream synthetic pretraining. A custodian must populate the real ledgers. The adaptive agent must implement and audit access separation, ingestion, splits, tuning, production scoring, immutable logging and the constrained cloud runner before launch. The supplied files do not enforce permissions, cut off billing or perform a full fit. The offline plan checker tests arithmetic, identifiers, section count and the page cap. The E06 precision subcommand accepts real development summaries only. The forecast helper is a draft based on the upstream interface, syntax checked only. Review it against the pinned API and real development data before use.

A raw archive extract can contain held-out masses. Only the custodian may run the query. Never include data or secrets in a public package by default. Original smoke and requirement files under templates are inactive references, not install instructions. Use no unpinned environment. No external distribution without the human investigator's permission.
