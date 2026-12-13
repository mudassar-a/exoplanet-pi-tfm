# Cloud & Web Handoff (`RadiusPFN` Protocol v1.0)

> Read [`RadiusPFN/AGENTS.md`](RadiusPFN/AGENTS.md) and [`RadiusPFN/Protocol.md`](RadiusPFN/Protocol.md) first.  
> Progress webpage: [`tracker/index.html`](tracker/index.html) (sync with `python RadiusPFN/src/sync_tracker.py`).

## Authorized Envelope & Active Gates
- **Modal Authorized Headroom**: USD 40.00 (`$24` stage caps across E03/E04/E05/E07/E08/E09/E12 + `$8` shared build/overhead + `$8` untouched reserve).
- **Mandatory Local Prerequisites Before Modal (`E03`)**:
  1. **E00**: Complete `RadiusPFN/state/novelty.csv`, date-aware search, and `TabPFN-2.5` synthetic pretraining decision.
  2. **E01–E02**: Custodian builds dated `predictor_sources.csv` & sealed `custodian_only.csv` (real observations only; `>= 60` D hosts, `>= 40` scored H hosts, `>= 15` H hosts/band, `>= 15` X hosts).
  3. **Pre-E03 Gate**: Pin package versions/SHA digests in `RadiusPFN/state/dependencies.csv`, build pinned `modal_smoketest.py`, confirm USD 32 gross / USD 0 overage cap in Modal dashboard, and obtain human sign-off on `TabPFN-2.5` synthetic pretraining.

## Opening Prompt for Remote Session
> Read `AGENTS.md` and `RadiusPFN/AGENTS.md`. Inspect `RadiusPFN/state/state.json` and resume cleanly from the next unblocked stage, logging every event to `RadiusPFN/state/events.csv` and refreshing `python RadiusPFN/src/sync_tracker.py`.
