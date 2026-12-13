"""Deterministic tracker generator for RadiusPFN (zero LLM calls).

Reads RadiusPFN/registry/* and RadiusPFN/state/* and emits:
  - tracker/tracker_data.json
  - tracker/tracker_data.js
  - tracker/google_sheets_summary.csv
  - tracker/google_sheets_stages.csv
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RP = ROOT / "RadiusPFN"
REG = RP / "registry"
STATE = RP / "state"
TRACKER = ROOT / "tracker"

MANUSCRIPT_META = {
    "short_name": "RadiusPFN",
    "working_title": (
        "Forecasting Small-Planet Masses Before Radial-Velocity Confirmation "
        "Using Orbital Period and Host-Star Properties"
    ),
    "primary_question": (
        "Can orbital period and host-star properties improve forecasts of small-planet "
        "masses (1 <= R < 4 R_Earth) beyond radius alone, when every predictor must "
        "predate the first published mass?"
    ),
    "current_abstract": (
        "Mass forecasts for small transiting exoplanets guide radial-velocity follow-up "
        "and atmospheric target selection, yet most empirical mass-radius relations rely on "
        "present-day planet catalogs and omit pre-mass temporal ordering. Here we evaluate "
        "whether pre-discovery orbital period and host-star properties improve probabilistic "
        "forecasts of small-planet masses (1 <= R_p < 4 R_Earth) beyond transit radius alone "
        "when every predictor strictly predates the first published radial-velocity mass "
        "measurement. Partitioning confirmed NASA Exoplanet Archive systems at 31 December "
        "2021 into a host-grouped development cohort (D) and a temporally sealed 2022-2026 "
        "radial-velocity holdout (H), alongside an independent TESS-Keck Survey validation "
        "sample (X), we compare a frozen Prior-Data Fitted Network (TabPFN-2.5) wrapped "
        "around training-fold power-law residuals against tuned quantile gradient boosting "
        "(CatBoost MultiQuantile), radius-plus-flux analytic controls, and published empirical "
        "relations (Forecaster, SPRIGHT). Primary inference evaluates host-mean 99-quantile "
        "pinball loss in log10(M_p/M_Earth) with a prespecified -0.010 dex superiority margin "
        "and tests whether calibrated predictive mass distributions improve sub-Neptune "
        "(1.6 <= R_p < 4 R_Earth) Kempton TSM > 90 prioritization prior to mass confirmation."
    ),
    "target_venues": "Nature Astronomy (Analysis stretch) / ApJ / AJ (<=14 pages, 0 SI)",
    "page_budget": 14,
    "supplement_allowed": False,
    "modal_authorized_usd": 40.0,
    "modal_active_cap_usd": 32.0,
    "modal_stage_cap_usd": 24.0,
    "modal_shared_overhead_usd": 8.0,
    "modal_untouched_reserve_usd": 8.0,
    "primary_margin_dex": -0.010,
    "seed": 20261213,
}


def read_csv_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow(row)


def build_stage_statuses(experiments: list[dict], state: dict, events: list[dict]) -> list[dict]:
    current_stage = state.get("stage", "E00")
    current_status = state.get("status", "NOT_STARTED")
    stage_order = [r["id"] for r in experiments]
    cur_idx = stage_order.index(current_stage) if current_stage in stage_order else 0

    spend_by_stage: dict[str, float] = defaultdict(float)
    events_by_stage: Counter[str] = Counter()
    for ev in events:
        st = ev.get("stage", "")
        events_by_stage[st] += 1
        val = ev.get("reconciled_usd") or ""
        if val:
            try:
                spend_by_stage[st] += float(val)
            except ValueError:
                pass

    enriched = []
    for idx, row in enumerate(experiments):
        sid = row["id"]
        if idx < cur_idx:
            st_status = "COMPLETED"
        elif idx == cur_idx:
            st_status = current_status
        else:
            st_status = "PENDING"
        enriched.append(
            {
                **row,
                "status": st_status,
                "event_count": events_by_stage[sid],
                "actual_usd": round(spend_by_stage[sid], 4),
            }
        )
    return enriched


def summarize_planned_fits(planned_rows: list[dict]) -> list[dict]:
    grouped: Counter[tuple[str, str]] = Counter()
    for r in planned_rows:
        grouped[(r["stage"], r["model"])] += 1
    return [
        {"stage": st, "model": mdl, "fit_count": cnt}
        for (st, mdl), cnt in sorted(grouped.items())
    ]


def main() -> None:
    TRACKER.mkdir(parents=True, exist_ok=True)

    state = json.loads((STATE / "state.json").read_text(encoding="utf-8"))
    tokens = json.loads((REG / "tokens.json").read_text(encoding="utf-8"))
    experiments = read_csv_rows(REG / "experiments.csv")
    planned_fits = read_csv_rows(REG / "planned_fits.csv")
    novelty = read_csv_rows(STATE / "novelty.csv")
    events = read_csv_rows(STATE / "events.csv")
    dependencies = read_csv_rows(STATE / "dependencies.csv")
    claim_map = read_csv_rows(STATE / "claim_map.csv")
    ai_use = read_csv_rows(STATE / "ai_use.csv")

    stages_enriched = build_stage_statuses(experiments, state, events)
    fit_summary = summarize_planned_fits(planned_fits)

    total_actual_usd = sum(float(s["actual_usd"]) for s in stages_enriched)
    completed_count = sum(1 for s in stages_enriched if s["status"] == "COMPLETED")
    abstract_words = len(MANUSCRIPT_META["current_abstract"].split())

    pending_gates = [
        {
            "id": "GATE-SYNTH-PRETRAIN",
            "stage": "E03 / E05",
            "owner": "Human Investigator",
            "status": state.get("tabpfn_pretraining_decision", "PENDING_HUMAN_DECISION"),
            "detail": (
                "Explicit sign-off required to use default TabPFN-2.5 weights "
                "(tabpfn-v2.5-regressor-v2.5_default.ckpt), which were pretrained on synthetic tasks "
                "under TABPFN-2.5 License v1.1 (non-commercial). Protocol forbids synthetic training/test rows "
                "from our pipeline."
            ),
        },
        {
            "id": "GATE-CUSTODIAN-E01",
            "stage": "E01 -> E02",
            "owner": "Custodian + Investigator",
            "status": state.get("label_access", "DENIED"),
            "detail": (
                "Custodian must execute registry/archive.adql TAP retrieval, construct timestamped "
                "predictor_sources.csv and sealed custodian_only.csv (keeping H/X RV outcomes sealed until E11), "
                "and verify floor counts (>=60 D hosts, >=40 scored H hosts, >=15/band, >=15 X hosts)."
            ),
        },
        {
            "id": "GATE-MODAL-E03",
            "stage": "Pre-E03",
            "owner": "Workspace Owner",
            "status": "CREDITS_AUTHORIZED_40_CAP_UNVERIFIED_DASHBOARD"
            if state.get("credits_verified") is False
            else "VERIFIED",
            "detail": (
                "User authorized up to USD 40.00 ($24 stages + $8 shared + $8 reserve). Before running Modal, "
                "owner confirms Modal dashboard gross cap <= USD 32 / $0 out-of-pocket, E00-E02 pass locally, "
                "and dependencies/pinned modal_smoketest.py hashes are locked."
            ),
        },
    ]

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "manuscript": {
            **MANUSCRIPT_META,
            "abstract_word_count": abstract_words,
            "abstract_word_limit": 200,
        },
        "state": {
            **state,
            "completed_stages": completed_count,
            "total_stages": len(stages_enriched),
            "actual_usd_total": round(total_actual_usd, 4),
            "remaining_authorized_usd": round(MANUSCRIPT_META["modal_authorized_usd"] - total_actual_usd, 4),
            "remaining_active_usd": round(MANUSCRIPT_META["modal_active_cap_usd"] - total_actual_usd, 4),
            "total_planned_fits": len(planned_fits),
        },
        "tokens": tokens,
        "stages": stages_enriched,
        "planned_fit_summary": fit_summary,
        "pending_gates": pending_gates,
        "novelty": novelty,
        "dependencies": dependencies,
        "claim_map": claim_map,
        "events": events,
        "ai_use": ai_use,
    }

    (TRACKER / "tracker_data.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )
    (TRACKER / "tracker_data.js").write_text(
        "window.RADIUSPFN_TRACKER = " + json.dumps(payload, indent=2) + ";\n",
        encoding="utf-8",
    )

    # Google-Sheets-ready CSV exports
    write_csv(
        TRACKER / "google_sheets_summary.csv",
        ["field", "value"],
        [
            {"field": "project", "value": MANUSCRIPT_META["short_name"]},
            {"field": "working_title", "value": MANUSCRIPT_META["working_title"]},
            {"field": "primary_question", "value": MANUSCRIPT_META["primary_question"]},
            {"field": "current_abstract", "value": MANUSCRIPT_META["current_abstract"]},
            {"field": "abstract_words", "value": f"{abstract_words} / 200"},
            {"field": "target_venues", "value": MANUSCRIPT_META["target_venues"]},
            {"field": "active_stage", "value": state.get("stage", "")},
            {"field": "stage_status", "value": state.get("status", "")},
            {"field": "completed_stages", "value": f"{completed_count} / {len(stages_enriched)}"},
            {"field": "modal_authorized_usd", "value": MANUSCRIPT_META["modal_authorized_usd"]},
            {"field": "modal_actual_usd", "value": round(total_actual_usd, 4)},
            {"field": "modal_remaining_usd", "value": round(MANUSCRIPT_META["modal_authorized_usd"] - total_actual_usd, 4)},
            {"field": "total_planned_fits", "value": len(planned_fits)},
            {"field": "novelty_papers_audited", "value": len(novelty)},
            {"field": "next_step", "value": state.get("next_step", "")},
            {"field": "updated_utc", "value": payload["generated_utc"]},
        ],
    )
    write_csv(
        TRACKER / "google_sheets_stages.csv",
        [
            "id",
            "status",
            "pages",
            "operation",
            "deliverable",
            "gate",
            "cpu_minutes",
            "t4_minutes",
            "l4_minutes",
            "cap_usd",
            "actual_usd",
            "event_count",
        ],
        [
            {
                "id": s["id"],
                "status": s["status"],
                "pages": s["pages"],
                "operation": s["operation"],
                "deliverable": s["deliverable"],
                "gate": s["gate"],
                "cpu_minutes": s["cpu_minutes"],
                "t4_minutes": s["t4_minutes"],
                "l4_minutes": s["l4_minutes"],
                "cap_usd": s["usd"],
                "actual_usd": s["actual_usd"],
                "event_count": s["event_count"],
            }
            for s in stages_enriched
        ],
    )
    print(
        f"Synced tracker: stage={state.get('stage')} ({state.get('status')}), "
        f"novelty={len(novelty)}, events={len(events)}, planned_fits={len(planned_fits)}"
    )


if __name__ == "__main__":
    main()
