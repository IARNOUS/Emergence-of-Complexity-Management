"""Verify the two archived certificates without changing the working tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys

here = Path(__file__).resolve().parent
archive = here.parent / 'study' / 'Gap_Verification_Checked.zip'
with TemporaryDirectory() as work, ZipFile(archive) as z:
    for d in (5, 7):
        z.extract(f'certificate_{d}.csv', work)
    subprocess.run([sys.executable, str(here / 'audit.py')], cwd=work, check=True)
