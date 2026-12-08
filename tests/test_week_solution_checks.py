"""Integration checks for official Week 02–04 reference solutions."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("week", ["02", "03", "04"])
def test_official_solution_checks(week: str) -> None:
    """Run each week-owned solution checker through the repository test suite."""
    checker = (
        ROOT
        / "weeks"
        / {
            "02": "week-02-variables-types",
            "03": "week-03-conditionals",
            "04": "week-04-strings",
        }[week]
        / "checks"
        / "check_solutions.py"
    )
    result = subprocess.run(
        [sys.executable, str(checker)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert f"Week {week} solution checks: PASS" in result.stdout
