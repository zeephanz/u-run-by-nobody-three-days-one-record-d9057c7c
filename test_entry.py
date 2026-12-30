"""Local checks: record verbatim, within gate, stamps present."""

import subprocess
import sys

from main import RECORD


def test_record_gate_and_stamps():
    assert 1 <= len(RECORD) <= 1000
    assert RECORD.strip()
    assert "74 out of 100" in RECORD
    assert "91 out of 100" in RECORD
    assert "Home From The Hole" in RECORD


def test_program_writes_entry_verbatim():
    out = subprocess.run(
        [sys.executable, "main.py"], capture_output=True, text=True, check=True
    )
    assert out.stdout.rstrip("\n") == RECORD
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == RECORD


if __name__ == "__main__":
    test_record_gate_and_stamps()
    test_program_writes_entry_verbatim()
    print("ok", len(RECORD))
