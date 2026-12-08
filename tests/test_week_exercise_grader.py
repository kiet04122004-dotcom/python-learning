"""Tests for the local Week 03/04 exercise scorer and its JSON test banks."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import grade_week_exercises as grader  # noqa: E402


@pytest.mark.parametrize("week", ["03", "04"])
def test_week_rubric_and_test_bank_match(week: str) -> None:
    _, rubric, cases = grader.load_assessment(week)
    total = sum(
        float(criterion["points"])
        for task in rubric["tasks"]
        for criterion in task["criteria"]
    )
    assert total == 10
    expected = {"03": (11, 29), "04": (13, 14)}[week]
    assert sum(len(task["criteria"]) for task in rubric["tasks"]) == expected[0]
    assert len(cases) == expected[1]


def test_case_runner_accepts_vietnamese_output_on_windows(tmp_path: Path) -> None:
    exercises = tmp_path / "exercises"
    exercises.mkdir()
    (exercises / "sample.py").write_text(
        "value = input()\nprint(f'Kết quả: {value}')\n",
        encoding="utf-8",
    )
    result = grader.run_case(
        exercises,
        {
            "file": "sample.py",
            "stdin": "học Python\n",
            "contains": ["Kết quả: học Python"],
        },
    )
    assert result["passed"], result["reason"]


def test_ast_rules_require_the_concepts_taught_in_week_04() -> None:
    reverse = grader.ast.parse("print(text[::-1])")
    forward = grader.ast.parse("print(text[::1])")
    assert grader.ast_has_requirement(reverse, "reverse_slice")
    assert not grader.ast_has_requirement(forward, "reverse_slice")


def test_fizz_check_does_not_accept_fizzbuzz_as_fizz(tmp_path: Path) -> None:
    exercises = tmp_path / "exercises"
    exercises.mkdir()
    (exercises / "sample.py").write_text(
        "print('Nhập số: ', end='')\nprint('FizzBuzz')\n",
        encoding="utf-8",
    )
    result = grader.run_case(
        exercises,
        {
            "file": "sample.py",
            "stdin": "",
            "regex": [r"(?m)^.*\bFizz\s*$"],
        },
    )
    assert not result["passed"]


def test_audit_rejects_rubric_case_mismatch() -> None:
    rubric = {
        "schema_version": "1.0",
        "week": "W03",
        "total_points": 1,
        "tasks": [{
            "file": "sample.py",
            "criteria": [{"id": "W03.ONE", "points": 1, "cases": ["missing"]}],
        }],
    }
    with pytest.raises(ValueError, match="Thiếu test case"):
        grader.audit_assessment(rubric, {})


def test_audit_mode_checks_both_banks_without_running_exercises(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def forbid_grading(_week: str) -> dict:
        raise AssertionError("--audit-tests must not run exercise files")

    monkeypatch.setattr(grader, "grade_week", forbid_grading)
    assert grader.main(["--week", "all", "--audit-tests"]) == 0
    summary = json.loads(capsys.readouterr().out)
    assert [item["week"] for item in summary] == ["W03", "W04"]
    assert [item["case_count"] for item in summary] == [29, 14]
    assert all(item["executes_exercises"] is False for item in summary)


def test_cli_calculates_partial_points_and_writes_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(grader, "ROOT", tmp_path)
    week_dir = tmp_path / "weeks" / "week-03-conditionals"
    exercises = week_dir / "exercises"
    assessment = week_dir / "assessment"
    tests = assessment / "tests"
    exercises.mkdir(parents=True)
    tests.mkdir(parents=True)
    (exercises / "sample.py").write_text("print('OK')\n", encoding="utf-8")
    rubric = {
        "schema_version": "1.0",
        "week": "W03",
        "total_points": 2,
        "tasks": [{
            "file": "sample.py",
            "title": "Sample task",
            "criteria": [{
                "id": "W03.ONE",
                "title": "One of two cases passes",
                "points": 2,
                "cases": ["case-ok", "case-missing"],
            }],
        }],
    }
    cases = {"cases": [
        {"id": "case-ok", "file": "sample.py", "stdin": "", "contains": ["OK"]},
        {"id": "case-missing", "file": "sample.py", "stdin": "", "contains": ["MISSING"]},
    ]}
    cases["schema_version"] = "1.0"
    cases["week"] = "W03"
    (assessment / "exercises-rubric.json").write_text(
        json.dumps(rubric), encoding="utf-8"
    )
    (tests / "exercise-cases.json").write_text(
        json.dumps(cases), encoding="utf-8"
    )
    output_dir = tmp_path / "reports"

    assert grader.main(["--week", "03", "--output-dir", str(output_dir)]) == 0
    report = json.loads(
        (output_dir / "week03-exercises-result.json").read_text(encoding="utf-8")
    )
    assert report["earned"] == 1
    assert report["maximum"] == 2
