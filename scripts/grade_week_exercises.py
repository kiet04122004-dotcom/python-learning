"""Formative, local grader for the Week 03 and Week 04 exercise files."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEEKS = {
    "03": "week-03-conditionals",
    "04": "week-04-strings",
}
AST_RULES = {
    "if",
    "slice",
    "negative_index",
    "reverse_slice",
    "bool:and",
    "bool:or",
    "fstring",
    "format:2f",
    "format:width",
}


def load_assessment(week: str) -> tuple[Path, dict, dict[str, dict]]:
    week_dir = ROOT / "weeks" / WEEKS[week]
    assessment = week_dir / "assessment"
    rubric = json.loads(
        (assessment / "exercises-rubric.json").read_text(encoding="utf-8")
    )
    bank_data = json.loads(
        (assessment / "tests" / "exercise-cases.json").read_text(encoding="utf-8")
    )
    if rubric.get("schema_version") != "1.0" or rubric.get("week") != f"W{week}":
        raise ValueError(f"Rubric/version không khớp Week {week}")
    if (
        bank_data.get("schema_version") != "1.0"
        or bank_data.get("week") != rubric["week"]
        or not isinstance(bank_data.get("cases"), list)
    ):
        raise ValueError(f"Test bank/version không khớp {rubric['week']}")
    case_list = bank_data["cases"]
    case_ids = [case.get("id") for case in case_list if isinstance(case, dict)]
    if (
        len(case_ids) != len(case_list)
        or any(not isinstance(case_id, str) or not case_id for case_id in case_ids)
        or len(set(case_ids)) != len(case_ids)
    ):
        raise ValueError("Test bank có case thiếu mã hoặc trùng mã")
    cases = {case["id"]: case for case in case_list}
    audit_assessment(rubric, cases)
    return week_dir / "exercises", rubric, cases


def audit_assessment(rubric: dict, cases: dict[str, dict]) -> None:
    """Fail closed if task metadata and the independent test bank drift apart."""
    if rubric.get("schema_version") != "1.0":
        raise ValueError("Schema rubric không được hỗ trợ")
    if rubric.get("week") not in {"W03", "W04"}:
        raise ValueError("Rubric chỉ hỗ trợ Week 03 và Week 04")
    if not isinstance(rubric.get("total_points"), (int, float)):
        raise ValueError("Rubric thiếu total_points hợp lệ")
    case_ids: set[str] = set()
    criterion_ids: set[str] = set()
    task_files: set[str] = set()
    points = 0.0
    tasks = rubric.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("Rubric cần có danh sách tasks")
    for task in tasks:
        filename = task.get("file", "")
        if (
            not isinstance(filename, str)
            or Path(filename).name != filename
            or "\\" in filename
            or not filename.endswith(".py")
            or filename in task_files
        ):
            raise ValueError(f"Tên file bài tập không hợp lệ: {filename!r}")
        task_files.add(filename)
        criteria = task.get("criteria")
        if not isinstance(criteria, list) or not criteria:
            raise ValueError(f"Task {filename} chưa có tiêu chí")
        for criterion in criteria:
            criterion_id = criterion.get("id", "")
            if (
                not isinstance(criterion_id, str)
                or not criterion_id.startswith(f"{rubric['week']}.")
                or criterion_id in criterion_ids
            ):
                raise ValueError(f"Tiêu chí thiếu hoặc trùng mã: {criterion_id!r}")
            criterion_ids.add(criterion_id)
            structure_rules = criterion.get("requires_ast", [])
            if (
                not isinstance(structure_rules, list)
                or any(
                    not isinstance(rule, str)
                    or not (
                        rule in AST_RULES
                        or rule.startswith("call:") and len(rule) > len("call:")
                    )
                    for rule in structure_rules
                )
            ):
                raise ValueError(f"Yêu cầu AST không hợp lệ: {criterion_id}")
            criterion_points = float(criterion.get("points", 0))
            if not math.isfinite(criterion_points) or criterion_points <= 0:
                raise ValueError(f"Điểm tiêu chí không hợp lệ: {criterion_id}")
            points += criterion_points
            linked_cases = criterion.get("cases", [])
            if (
                not isinstance(linked_cases, list)
                or not linked_cases
                or any(not isinstance(case_id, str) for case_id in linked_cases)
                or len(set(linked_cases)) != len(linked_cases)
            ):
                raise ValueError(f"Tiêu chí chưa nối test case: {criterion_id}")
            for case_id in linked_cases:
                if case_id not in cases:
                    raise ValueError(f"Thiếu test case {case_id} của {criterion_id}")
                case = cases[case_id]
                case_ids.add(case_id)
                if case.get("file") != filename:
                    raise ValueError(f"Test case {case_id} trỏ sai file bài tập")
                if not isinstance(case.get("stdin"), str):
                    raise ValueError(f"Test case {case_id} thiếu stdin dạng chuỗi")
                checks = [case.get(key, []) for key in ("contains", "regex", "not_contains")]
                if any(
                    not isinstance(items, list)
                    or any(not isinstance(item, str) or not item for item in items)
                    for items in checks
                ):
                    raise ValueError(f"Test case {case_id} có assertion sai định dạng")
                if not any(checks):
                    raise ValueError(f"Test case {case_id} chưa có điều kiện kiểm tra")
                for pattern in case.get("regex", []):
                    try:
                        re.compile(pattern)
                    except re.error as error:
                        raise ValueError(
                            f"Regex không hợp lệ trong {case_id}: {error}"
                        ) from error
    expected_points = float(rubric.get("total_points", 0))
    if not math.isfinite(expected_points) or expected_points <= 0:
        raise ValueError("Rubric total_points không hợp lệ")
    if abs(points - expected_points) > 1e-8:
        raise ValueError(f"Tổng rubric {points:g} khác {expected_points:g}")
    if case_ids != set(cases):
        raise ValueError("Test bank có case mồ côi hoặc rubric thiếu liên kết")
    case_files = {case.get("file") for case in cases.values()}
    if not case_files <= task_files:
        raise ValueError("Test bank có case trỏ tới file ngoài rubric")


def run_case(exercises: Path, case: dict) -> dict:
    """Run one trusted local exercise with fixed input and a short timeout."""
    filename = case["file"]
    path = exercises / filename
    if path.is_symlink() or not path.is_file():
        return {"passed": False, "reason": f"Không tìm thấy file thường: {filename}"}

    env = {
        key: value
        for key, value in os.environ.items()
        if key in {"PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "LANG", "LC_ALL"}
    }
    env["PYTHONNOUSERSITE"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        with tempfile.TemporaryDirectory(prefix="python-journey-grade-") as workdir:
            result = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", "-B", str(path)],
                input=case.get("stdin", ""),
                cwd=workdir,
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=4,
                check=False,
            )
    except subprocess.TimeoutExpired:
        return {"passed": False, "reason": "Chương trình chạy quá 4 giây"}
    except OSError as error:
        return {"passed": False, "reason": f"Không chạy được file: {error}"}

    if result.returncode != 0:
        detail = result.stderr.strip().splitlines()
        reason = detail[-1] if detail else f"Mã thoát {result.returncode}"
        return {"passed": False, "reason": f"Chương trình lỗi: {reason[:180]}"}

    output = result.stdout
    missing = [item for item in case.get("contains", []) if item not in output]
    bad_regex = [
        pattern for pattern in case.get("regex", [])
        if re.search(pattern, output, flags=re.MULTILINE) is None
    ]
    present = [item for item in case.get("not_contains", []) if item in output]
    reasons = []
    if missing:
        reasons.append("thiếu: " + ", ".join(repr(item) for item in missing))
    if bad_regex:
        reasons.append("không khớp mẫu: " + ", ".join(bad_regex))
    if present:
        reasons.append("không được xuất hiện: " + ", ".join(repr(item) for item in present))
    return {
        "passed": not reasons,
        "reason": "; ".join(reasons) if reasons else "Đúng kết quả mong đợi",
    }


def ast_has_requirement(tree: ast.AST, rule: str) -> bool:
    if rule == "if":
        return any(isinstance(node, ast.If) for node in ast.walk(tree))
    if rule == "slice":
        return any(isinstance(node, ast.Slice) for node in ast.walk(tree))
    if rule == "negative_index":
        return any(
            isinstance(node, ast.Subscript)
            and isinstance(node.slice, ast.UnaryOp)
            and isinstance(node.slice.op, ast.USub)
            for node in ast.walk(tree)
        )
    if rule == "reverse_slice":
        return any(
            isinstance(node, ast.Slice)
            and isinstance(node.step, ast.UnaryOp)
            and isinstance(node.step.op, ast.USub)
            for node in ast.walk(tree)
        )
    if rule == "bool:and":
        return any(isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And) for node in ast.walk(tree))
    if rule == "bool:or":
        return any(isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or) for node in ast.walk(tree))

    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    if rule.startswith("call:"):
        name = rule.removeprefix("call:")
        return any(
            isinstance(call.func, ast.Name) and call.func.id == name
            or isinstance(call.func, ast.Attribute) and call.func.attr == name
            for call in calls
        )
    joined = [node for node in ast.walk(tree) if isinstance(node, ast.JoinedStr)]
    if rule == "fstring":
        return bool(joined)
    if rule in {"format:2f", "format:width"}:
        specs = [
            ast.unparse(value.format_spec)
            for node in joined
            for value in ast.walk(node)
            if isinstance(value, ast.FormattedValue) and value.format_spec is not None
        ]
        if rule == "format:2f":
            return any(".2f" in spec for spec in specs)
        return any("<" in spec or ">" in spec for spec in specs)
    return False


def grade_week(week: str) -> dict:
    exercises, rubric, cases = load_assessment(week)
    assessment_dir = exercises.parent / "assessment"
    rubric_bytes = (assessment_dir / "exercises-rubric.json").read_bytes()
    bank_bytes = (assessment_dir / "tests" / "exercise-cases.json").read_bytes()
    results = {case_id: run_case(exercises, case) for case_id, case in cases.items()}
    trees: dict[str, ast.AST | None] = {}
    for task in rubric["tasks"]:
        source_path = exercises / task["file"]
        try:
            source = source_path.read_text(encoding="utf-8")
            trees[task["file"]] = ast.parse(source)
        except (OSError, SyntaxError, UnicodeError):
            trees[task["file"]] = None
    tasks = []
    total_earned = 0.0
    for task in rubric["tasks"]:
        criteria_results = []
        task_earned = 0.0
        for criterion in task["criteria"]:
            linked = criterion["cases"]
            passed = sum(results[case_id]["passed"] for case_id in linked)
            maximum = float(criterion["points"])
            structure_rules = criterion.get("requires_ast", [])
            tree = trees.get(task["file"])
            structure_missing = (
                list(structure_rules)
                if structure_rules and tree is None
                else [
                    rule for rule in structure_rules
                    if tree is not None and not ast_has_requirement(tree, rule)
                ]
            )
            earned = (
                0.0
                if structure_missing
                else maximum * passed / len(linked)
            )
            task_earned += earned
            criteria_results.append({
                "id": criterion["id"],
                "title": criterion["title"],
                "earned": round(earned, 2),
                "maximum": maximum,
                "passed_cases": passed,
                "total_cases": len(linked),
                "required_structure": structure_rules,
                "missing_structure": structure_missing,
                "case_results": [
                    {"id": case_id, **results[case_id]} for case_id in linked
                ],
            })
        total_earned += task_earned
        tasks.append({
            "file": task["file"],
            "title": task["title"],
            "source_sha256": (
                hashlib.sha256((exercises / task["file"]).read_bytes()).hexdigest()
                if (exercises / task["file"]).is_file()
                and not (exercises / task["file"]).is_symlink()
                else None
            ),
            "earned": round(task_earned, 2),
            "maximum": sum(float(item["points"]) for item in task["criteria"]),
            "criteria": criteria_results,
        })
    return {
        "schema_version": rubric["schema_version"],
        "week": rubric["week"],
        "assessment_type": "formative",
        "rubric_sha256": hashlib.sha256(rubric_bytes).hexdigest(),
        "test_bank_sha256": hashlib.sha256(bank_bytes).hexdigest(),
        "score_label": "Điểm tự luyện — không phải điểm chính thức",
        "earned": round(total_earned, 2),
        "maximum": float(rubric["total_points"]),
        "official_score": None,
        "tasks": tasks,
    }


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(
        description="Tự chấm các bài exercises tuần 03 và 04 bằng rubric/test JSON."
    )
    parser.add_argument("--week", choices=("03", "04", "all"), required=True)
    parser.add_argument(
        "--audit-tests",
        action="store_true",
        help="Kiểm tra rubric và test JSON mà không chạy bài trong exercises/.",
    )
    parser.add_argument("--output-dir", type=Path, default=ROOT / ".learner-output")
    args = parser.parse_args(argv)
    weeks = ("03", "04") if args.week == "all" else (args.week,)
    output_dir = args.output_dir.expanduser().resolve()
    try:
        if args.audit_tests:
            summaries = []
            for week in weeks:
                exercises, rubric, cases = load_assessment(week)
                summaries.append({
                    "week": rubric["week"],
                    "task_count": len(rubric["tasks"]),
                    "exercise_files": [task["file"] for task in rubric["tasks"]],
                    "criteria_count": sum(
                        len(task["criteria"]) for task in rubric["tasks"]
                    ),
                    "case_count": len(cases),
                    "rubric_points": rubric["total_points"],
                    "rubric_sha256": hashlib.sha256(
                        (exercises.parent / "assessment" / "exercises-rubric.json").read_bytes()
                    ).hexdigest(),
                    "test_bank_sha256": hashlib.sha256(
                        (exercises.parent / "assessment" / "tests" / "exercise-cases.json").read_bytes()
                    ).hexdigest(),
                    "executes_exercises": False,
                    "exercise_directory": str(exercises),
                })
            print(json.dumps(summaries, ensure_ascii=False, indent=2))
            return 0
        output_dir.mkdir(parents=True, exist_ok=True)
        for week in weeks:
            report = grade_week(week)
            report_path = output_dir / f"week{week}-exercises-result.json"
            report_path.write_text(
                json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            print(f"=== WEEK {week} · EXERCISES ===")
            for task in report["tasks"]:
                print(f"{task['title']}: {task['earned']:.2f}/{task['maximum']:.2f}")
                for criterion in task["criteria"]:
                    status = "PASS" if criterion["earned"] == criterion["maximum"] else "RETRY"
                    print(
                        f"  {status} · {criterion['id']}: "
                        f"{criterion['earned']:.2f}/{criterion['maximum']:.2f} "
                        f"({criterion['passed_cases']}/{criterion['total_cases']} tests)"
                    )
                    for case in criterion["case_results"]:
                        if not case["passed"]:
                            print(f"    {case['id']}: {case['reason']}")
                    if criterion["missing_structure"]:
                        print(
                            "    Thiếu cấu trúc yêu cầu: "
                            + ", ".join(criterion["missing_structure"])
                        )
            print(
                f"Điểm tự luyện: {report['earned']:.2f}/{report['maximum']:.2f}"
                f" · Báo cáo JSON: {report_path}"
            )
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
        print(f"Không thể chấm: {error}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
