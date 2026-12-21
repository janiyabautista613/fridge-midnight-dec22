# SPDX-License-Identifier: MIT
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import ENTRY  # noqa: E402


def test_within_gate():
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    ENTRY.encode("utf-8")


def test_one_sentence_fridge_voice():
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "midnight" in ENTRY.lower()
    assert "my handle" in ENTRY  # first-person fridge


def test_writes_entry_txt(tmp_path):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(tmp_path))
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True, env=env)
    assert (tmp_path / "entry.txt").read_text(encoding="utf-8") == ENTRY
