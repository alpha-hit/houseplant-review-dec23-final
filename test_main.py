import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import ENTRY


def test_entry_is_one_line_within_limit():
    assert "\n" not in ENTRY and ENTRY.strip()
    assert 1 <= len(ENTRY) <= 200


def test_main_writes_exact_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=Path(__file__).parent,
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        assert (Path(tmp) / "entry.txt").read_text(encoding="utf-8") == ENTRY
        assert result.stdout.strip() == ENTRY


if __name__ == "__main__":
    test_entry_is_one_line_within_limit()
    test_main_writes_exact_entry()
    print(f"OK: {len(ENTRY)} chars, one line, entry.txt exact")
