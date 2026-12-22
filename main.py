#!/usr/bin/env python3
"""Printer excuse entry: writes one line to entry.txt."""
import os
import tempfile
from pathlib import Path

LINE = "Sorry, I printed your boarding pass as a 47-page meditation on cyan because the magenta cartridge has unionized."

def main() -> int:
    assert len(LINE) <= 150, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, out_dir / "entry.txt")
        os.chmod(out_dir / "entry.txt", 0o644)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    assert (out_dir / "entry.txt").read_bytes() == data
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
