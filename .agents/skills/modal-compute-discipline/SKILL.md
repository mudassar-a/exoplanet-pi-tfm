---
name: modal-compute-discipline
description: Plan, launch, monitor, and pull results from Modal.com runs without wasting credits or losing artifacts. Use this skill BEFORE any modal run/deploy/serve command, whenever the user mentions Modal, cloud compute, GPU training, generating mocks/simulations at scale, pulling results from a volume, or asks "how much will this cost". Also use when a run failed and results must be recovered. A PreToolUse hook gates every non-smoke modal run behind explicit user approval - fill the run plan first.
---

# Modal Compute Discipline

Rules distilled from the CosmoSBI (14,400-mock SBI pipeline) and TabPFN (nuclear ML
benchmark) projects. Credits are real money; every rule below prevents a specific,
previously-observed way of wasting them or losing results.

## Hard gate (mechanically enforced)

A PreToolUse hook (`~/.Codex/hooks/modal_run_gate.py`) intercepts every Bash command
matching `modal run|deploy|serve` that is not a smoke test and forces an explicit user
approval prompt. **Before hitting that prompt, present the filled run plan**
(`references/run_plan_template.md`) so the user approves something concrete.
Smoke tests (command contains "smoke", `--help`, `--version`, `--dry-run`) pass freely.

## The run ladder (never skip a rung)

1. **Cache check first.** Search local artifacts (`results/`, `data/`, `*.npz`, `*.csv`,
   volume manifests) and the Modal volume before computing anything. Most "we need a run"
   requests are actually re-analysis of saved predictions/summaries - free and instant.
   (TabPFN: bootstrap CIs and win-probabilities never needed a re-run; CosmoSBI: all
   paper metrics recompute from `results/cached/` in ~2 min.)
2. **Fill the run plan** (template in `references/`): objective, entrypoint, machines,
   estimated container-hours and dollars, what is cached vs newly computed, artifact
   paths, verification command, teardown, abort criteria.
3. **Smoke test** on one cheap container (`modal_smoketest.py` pattern) - verify
   connectivity, imports, volume mounts, and one tiny end-to-end unit before scaling.
4. **Scale** only after 1-3: data generation fans out over CPU containers; training uses
   the single cheapest adequate GPU (T4 unless profiling proves otherwise; the user's
   stack: GPU for foundation-model inference, CPU for tree baselines).
5. **Verify, then tear down** - never the other way around.

## Caching (the #1 credit saver)

- Cache **every** artifact to a Modal volume as it is produced: raw shards, summaries,
  trained weights, metrics. Reruns must never regenerate anything that exists.
- Write a `MANIFEST.txt` to the volume listing contents + shapes + creation date.
- Make resolution/grid/size configurable via env vars so ablations (e.g. 32^3 -> 64^3)
  reuse the same pipeline and existing summaries instead of forking the code.

## Pulling results without loss (the #2 pain)

- Pull via an assembly script (CosmoSBI `assemble.py` pattern), not ad-hoc downloads:
  it loads all shards, checks counts/shapes, and writes one unified local artifact.
- After pulling, run a **verification script** (CosmoSBI `verify_cache.py` pattern:
  29 deterministic PASS/FAIL checks on metrics, shapes, and physics sanity) and require
  the expected pass count before declaring the pull complete.
- **Never delete or tear down the remote volume until local verification passes.**
- Record the expected-failure baseline (e.g. "27/29 PASS; the R-hat FAIL is the known
  degenerate-direction case") so a weaker model does not "fix" a documented exception.

## Spend accounting

- State the budget before the run; report actual spend vs budget after. If a run will
  exceed ~2x the estimate mid-flight, stop and ask rather than letting it finish.
- Tear down GPUs promptly; idle attached GPUs are the classic silent leak.

## Failure recovery

- If a fan-out run partially fails: the volume has the completed shards - assemble what
  exists, list missing shard IDs, and rerun **only** the missing ones. Never restart the
  whole generation.
- If credentials/tokens are pasted in chat: flag it, use only for the task, suggest
  `modal secret` storage, never echo or commit them.

## Standing user gate (from memory, still applies)

Never launch a full training run without the user's explicit OK - the hook enforces the
prompt, but the *plan quality* is on you: no plan, no approval request.
