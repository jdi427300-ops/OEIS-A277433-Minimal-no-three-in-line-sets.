"""Verify the unmodified archive against its local SHA256SUMS file."""
from pathlib import Path
from hashlib import sha256
import os
os.chdir(Path(__file__).resolve().parent)
rows=Path("SHA256SUMS").read_text(encoding="ascii").splitlines()
for row in rows:
    expected,file=row.split("  ",1)
    if sha256(Path(file).read_bytes()).hexdigest()!=expected:
        raise ValueError(file)
print("PASS. Verified",len(rows),"files against SHA256SUMS.")

