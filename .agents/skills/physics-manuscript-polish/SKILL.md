---
name: physics-manuscript-polish
description: Writing, revising, and auditing Mudassar's physics manuscripts (PRC/CPC/REVTeX style) - narrative framing, en-dash and style rules, citation verification, pre-delivery audits, and the review-fix loop. Use whenever editing a .tex manuscript, adding or checking citations, rewriting an abstract/intro/section, removing or adding an observable/section, preparing a submission package, compiling LaTeX builds, or when the user asks to "fix", "polish", "humanize", "audit", or "review" any paper deliverable.
---

# Physics Manuscript Polish (PRC/CPC Workflow)

Codified from the user's own written rules (Bologna kit) plus everything that survived
the TabPFN/PRC revision cycles. Apply these by default on any paper deliverable — the
user should not have to re-request them.

## Standing style rules (non-negotiable)

1. **En dashes, never em dashes.** In LaTeX use spaced ` -- `, never `---` or U+2014.
   Before delivery, grep every .tex/.md deliverable for `---` and U+2014: expect **zero**.
   Careful with blind regex fixes — `---`→`--` mangles comment-ruler lines and can glue
   code onto comments (it broke a preamble once).
2. **Banned word: "surrogate."** Use "model", "predictor", "data-driven model". Grep for
   it before delivery: zero hits.
3. **Humanizer pass.** Remove AI-pattern tics: colon-reveals ("eliminates both:"),
   semicolon chains, "-ing" tack-ons, rule-of-three padding. One paragraph = one message,
   first sentence states it.
4. **Honesty above polish.** Never overclaim; declare gaps; if a check falsifies a claim,
   reframe the document rather than defend it. Numbers carry uncertainties; gains carry
   $p(\Delta>0)$ or CIs (see the `ml-analysis-rigor` skill).

## Narrative framing

Frame papers around an explicit research question with testable conditions (the RQ1/RQ2/RQ3
pattern), answered condition-by-condition in Results/Discussion/Conclusion. Contributions
as a bulleted list in the intro; a root-cause sentence for the failure mode being studied;
every figure both referenced AND interpreted in prose.

## Citation protocol (zero tolerance for fabrication)

- **Never write a reference from memory.** Verify each via web (DOI/arXiv/publisher index)
  before adding. If a locator (article number, pages) can't be verified, leave it out or
  mark it — do not guess one.
- Maintain `CITATION_VERIFICATION.md` next to the manuscript: one row per added reference
  with identifier, the claim it supports, and status **[V]** (web-verified), **[P]**
  (transcribed from a published bib, re-check pending), **[P!]** (locator unconfirmed).
- 3-step check per entry: resolve identifier → match metadata (authors/journal/volume/year)
  → confirm the abstract supports the sentence citing it.
- **Methods citation audit**: every named model, dataset, theory baseline, and technique
  (eponymous quantities like the Casten P-factor, methods like the bootstrap, libraries
  like scikit-learn) must trace to an original source. Cite both algorithm and
  implementation when both exist.
- After edits: no undefined references/citations in the .log, no orphan `\bibitem`
  (grep each key for a matching `\cite`), no orphan floats (every `\label` has a `\ref`).

## Build system (single-source column toggle)

One `main.tex`, two builds:

```
pdflatex main.tex                                                  # one-column referee
pdflatex -jobname=main_twocolumn "\def\twocolflag{1}\input{main.tex}"   # two-column journal
```

Compile each twice; check the .log for undefined refs. Whitespace in the one-column
`preprint` build is normal (full-page floats) — the two-column build is the real layout.
Tables/figures are script-generated and may live in TWO places (a working copy and a
`submission_ready/` copy): regenerate via scripts, then **copy across** — never hand-edit.

## Pre-delivery audit (run every time, takes a minute)

Run `scripts/audit_manuscript.py <files...>` from this skill's directory (or the
equivalent greps) and require all-PASS:

- 0 × `---`, 0 × U+2014, 0 × "surrogate" (case-insensitive) in every deliverable
- both builds compile clean, no undefined refs/citations
- no orphan bibitems or unreferenced floats
- regenerate the auto-verifying supplement (if the project has one) and confirm all-PASS

## Review-fix loop

Before submission, run a simulated multi-reviewer pass (the ARS reviewer skill or
equivalent): independent methodology / domain / practitioner / devil's-advocate reads,
then a priority-ordered roadmap. Then fix the roadmap items, preferring re-analysis of
saved predictions over re-runs, and rescope any claim the review showed to be broader
than the evidence (e.g. "trees collapse" → "default-configuration trees collapse").

## Scope surgery (adding/removing an observable or section)

Removal is mechanical but global — work through this checklist in order: title → abstract
→ intro (observables list, contributions, roadmap) → data section + Table 1 → protocol →
models/theory baselines → results (delete the section, filter shared tables/figures via
the generation scripts) → discussion → conclusion → limitations → data availability →
bibliography (drop now-orphaned refs) → supplement script → regenerate everything →
recompile all builds → run the full audit → grep the removed term across the manuscript:
expect zero.
