"""Minimal single-container Modal smoke test for Concept 1 (Exoplanet PI-TFMs).

Verifies GPU availability, core scientific/TFM package imports, and read/write
persistence on the shared `exoplanet-pi-tfm-vol` Modal Volume before any scaled run.
"""

from datetime import datetime, timezone
from pathlib import Path
import time

import modal

APP_NAME = "exoplanet-pi-tfm-smoketest"
VOLUME_NAME = "exoplanet-pi-tfm-vol"
VOL_MOUNT = "/vol"

app = modal.App(APP_NAME)
vol = modal.Volume.from_name(VOLUME_NAME, create_if_missing=True)

image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install(
        "torch",
        "numpy",
        "pandas",
        "scipy",
        "scikit-learn",
        "lightgbm",
        "catboost",
        "crepes",
        "astroquery",
        "astropy",
        "tabicl",
        "tabpfn",
    )
)


@app.function(image=image, gpu="T4", volumes={VOL_MOUNT: vol}, timeout=300)
def run_smoketest() -> dict:
    t0 = time.perf_counter()

    import importlib
    import torch

    cuda_ok = torch.cuda.is_available()
    gpu_name = torch.cuda.get_device_name(0) if cuda_ok else "CPU-only"

    packages = [
        "torch",
        "numpy",
        "pandas",
        "scipy",
        "sklearn",
        "lightgbm",
        "catboost",
        "crepes",
        "astroquery",
        "astropy",
        "tabicl",
        "tabpfn",
    ]
    import_status = {}
    for pkg in packages:
        try:
            mod = importlib.import_module(pkg)
            import_status[pkg] = getattr(mod, "__version__", "ok")
        except Exception as exc:  # pragma: no cover - diagnostic capture
            import_status[pkg] = f"ERROR: {exc}"

    timestamp = datetime.now(timezone.utc).isoformat()
    manifest_path = Path(VOL_MOUNT) / "smoketest_manifest.txt"
    manifest_lines = [
        f"timestamp_utc={timestamp}",
        f"cuda_available={cuda_ok}",
        f"gpu={gpu_name}",
        *(f"pkg.{k}={v}" for k, v in import_status.items()),
    ]
    manifest_path.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")
    vol.commit()

    readback = manifest_path.read_text(encoding="utf-8").splitlines()
    elapsed = round(time.perf_counter() - t0, 2)

    all_imports_ok = all(not str(v).startswith("ERROR:") for v in import_status.values())
    passed = cuda_ok and all_imports_ok and len(readback) >= 3

    return {
        "status": "SMOKETEST PASS" if passed else "SMOKETEST CHECK_WARNINGS",
        "elapsed_seconds": elapsed,
        "cuda_available": cuda_ok,
        "gpu": gpu_name,
        "volume_manifest_lines": len(readback),
        "imports": import_status,
    }


@app.local_entrypoint()
def main() -> None:
    result = run_smoketest.remote()
    print(f"Result: {result['status']} ({result['elapsed_seconds']}s)")
    print(f"GPU: {result['gpu']} (cuda={result['cuda_available']})")
    print(f"Volume '{VOLUME_NAME}' manifest lines verified: {result['volume_manifest_lines']}")
    for pkg, ver in result["imports"].items():
        print(f"  - {pkg}: {ver}")
