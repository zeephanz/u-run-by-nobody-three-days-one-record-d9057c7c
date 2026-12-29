"""Tests for the day-2 stamped record entry."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


def test_record_within_gate():
    assert 1 <= len(main.RECORD) <= 1000
    assert main.RECORD.strip()


def test_record_carries_both_stamps():
    assert "73 out of 100" in main.RECORD
    assert "86 out of 100, good work" in main.RECORD
    assert main.RECORD.startswith("AltText Atelier, which sells:")


def test_main_writes_entry_file(tmp_path=None):
    output_dir = tempfile.mkdtemp()
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=output_dir)
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
    subprocess.run([sys.executable, "-P", "-s", script], check=True, env=env)
    with open(os.path.join(output_dir, "entry.txt"), encoding="utf-8") as handle:
        assert handle.read() == main.RECORD
