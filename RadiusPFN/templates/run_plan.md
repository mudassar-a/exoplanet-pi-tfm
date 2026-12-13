# Required batch approval record

Replace all brackets with verified information. Unresolved fields block launch. Attach the scope-approved protocol, environment lock and stop controls.

- Date, operator, stage, exact child IDs, command and commit SHA [ ]
- Source approval and data hash, sample role, overlap check, license and checkpoint SHA [ ]
- Credit expiry, remaining credits, workspace usage cap, current gross usage, net spend cap and cycle end [ ]
- Pre-run dashboard evidence, project total, stage total, unsettled and outstanding usage [ ]
- Count of calls, maximum one active container, profile, CPU tuple, memory tuple, startup, timeout, teardown allowance, stop time [ ]
- Estimated seconds from pilot, worst USD including overhead, maximum stage remaining, token headroom [ ]
- Image digest, packages and cache hits against content hashes [ ]
- New outputs, verification assertions, manual cancellation method, evidence export, storage end date [ ]
- Approval identity, date, allowed actions and immutable record reference [ ]
- After execution record actual charges, volume readback in a fresh process, stop confirmation and differences [ ]

## Implementation contract for the paid runner

Proposed profiles use cpu=(1.0,2.0), memory=(4096,8192) MiB, max_containers=1, min_containers=0, retries=0, startup_timeout=120, timeout at most 1800 seconds. For T4 smoke set timeout=300. Keep one global dispatch lock. No detached jobs, map fan-out, warm pool or background deployments. Platform preemption or repeated container starts require reconciliation even with zero application retries. Use an independent wall timer, checkpoint before deadline and verify stopped applications in the dashboard. Enforce job counts, elapsed seconds and dollars, whichever binds first.

Keep the original smoke as an inert reference. Build an approved pinned modal_smoketest.py before execution. Replace mutable package names with verified versions and image digest, include pytabkit, Optuna and all used packages or approved isolated wrappers. Raise on CUDA or import warnings. Use an infrastructure-only smoke, then the approved E03 D probe. Commit to exoplanet-pi-tfm-vol at /vol/v1/<stage>/<attempt>/ with MANIFEST.txt, checksums, row counts and signed identities. Never mount sealed labels on that volume. Export the private label ledger only to the custodian. Re-read volume artifacts from a distinct container within the allowance. Do not delete any original evidence.

Planned entrypoints after implementation are modal run modal_smoketest.py followed by modal run runner.py --stage E03 --profile L4 for a real D probe, then modal run runner.py --stage ID --profile PROFILE --batch HASH for batches. These are specifications only. runner.py does not ship here. Bind each command to reviewed implementation and an immutable approved batch. Do not use this text to execute unreviewed code.
