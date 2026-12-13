# Modal Run Plan (fill completely before requesting approval)

**Objective** - one sentence: what question does this run answer that cached artifacts cannot?

**Cache check** - what was searched (local dirs, volume manifest) and why existing
artifacts are insufficient. If anything partial exists, state what is reused.

**Entrypoint** - exact command (`modal run scripts/....py::main --args`), git state clean?

**Machines & cost estimate**
| Stage | Container type | Count | Est. time | Est. $ |
|---|---|---|---|---|
| generation | CPU | | | |
| training | T4 (or justify bigger) | | | |
| **Total** | | | | **$** |

Budget stated by user: $____. Abort threshold: 2x estimate.

**Artifacts produced** - volume paths + expected shapes/counts; MANIFEST.txt updated?

**Smoke test** - command run, result (must be PASS before this plan is submitted).

**Post-run verification** - the exact command (assemble + verify script) and the
expected PASS count, including known documented exceptions.

**Teardown** - what gets stopped/detached, and the rule: only after verification passes.
