---
name: research-idea-vetting
description: Vet and select research ideas, observables, and datasets for Mudassar's nuclear/astrophysics ML papers. Use whenever the user asks whether to add/remove/swap an observable, whether an idea is "groundbreaking" or fragile, how a scope change affects claim strength, whether data from another field fits, how to differentiate from a colleague's work, or what the next paper should be. Also trigger for "what should I work on next", venue selection, and career-direction questions that touch research strategy.
---

# Research Idea Vetting (Nuclear/Astro ML)

Decision rules distilled from the TabPFN/PRC project sessions. The user's papers pair
machine-learning methods with nuclear observables; every vetting decision below exists
because it was tested in a real deliberation and survived.

## The observable fit test

A candidate observable/dataset fits one of his papers **iff** it passes all of:

1. **Indexed by the paper's unifying key.** For nuclear papers that key is $(Z,N,A)$ — one
   scalar target per nuclide. Distribution-valued targets (fission yields $Y(A)$) or
   differently-keyed data (stellar parameters, keyed by star) fail this and would
   fracture the paper into two fields. One paper, one key.
2. **Experimental ground truth.** Labels must be measurements, not theory-extracted
   quantities. (Fission barriers failed here: "experimental" barriers are model-dependent
   extractions, which poisons a leakage-safe, experiment-grounded protocol.)
3. **Public, citable, redistributable-or-linkable data.** Check the source's terms before
   committing: AME/IAEA are open; KADoNiS is scrape-only (cite + link, never republish).
   Record the canonical citation URL at adoption time.
4. **A theory baseline to beat.** The ML-vs-theory comparison is what physicists respect.
   Each observable needs its analogue of MACS↔TENDL: binding↔FRDM/WS4/RHB, radii↔RHB,
   β-decay half-lives↔FRDM+QRPA (Möller) / relativistic QRPA (Marketin).
5. **A sparse-data angle.** His central thesis is low-data viability, so the observable
   should be genuinely scarce where it matters (measured for hundreds, needed for thousands).
6. **Differentiation from collaborators.** Ask explicitly whether a colleague is working
   on the same observable+method. Overlap with someone nearby costs more than the
   observable is worth (this is why MACS was removed from the PRC paper).

## Ranked candidate bank (as of 2026-07)

For astrophysics scope: **β-decay half-lives** (r-process clock; NUBASE/ENSDF; log-scale;
spans neutron-rich frontier; clean QRPA baseline) ≫ **β-delayed neutron $P_n$** (IAEA
evaluation; noisier, good third observable) > **α-decay Q/half-lives** (weaker astro tie)
> **fission barriers/yields** (fails tests 1–2, avoid). Stellar parameters fail test 1.
Preferred plan on record: β-decay as a *separate* astro-facing paper, not bolted onto the
structure paper.

## Scope-change analysis (add/remove/keep decisions)

When the user asks "what happens if I remove/add X":

- Map every headline claim to the observables that carry it. A removal is safe when the
  core claims (e.g. RQ1/RQ2/RQ3) survive on the remaining observables; what's actually
  lost is *positioning* (title scope, field identity, one theory comparison) — say so
  explicitly and separately from rigour.
- Distinguish *fragile* evidence (small-n holdouts, overlapping bootstrap CIs) from
  *solid* evidence (large-n, disjoint CIs). Prefer **demote, don't delete** — cut the
  fragile part, keep the solid part — unless there's an external reason (colleague
  overlap) to remove wholesale.
- Removing weak evidence *raises* average rigour; never frame a cut as a loss of rigour.

## Venue and career logic

- Nuclear-structure benchmark → PRC. Methods-forward framing → MLST/CPC. Cross-domain
  ML showcase → a different paper entirely, not a scope creep of the current one.
- The user is drifting toward astrophysics deliberately. Favor ideas that build an
  astro-facing record via the **nuclear-astrophysics bridge** (nucleosynthesis inputs,
  r-/s-process) over hard jumps to observational/stellar astro.

## Conduct

Give a recommendation with reasons, not an options catalog. Be honest about weaknesses
in his current work even when he is invested in it — he has codified "honesty above
polish" as a standing rule. When an idea fails the fit test, say which test it failed
and what the nearest passing alternative is.
