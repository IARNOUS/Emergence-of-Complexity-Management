"""Reproduce and verify the pilot without overwriting published results."""
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(folder):
    for entry in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, filename = entry.split()
        actual = hashlib.sha256((folder / filename).read_bytes()).hexdigest()
        if digest != actual:
            raise ValueError(f"Checksum mismatch for {folder / filename}")
        print("Verified", filename, flush=True)


if __name__ == "__main__":
    check(ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name in ("reference", "stress", "verify", "robustness", "figure"):
            script = shutil.copy(ROOT / (name + ".py"), work)
            subprocess.run([sys.executable, script], cwd=work, check=True)
        check(work)
        print("All five regenerated datasets match the archived results.")
