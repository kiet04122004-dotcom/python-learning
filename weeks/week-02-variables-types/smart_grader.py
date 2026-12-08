#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
SMART GRADER & CODE ADVISOR — TUẦN 02 (VARIABLES & TYPES)
=============================================================================
Công cụ tự chấm điểm thông minh, phân tích tĩnh AST, kiểm thử động,
chỉ ra lỗi sai chi tiết và đề xuất giải pháp chuẩn mực cho sinh viên.

Cách dùng:
    python smart_grader.py                  # Chấm toàn bộ và đưa ra đề xuất
    python smart_grader.py --verbose        # Xem chi tiết từng bước kiểm thử
    python smart_grader.py --html           # Xuất báo cáo chẩn đoán ra file HTML
    python smart_grader.py --file ex01      # Chỉ chấm riêng bài 01
=============================================================================
"""

from __future__ import annotations

import argparse
import ast
import io
import json
import math
import os
import re
import runpy
import subprocess
import sys
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple


# =============================================================================
# MÀU SẮC TERMINAL & BIỂU TƯỢNG (ANSI STYLES)
# =============================================================================
class Color:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Màu cơ bản
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

    # Nền
    BG_DARK = "\033[40m"
    BG_GREEN = "\033[42m"
    BG_RED = "\033[41m"


# =============================================================================
# DATA STRUCTURES CHO PHÂN TÍCH & ĐỀ XUẤT
# =============================================================================
@dataclass
class Issue:
    level: str              # 'ERROR', 'WARNING', 'STYLE'
    title: str              # Tiêu đề ngắn gọn
    detail: str             # Giải thích nguyên nhân vì sao sai
    suggestion: str         # Đề xuất cách sửa cụ thể
    sample_code: str = ""   # Code mẫu gợi ý


@dataclass
class TodoResult:
    todo_num: int
    title: str
    max_score: float
    score: float = 0.0
    passed: bool = False
    issues: List[Issue] = field(default_factory=list)
    observations: str = ""


@dataclass
class FileReport:
    filename: str
    filepath: Path
    total_score: float = 0.0
    max_score: float = 0.0
    todos: List[TodoResult] = field(default_factory=list)
    syntax_error: Optional[str] = None


# =============================================================================
# HELPER PARSERS & CODE RUNNERS
# =============================================================================
def find_exercise_dir() -> Path:
    """Tự động tìm kiếm thư mục exercises dù chạy từ bất kỳ đâu."""
    current = Path(__file__).resolve().parent
    candidates = [
        current / "exercises",
        current / "weeks" / "week-02-variables-types" / "exercises",
        current.parent / "exercises",
        current.parents[1] / "weeks" / "week-02-variables-types" / "exercises" if len(current.parents) > 1 else None,
        Path("d:/tuan2/python-journey/weeks/week-02-variables-types/exercises")
    ]
    for cand in candidates:
        if cand and cand.is_dir() and (cand / "ex01_variables.py").exists():
            return cand
    raise FileNotFoundError("Không tìm thấy thư mục 'exercises/'. Hãy kiểm tra lại cấu trúc dự án.")


def split_todos(source: str) -> Dict[int, str]:
    """Tách mã nguồn theo từng TODO comment."""
    sections: Dict[int, List[str]] = {}
    current_index: Optional[int] = None
    pattern = re.compile(r"^\s*#\s*TODO\s+([0-9]+)\b")

    for line in source.splitlines():
        match = pattern.match(line)
        if match:
            current_index = int(match.group(1))
            sections[current_index] = []
        elif current_index is not None:
            sections[current_index].append(line)

    return {idx: "\n".join(lines) + "\n" for idx, lines in sections.items()}


def safe_run_code(code: str, mock_stdin: str = "", timeout: float = 3.0) -> Tuple[bool, str, Dict[str, Any], Optional[str]]:
    """Chạy an toàn một đoạn code với stdin giả lập."""
    prior_stdin = sys.stdin
    buffer_out = io.StringIO()
    namespace: Dict[str, Any] = {}
    error_msg: Optional[str] = None
    ok = False

    try:
        sys.stdin = io.StringIO(mock_stdin)
        with redirect_stdout(buffer_out), redirect_stderr(buffer_out):
            compiled = compile(code, "<learner_code>", "exec")
            exec(compiled, namespace)
        ok = True
    except UnicodeEncodeError as uerr:
        error_msg = f"UnicodeEncodeError: Lỗi mã hóa ký tự Unicode trên Windows console: {uerr}"
    except ZeroDivisionError:
        error_msg = "ZeroDivisionError: Lỗi chia cho 0!"
    except ValueError as verr:
        error_msg = f"ValueError: Lỗi ép kiểu dữ liệu: {verr}"
    except Exception as exc:
        error_msg = f"{type(exc).__name__}: {exc}"
    finally:
        sys.stdin = prior_stdin

    return ok, buffer_out.getvalue(), namespace, error_msg


# =============================================================================
# CHẨN ĐOÁN CHI TIẾT BÀI 01: ex01_variables.py
# =============================================================================
def diagnose_ex01(filepath: Path) -> FileReport:
    report = FileReport(filename=filepath.name, filepath=filepath, max_score=3.0)
    source = filepath.read_text(encoding="utf-8", errors="replace")

    try:
        full_tree = ast.parse(source)
    except SyntaxError as syn:
        report.syntax_error = f"Lỗi cú pháp tại dòng {syn.lineno}: {syn.msg}"
        return report

    todos = split_todos(source)

    # -------------------------------------------------------------------------
    # TODO 1: 4 Biến thông tin cá nhân & type() (1.0đ)
    # -------------------------------------------------------------------------
    t1 = TodoResult(todo_num=1, title="Tạo 4 biến cá nhân & dùng type()", max_score=1.0)
    code_t1 = todos.get(1, "")

    if not code_t1.strip():
        t1.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 1",
            detail="Bạn chưa viết mã để khai báo 4 biến thông tin cá nhân.",
            suggestion="Khai báo: ten (str), tuoi (int), diem_tb (float), dang_hoc (bool) và in bằng type().",
            sample_code='ten = "Mai Tuan Kiet"\ntuoi = 20\ndiem_tb = 8.5\ndang_hoc = True\nprint(ten, type(ten))\nprint(tuoi, type(tuoi))\nprint(diem_tb, type(diem_tb))\nprint(dang_hoc, type(dang_hoc))'
        ))
    else:
        ok, stdout, vars_dict, err = safe_run_code(code_t1)
        expected_types = {"ten": str, "tuoi": int, "diem_tb": float, "dang_hoc": bool}

        # Kiểm tra biến
        missing_vars = [v for v in expected_types if v not in vars_dict]
        wrong_types = [v for v in expected_types if v in vars_dict and not isinstance(vars_dict[v], expected_types[v])]

        if missing_vars:
            t1.issues.append(Issue(
                level="ERROR",
                title="Thiếu biến yêu cầu",
                detail=f"Thiếu các biến: {', '.join(missing_vars)}.",
                suggestion="Hãy đặt đúng tên các biến: ten, tuoi, diem_tb, dang_hoc.",
                sample_code='ten = "Mai Tuan Kiet"\ntuoi = 20\ndiem_tb = 8.5\ndang_hoc = True'
            ))

        if wrong_types:
            for v in wrong_types:
                act = type(vars_dict[v]).__name__
                exp = expected_types[v].__name__
                t1.issues.append(Issue(
                    level="ERROR",
                    title=f"Biến '{v}' sai kiểu dữ liệu",
                    detail=f"Biến '{v}' có kiểu '{act}', nhưng đề bài yêu cầu kiểu '{exp}'.",
                    suggestion=f"Hãy gán '{v}' bằng một giá trị kiểu {exp}.",
                    sample_code=f'{v} = 8.5  # float thay vì int' if exp == "float" else f'{v} = True  # bool'
                ))

        # Kiểm tra gọi type()
        type_calls = [node for node in ast.walk(ast.parse(code_t1)) if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'type']
        if len(type_calls) < 4:
            t1.issues.append(Issue(
                level="WARNING",
                title="Chưa dùng type() cho cả 4 biến",
                detail=f"Bạn mới chỉ gọi type() {len(type_calls)}/4 lần.",
                suggestion="Hãy dùng print(type(bien)) cho cả 4 biến để quan sát kiểu dữ liệu theo yêu cầu đề bài.",
                sample_code='print(ten, type(ten))\nprint(tuoi, type(tuoi))\nprint(diem_tb, type(diem_tb))\nprint(dang_hoc, type(dang_hoc))'
            ))

        if not t1.issues:
            t1.score = 1.0
            t1.passed = True
        else:
            t1.score = max(0.0, 1.0 - len(t1.issues) * 0.35)

    report.todos.append(t1)

    # -------------------------------------------------------------------------
    # TODO 2: Hoán đổi 2 biến không dùng biến tạm (1.0đ)
    # -------------------------------------------------------------------------
    t2 = TodoResult(todo_num=2, title="Hoán đổi a=10, b=20 không biến tạm", max_score=1.0)
    code_t2 = todos.get(2, "")

    if not code_t2.strip():
        t2.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 2",
            detail="Chưa có mã hoán đổi giá trị a và b.",
            suggestion="Khởi tạo a = 10, b = 20 rồi hoán đổi bằng cú pháp a, b = b, a.",
            sample_code='a = 10\nb = 20\na, b = b, a\nprint(f"a = {a}, b = {b}")'
        ))
    else:
        # Kiểm tra xem có dùng biến tạm không
        temp_vars = re.findall(r"\b(temp|tam|tmp|c|tg)\b", code_t2, re.IGNORECASE)
        has_tuple_swap = re.search(r"a\s*,\s*b\s*=\s*b\s*,\s*a", code_t2) is not None

        ok, stdout, vars_dict, err = safe_run_code(code_t2)

        if temp_vars and not has_tuple_swap:
            t2.issues.append(Issue(
                level="ERROR",
                title="Đang dùng biến tạm để hoán đổi",
                detail=f"Phát hiện biến tạm ({', '.join(set(temp_vars))}). Đề bài yêu cầu KHÔNG dùng biến tạm.",
                suggestion="Python hỗ trợ cơ chế tuple unpacking cực mạnh mẽ. Hãy dùng trực tiếp: a, b = b, a.",
                sample_code='a = 10\nb = 20\na, b = b, a  # Không cần temp'
            ))

        if not has_tuple_swap:
            t2.issues.append(Issue(
                level="WARNING",
                title="Chưa áp dụng tuple unpacking 'a, b = b, a'",
                detail="Cú pháp hoán đổi chưa chuẩn phong cách Pythonic.",
                suggestion="Sử dụng cú pháp 'a, b = b, a'.",
                sample_code='a, b = b, a'
            ))

        if vars_dict.get('a') != 20 or vars_dict.get('b') != 10:
            t2.issues.append(Issue(
                level="ERROR",
                title="Giá trị sau hoán đổi không chính xác",
                detail=f"Giá trị thực tế: a = {vars_dict.get('a')}, b = {vars_dict.get('b')}. Yêu cầu: a = 20, b = 10.",
                suggestion="Khởi tạo ban đầu a=10, b=20 rồi tráo bằng a, b = b, a.",
                sample_code='a = 10\nb = 20\na, b = b, a'
            ))

        if not t2.issues:
            t2.score = 1.0
            t2.passed = True
        else:
            t2.score = max(0.0, 1.0 - len(t2.issues) * 0.4)

    report.todos.append(t2)

    # -------------------------------------------------------------------------
    # TODO 3: Augmented assignment qua 4 bước (1.0đ)
    # -------------------------------------------------------------------------
    t3 = TodoResult(todo_num=3, title="Augmented assignment (+=, -=, *=, //=) trên x", max_score=1.0)
    code_t3 = todos.get(3, "")

    if not code_t3.strip():
        t3.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 3",
            detail="Chưa có mã biến đổi augmented assignment trên biến x.",
            suggestion="Khởi tạo x = 100, sau đó dùng +=, -=, *=, //= và in x sau mỗi bước.",
            sample_code='x = 100\nx += 50\nprint(x)\nx -= 30\nprint(x)\nx *= 2\nprint(x)\nx //= 3\nprint(x)'
        ))
    else:
        tree3 = ast.parse(code_t3)
        ops = [type(n.op) for n in ast.walk(tree3) if isinstance(n, ast.AugAssign) and getattr(n.target, 'id', '') == 'x']

        required_ops = {ast.Add: "+=", ast.Sub: "-=", ast.Mult: "*=", ast.FloorDiv: "//="}
        missing_ops = [sym for op_cls, sym in required_ops.items() if op_cls not in ops]

        # Kiểm tra xem sinh viên có tạo biến mới (x_cong, x_tru) thay vì cập nhật x
        wrong_vars = [n.target.id for n in ast.walk(tree3) if isinstance(n, ast.AugAssign) and getattr(n.target, 'id', '') != 'x']

        if wrong_vars:
            t3.issues.append(Issue(
                level="ERROR",
                title="Đặt tên biến phụ thay vì cập nhật trực tiếp biến x",
                detail=f"Bạn đang áp dụng phép toán lên biến: {', '.join(set(wrong_vars))}. Đề bài yêu cầu cập nhật liên tục trên một biến duy nhất 'x'.",
                suggestion="Hãy dùng trực tiếp: x += 50, x -= 30, x *= 2, x //= 3 trên biến x ban đầu.",
                sample_code='x = 100\nx += 50  # x thành 150\nx -= 30  # x thành 120\nx *= 2   # x thành 240\nx //= 3  # x thành 80'
            ))

        if missing_ops:
            t3.issues.append(Issue(
                level="ERROR",
                title=f"Thiếu các toán tử gán tăng cường: {', '.join(missing_ops)}",
                detail="Đề bài yêu cầu dùng đủ cả 4 phép: +=, -=, *= và //= (chia lấy nguyên).",
                suggestion="Đảm bảo có đủ 4 phép gán tăng cường theo thứ tự.",
                sample_code='x += 50\nx -= 30\nx *= 2\nx //= 3'
            ))

        # Đếm số lần print có chứa biến x (hỗ trợ cả print(x) và print(f"...{x}..."))
        def prints_x(node: ast.AST) -> bool:
            if not (isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'print'):
                return False
            return any(isinstance(sub, ast.Name) and sub.id == 'x' for sub in ast.walk(node))

        print_x_count = sum(1 for n in ast.walk(tree3) if prints_x(n))
        if print_x_count < 4:
            t3.issues.append(Issue(
                level="WARNING",
                title="Chưa in x sau mỗi bước biến đổi",
                detail=f"Mới in {print_x_count}/4 lần. Đề bài yêu cầu in ra x sau MỖI bước.",
                suggestion="Thêm lệnh print(x) sau từng phép toán +=, -=, *=, //=.",
                sample_code='x += 50\nprint(x)\nx -= 30\nprint(x)\nx *= 2\nprint(x)\nx //= 3\nprint(x)'
            ))

        if not t3.issues:
            t3.score = 1.0
            t3.passed = True
        else:
            t3.score = max(0.0, 1.0 - len(t3.issues) * 0.35)

    report.todos.append(t3)
    report.total_score = sum(t.score for t in report.todos)
    return report


# =============================================================
# CHẨN ĐOÁN CHI TIẾT BÀI 02: ex02_type_conversion.py
# =============================================================
def diagnose_ex02(filepath: Path) -> FileReport:
    report = FileReport(filename=filepath.name, filepath=filepath, max_score=3.5)
    source = filepath.read_text(encoding="utf-8", errors="replace")

    try:
        full_tree = ast.parse(source)
    except SyntaxError as syn:
        report.syntax_error = f"Lỗi cú pháp tại dòng {syn.lineno}: {syn.msg}"
        return report

    todos = split_todos(source)

    # -------------------------------------------------------------------------
    # TODO 1: Chuỗi "42" sang int + 8 (0.75đ)
    # -------------------------------------------------------------------------
    t1 = TodoResult(todo_num=1, title="int('42') cộng 8 ra 50", max_score=0.75)
    code_t1 = todos.get(1, "")

    if not code_t1.strip():
        t1.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 1",
            detail="Chưa có mã chuyển đổi so_text = '42' sang số nguyên và cộng thêm 8.",
            suggestion="Dùng int(so_text) + 8 rồi in kết quả 50.",
            sample_code='so_text = "42"\nket_qua = int(so_text) + 8\nprint(ket_qua)'
        ))
    else:
        ok, stdout, vars_dict, err = safe_run_code(code_t1)
        if "50" not in stdout:
            t1.issues.append(Issue(
                level="ERROR",
                title="Kết quả in ra không chứa 50",
                detail=f"Output thực tế: '{stdout.strip()}'. Yêu cầu: in ra kết quả 50.",
                suggestion="Hãy gọi int(so_text) để chuyển từ chuỗi sang số rồi cộng 8.",
                sample_code='so_text = "42"\nprint(int(so_text) + 8)'
            ))
        if not re.search(r"int\(\s*so_text\s*\)", code_t1):
            t1.issues.append(Issue(
                level="WARNING",
                title="Chưa gọi trực tiếp hàm int(so_text)",
                detail="Đề bài yêu cầu thành thạo hàm int() để chuyển đổi kiểu chuỗi.",
                suggestion="Sử dụng hàm int(so_text) thay vì hardcode số 42.",
                sample_code='ket_qua = int(so_text) + 8'
            ))

        if not t1.issues:
            t1.score = 0.75
            t1.passed = True
        else:
            t1.score = max(0.0, 0.75 - len(t1.issues) * 0.3)

    report.todos.append(t1)

    # -------------------------------------------------------------------------
    # TODO 2: Cắt phần nguyên int(pi) (0.75đ)
    # -------------------------------------------------------------------------
    t2 = TodoResult(todo_num=2, title="int(pi) cắt phần thập phân ra 3", max_score=0.75)
    code_t2 = todos.get(2, "")

    if not code_t2.strip():
        t2.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 2",
            detail="Chưa có mã ép kiểu pi = 3.14159 sang int.",
            suggestion="Gọi int(pi) và in ra số 3.",
            sample_code='pi = 3.14159\nprint(int(pi))'
        ))
    else:
        ok, stdout, vars_dict, err = safe_run_code(code_t2)
        if "round(" in code_t2:
            t2.issues.append(Issue(
                level="ERROR",
                title="Dùng nhầm hàm round() thay vì int()",
                detail="Hàm round() là làm tròn số học, trong khi int() là cắt bỏ phần thập phân.",
                suggestion="Hãy dùng hàm int(pi) theo đúng mục tiêu bài học về ép kiểu số học.",
                sample_code='pi = 3.14159\nprint(int(pi))  # Ra 3'
            ))
        if "3" not in stdout.split():
            t2.issues.append(Issue(
                level="ERROR",
                title="Kết quả in ra không phải là 3",
                detail=f"Output thực tế: '{stdout.strip()}'. Yêu cầu: in ra số 3.",
                suggestion="Dùng print(int(pi)).",
                sample_code='print(int(pi))'
            ))

        if not t2.issues:
            t2.score = 0.75
            t2.passed = True
        else:
            t2.score = max(0.0, 0.75 - len(t2.issues) * 0.3)

    report.todos.append(t2)

    # -------------------------------------------------------------------------
    # TODO 3: Kiểm tra 6 giá trị bool() (0.75đ)
    # -------------------------------------------------------------------------
    t3 = TodoResult(todo_num=3, title="Kiểm tra 6 giá trị chân trị bool()", max_score=0.75)
    code_t3 = todos.get(3, "")

    if not code_t3.strip():
        t3.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 3",
            detail="Chưa có mã in bool() của 6 giá trị đề bài.",
            suggestion="In bool(0), bool(1), bool(''), bool('hello'), bool([]), bool([1,2]).",
            sample_code='print(bool(0))\nprint(bool(1))\nprint(bool(""))\nprint(bool("hello"))\nprint(bool([]))\nprint(bool([1, 2]))'
        ))
    else:
        ok, stdout, vars_dict, err = safe_run_code(code_t3)
        bool_results = re.findall(r"\b(True|False)\b", stdout)
        expected_bools = ["False", "True", "False", "True", "False", "True"]

        if bool_results != expected_bools:
            t3.issues.append(Issue(
                level="ERROR",
                title="Thứ tự hoặc kết quả bool() không khớp",
                detail=f"Kết quả in được: {bool_results}. Yêu cầu đúng thứ tự: {expected_bools}.",
                suggestion="In đúng thứ tự 6 giá trị: 0 (False), 1 (True), '' (False), 'hello' (True), [] (False), [1,2] (True).",
                sample_code='print(bool(0))\nprint(bool(1))\nprint(bool(""))\nprint(bool("hello"))\nprint(bool([]))\nprint(bool([1, 2]))'
            ))

        if not t3.issues:
            t3.score = 0.75
            t3.passed = True
        else:
            t3.score = max(0.0, 0.75 - len(t3.issues) * 0.3)

    report.todos.append(t3)

    # -------------------------------------------------------------------------
    # TODO 4: Tính chỉ số BMI từ input (1.25đ)
    # -------------------------------------------------------------------------
    t4 = TodoResult(todo_num=4, title="Tính chỉ số BMI từ input (1 chữ số thập phân)", max_score=1.25)
    code_t4 = todos.get(4, "")

    if not code_t4.strip():
        t4.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 4",
            detail="Chưa có mã nhập chiều cao, cân nặng và tính BMI.",
            suggestion="Nhập chieu_cao (m), can_nang (kg), tính BMI = can_nang / (chieu_cao ** 2), in f'{bmi:.1f}'.",
            sample_code='chieu_cao = float(input("Chieu cao (m): "))\ncan_nang = float(input("Can nang (kg): "))\nbmi = can_nang / (chieu_cao ** 2)\nprint(f"BMI: {bmi:.1f}")'
        ))
    else:
        # Kiểm tra chạy với bộ test mẫu: 1.75m, 70kg -> 22.9
        test_in = "1.75\n70\n"
        ok, stdout, vars_dict, err = safe_run_code(code_t4, test_in)

        if not ok and err and "UnicodeEncodeError" in err:
            t4.issues.append(Issue(
                level="ERROR",
                title="Lỗi UnicodeEncodeError trong input() prompt",
                detail="Prompt tiếng Việt có dấu ('Chiều cao', 'Cân nặng') gây crash trên Windows console cp1252 khi chấm tự động.",
                suggestion="Dùng tiếng Việt không dấu trong prompt input (vd: input('Chieu cao (m): ')).",
                sample_code='chieu_cao = float(input("Chieu cao (m): "))\ncan_nang = float(input("Can nang (kg): "))'
            ))
        elif not ok and err:
            t4.issues.append(Issue(
                level="ERROR",
                title="Lỗi khi thực thi mã BMI",
                detail=f"Lỗi: {err}",
                suggestion="Đảm bảo ép kiểu float() cho cả chiều cao và cân nặng trước khi tính toán.",
                sample_code='chieu_cao = float(input("Chieu cao (m): "))\ncan_nang = float(input("Can nang (kg): "))'
            ))
        else:
            if "22.9" not in stdout:
                t4.issues.append(Issue(
                    level="ERROR",
                    title="Công thức hoặc định dạng BMI chưa đúng",
                    detail=f"Với input cao 1.75m và nặng 70kg, mong đợi BMI = 22.9. Output thực tế: '{stdout.strip()}'.",
                    suggestion="Công thức chuẩn: bmi = can_nang / (chieu_cao ** 2). Định dạng in: f'BMI: {bmi:.1f}'.",
                    sample_code='bmi = can_nang / (chieu_cao ** 2)\nprint(f"BMI: {bmi:.1f}")'
                ))

        if not t4.issues:
            t4.score = 1.25
            t4.passed = True
        else:
            t4.score = max(0.0, 1.25 - len(t4.issues) * 0.5)

    report.todos.append(t4)
    report.total_score = sum(t.score for t in report.todos)
    return report


# =============================================================
# CHẨN ĐOÁN CHI TIẾT BÀI 03: ex03_input_calc.py
# =============================================================
def diagnose_ex03(filepath: Path) -> FileReport:
    report = FileReport(filename=filepath.name, filepath=filepath, max_score=3.5)
    source = filepath.read_text(encoding="utf-8", errors="replace")

    try:
        full_tree = ast.parse(source)
    except SyntaxError as syn:
        report.syntax_error = f"Lỗi cú pháp tại dòng {syn.lineno}: {syn.msg}"
        return report

    todos = split_todos(source)

    # -------------------------------------------------------------------------
    # TODO 1: 4 phép tính (+, -, *, /) (1.50đ)
    # -------------------------------------------------------------------------
    t1 = TodoResult(todo_num=1, title="Nhập 2 số, in tổng/hiệu/tích/thương", max_score=1.50)
    code_t1 = todos.get(1, "")

    if not code_t1.strip():
        t1.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 1",
            detail="Chưa có mã nhập 2 số và tính 4 phép toán cơ bản.",
            suggestion="Dùng float(input()) nhập 2 số, sau đó in tổng (+), hiệu (-), tích (*), thương (/).",
            sample_code='so1 = float(input("So 1: "))\nso2 = float(input("So 2: "))\nprint(f"Tong: {so1 + so2}")\nprint(f"Hieu: {so1 - so2}")\nprint(f"Tich: {so1 * so2}")\nprint(f"Thuong: {so1 / so2}")'
        ))
    else:
        # Test input 8 và 2 -> 10, 6, 16, 4
        test_in = "8\n2\n"
        ok, stdout, vars_dict, err = safe_run_code(code_t1, test_in)

        if not ok and err and "UnicodeEncodeError" in err:
            t1.issues.append(Issue(
                level="ERROR",
                title="Lỗi UnicodeEncodeError trong input() prompt",
                detail="Prompt có dấu tiếng Việt gây lỗi mã hóa trên Windows console.",
                suggestion="Chuyển prompt input sang không dấu: input('So thu nhat: ').",
                sample_code='so1 = float(input("So thu nhat: "))\nso2 = float(input("So thu hai: "))'
            ))
        elif not ok and err:
            t1.issues.append(Issue(
                level="ERROR",
                title="Lỗi thực thi 4 phép toán",
                detail=f"Lỗi: {err}",
                suggestion="Nhập 2 số với float(input()) và in kết quả từng phép tính.",
                sample_code='so1 = float(input("So 1: "))\nso2 = float(input("So 2: "))'
            ))
        else:
            nums = re.findall(r"[-+]?\d+(?:\.\d+)?", stdout)
            nums_float = [float(n) for n in nums]
            expected = [10.0, 6.0, 16.0, 4.0]
            missing = [e for e in expected if not any(math.isclose(e, a, abs_tol=0.01) for a in nums_float)]

            if missing:
                t1.issues.append(Issue(
                    level="ERROR",
                    title="Thiếu kết quả của một trong 4 phép tính",
                    detail=f"Với input 8 và 2, mong đợi đủ các số 10, 6, 16, 4. Thiếu: {missing}.",
                    suggestion="Đảm bảo in đủ cả 4 phép: so1 + so2, so1 - so2, so1 * so2, so1 / so2.",
                    sample_code='print(f"Tong: {so1 + so2}")\nprint(f"Hieu: {so1 - so2}")\nprint(f"Tich: {so1 * so2}")\nprint(f"Thuong: {so1 / so2}")'
                ))

        if not t1.issues:
            t1.score = 1.50
            t1.passed = True
        else:
            t1.score = max(0.0, 1.50 - len(t1.issues) * 0.5)

    report.todos.append(t1)

    # -------------------------------------------------------------------------
    # TODO 2: Diện tích & Chu vi hình tròn (1.00đ)
    # -------------------------------------------------------------------------
    t2 = TodoResult(todo_num=2, title="Diện tích (πr²) & Chu vi (2πr) với pi=3.14159", max_score=1.00)
    code_t2 = todos.get(2, "")

    if not code_t2.strip():
        t2.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 2",
            detail="Chưa có mã nhập bán kính và tính diện tích, chu vi hình tròn.",
            suggestion="Dùng pi = 3.14159, nhập r, tính dien_tich = pi * r**2, chu_vi = 2 * pi * r.",
            sample_code='pi = 3.14159\nr = float(input("Ban kinh: "))\ndien_tich = pi * r ** 2\nchu_vi = 2 * pi * r\nprint(f"Dien tich: {dien_tich}")\nprint(f"Chu vi: {chu_vi}")'
        ))
    else:
        # Test input r = 1 -> Dien tich 3.14159, Chu vi 6.28318
        test_in = "1\n"
        ok, stdout, vars_dict, err = safe_run_code(code_t2, test_in)

        if not ok and err and "UnicodeEncodeError" in err:
            t2.issues.append(Issue(
                level="ERROR",
                title="Lỗi UnicodeEncodeError trong input() prompt",
                detail="Prompt tiếng Việt có dấu gây lỗi trên Windows console.",
                suggestion="Dùng prompt không dấu: input('Ban kinh hinh tron: ').",
                sample_code='r = float(input("Ban kinh hinh tron: "))'
            ))
        else:
            nums = [float(n) for n in re.findall(r"[-+]?\d+(?:\.\d+)?", stdout)]
            has_area = any(math.isclose(3.14159, n, abs_tol=0.02) for n in nums)
            has_peri = any(math.isclose(6.28318, n, abs_tol=0.02) for n in nums)

            if not has_area or not has_peri:
                t2.issues.append(Issue(
                    level="ERROR",
                    title="Công thức diện tích hoặc chu vi chưa đúng",
                    detail=f"Với r = 1, diện tích phải ~3.14 và chu vi ~6.28. Output thực tế: '{stdout.strip()}'.",
                    suggestion="Công thức chuẩn: dien_tich = pi * (r ** 2), chu_vi = 2 * pi * r với pi = 3.14159.",
                    sample_code='pi = 3.14159\nr = float(input("Ban kinh: "))\ndien_tich = pi * r ** 2\nchu_vi = 2 * pi * r\nprint(f"Dien tich: {dien_tich}")\nprint(f"Chu vi: {chu_vi}")'
                ))

        if not t2.issues:
            t2.score = 1.00
            t2.passed = True
        else:
            t2.score = max(0.0, 1.00 - len(t2.issues) * 0.4)

    report.todos.append(t2)

    # -------------------------------------------------------------------------
    # TODO 3: Tính giá sau khi giảm (1.00đ)
    # -------------------------------------------------------------------------
    t3 = TodoResult(todo_num=3, title="Tính giá sau khi giảm chiết khấu %", max_score=1.00)
    code_t3 = todos.get(3, "")

    if not code_t3.strip():
        t3.issues.append(Issue(
            level="ERROR",
            title="Chưa thực hiện TODO 3",
            detail="Chưa có mã nhập giá gốc và % giảm giá.",
            suggestion="Nhập gia_goc và phan_tram, tính gia_sau = gia_goc * (1 - phan_tram / 100).",
            sample_code='gia_goc = float(input("Gia goc: "))\nphan_tram = float(input("Phan tram giam: "))\ngia_sau = gia_goc * (1 - phan_tram / 100)\nprint(f"Gia sau khi giam: {gia_sau}")'
        ))
    else:
        # Test input 500000 và 20 -> 400000
        test_in = "500000\n20\n"
        ok, stdout, vars_dict, err = safe_run_code(code_t3, test_in)

        if not ok and err and "UnicodeEncodeError" in err:
            t3.issues.append(Issue(
                level="ERROR",
                title="Lỗi UnicodeEncodeError trong input() prompt",
                detail="Prompt có dấu tiếng Việt gây crash trên Windows console.",
                suggestion="Chuyển prompt input sang không dấu: input('Gia goc: ').",
                sample_code='gia_goc = float(input("Gia goc: "))\nphan_tram = float(input("Phan tram giam: "))'
            ))
        else:
            nums = [float(n) for n in re.findall(r"[-+]?\d+(?:\.\d+)?", stdout)]
            has_discount = any(math.isclose(400000.0, n, abs_tol=10.0) for n in nums)

            if not has_discount:
                t3.issues.append(Issue(
                    level="ERROR",
                    title="Công thức tính giá giảm chưa chính xác",
                    detail=f"Với giá 500,000 và giảm 20%, giá sau giảm phải là 400,000. Output thực tế: '{stdout.strip()}'.",
                    suggestion="Công thức chuẩn: gia_sau = gia_goc * (1 - phan_tram / 100). Đừng quên chia 100 cho phần trăm!",
                    sample_code='gia_sau = gia_goc * (1 - phan_tram / 100)\nprint(f"Gia sau khi giam: {gia_sau}")'
                ))

        if not t3.issues:
            t3.score = 1.00
            t3.passed = True
        else:
            t3.score = max(0.0, 1.00 - len(t3.issues) * 0.4)

    report.todos.append(t3)
    report.total_score = sum(t.score for t in report.todos)
    return report


# =============================================================================
# XUẤT BÁO CÁO TERMINAL ĐẸP MẮT
# =============================================================================
def print_cli_report(reports: List[FileReport], show_suggestions: bool = True):
    total_score = sum(r.total_score for r in reports)
    max_score = sum(r.max_score for r in reports)

    print()
    print(f"{Color.BG_DARK}{Color.CYAN}{Color.BOLD}======================================================================{Color.RESET}")
    print(f"{Color.BG_DARK}{Color.CYAN}{Color.BOLD}   🎯 SMART CODE GRADER & DIAGNOSTIC ADVISOR — TUẦN 02 (PYTHON)       {Color.RESET}")
    print(f"{Color.BG_DARK}{Color.CYAN}{Color.BOLD}======================================================================{Color.RESET}")
    print()

    for r in reports:
        print(f"{Color.BOLD}{Color.WHITE}📂 File: {Color.CYAN}{r.filename}{Color.RESET} "
              f"[{Color.GREEN if r.total_score == r.max_score else Color.YELLOW}{r.total_score:.2f} / {r.max_score:.2f} điểm{Color.RESET}]")

        if r.syntax_error:
            print(f"  {Color.RED}❌ LỖI CÚ PHÁP NGHIÊM TRỌNG: {r.syntax_error}{Color.RESET}")
            continue

        for todo in r.todos:
            status_icon = f"{Color.GREEN}✔ PASS{Color.RESET}" if todo.passed else f"{Color.RED}✖ RETRY{Color.RESET}"
            print(f"  {status_icon} {Color.BOLD}TODO {todo.todo_num}:{Color.RESET} {todo.title} "
                  f"({todo.score:.2f}/{todo.max_score:.2f}đ)")

            if todo.issues:
                for issue in todo.issues:
                    icon = "❗" if issue.level == "ERROR" else "⚠️"
                    color = Color.RED if issue.level == "ERROR" else Color.YELLOW
                    print(f"     {icon} {color}{Color.BOLD}[{issue.title}]{Color.RESET}")
                    print(f"        {Color.DIM}Nguyên nhân:{Color.RESET} {issue.detail}")

                    if show_suggestions and issue.suggestion:
                        print(f"        {Color.CYAN}💡 Đề xuất sửa:{Color.RESET} {issue.suggestion}")
                        if issue.sample_code:
                            indented_code = "\n          ".join(issue.sample_code.splitlines())
                            print(f"          {Color.DIM}Code mẫu gợi ý:{Color.RESET}\n          {Color.GREEN}{indented_code}{Color.RESET}")
        print()

    # Tổng kết
    print(f"{Color.BOLD}----------------------------------------------------------------------{Color.RESET}")
    score_color = Color.GREEN if total_score >= 9.0 else (Color.YELLOW if total_score >= 7.0 else Color.RED)
    rating = "XUẤT SẮC (ĐẠT CHUẨN)" if total_score >= 9.0 else ("CẦN SỬA LẠI" if total_score < 7.0 else "KHÁ (CẦN TỐI ƯU THÊM)")

    print(f"  {Color.BOLD}TỔNG ĐIỂM TỰ CHẤM: {score_color}{total_score:.2f} / {max_score:.2f} ĐIỂM{Color.RESET} — {Color.BOLD}{rating}{Color.RESET}")
    print(f"{Color.BOLD}----------------------------------------------------------------------{Color.RESET}")
    print()


# =============================================================================
# XUẤT BÁO CÁO HTML HIỆN ĐẠI
# =============================================================================
def export_html_report(reports: List[FileReport], out_path: Path):
    total_score = sum(r.total_score for r in reports)
    max_score = sum(r.max_score for r in reports)

    html = f"""<!DOCTYPE html>
<html lang="vi" class="dark">
<head>
  <meta charset="UTF-8">
  <title>Báo Cáo Tự Chấm & Chẩn Đoán Lỗi Tuần 02</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
  <style>
    body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    pre, code {{ font-family: 'Fira Code', monospace; }}
  </style>
</head>
<body class="bg-[#070b14] text-slate-200 min-h-screen p-6 sm:p-10">
  <div class="max-w-4xl mx-auto space-y-6">
    <div class="p-6 rounded-2xl bg-[#0d1322] border border-slate-800 flex items-center justify-between">
      <div>
        <span class="text-xs font-mono px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 font-bold">Week 02 Audit</span>
        <h1 class="text-xl sm:text-2xl font-bold text-white mt-1">Báo Cáo Tự Chấm & Chẩn Đoán Lỗi Code</h1>
        <p class="text-xs text-slate-400 mt-1">Phân tích cú pháp AST, kiểm thử động và đề xuất giải pháp cho Tuần 02.</p>
      </div>
      <div class="text-right">
        <div class="text-3xl font-black font-mono text-emerald-400">{total_score:.2f} / {max_score:.2f}</div>
        <div class="text-[11px] text-slate-400 font-semibold uppercase">Điểm Tự Luyện</div>
      </div>
    </div>
"""

    for r in reports:
        html += f"""
    <div class="p-6 rounded-2xl bg-[#0d1322] border border-slate-800 space-y-4">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <h2 class="text-base font-bold text-white font-mono">{r.filename}</h2>
        <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-400">{r.total_score:.2f} / {r.max_score:.2f}đ</span>
      </div>
"""
        for t in r.todos:
            badge_color = "bg-emerald-500/20 text-emerald-400" if t.passed else "bg-red-500/20 text-red-400"
            status_text = "PASS" if t.passed else "RETRY"

            html += f"""
      <div class="p-4 rounded-xl bg-[#070b14] border border-slate-800/80 space-y-2">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold text-slate-200">TODO {t.todo_num}: {t.title}</span>
          <span class="text-[10px] font-mono font-bold px-2 py-0.5 rounded {badge_color}">{status_text} ({t.score:.2f}/{t.max_score:.2f}đ)</span>
        </div>
"""
            for iss in t.issues:
                iss_color = "border-red-500/30 bg-red-950/20 text-red-300" if iss.level == "ERROR" else "border-yellow-500/30 bg-yellow-950/20 text-yellow-300"
                html += f"""
        <div class="p-3 rounded-lg border {iss_color} text-xs space-y-1">
          <div class="font-bold flex items-center gap-1.5">❗ {iss.title}</div>
          <div class="text-slate-400 text-[11px]">{iss.detail}</div>
          <div class="text-cyan-300 text-[11px] pt-1"><strong>💡 Đề xuất:</strong> {iss.suggestion}</div>
"""
                if iss.sample_code:
                    html += f"""
          <pre class="p-2 rounded bg-[#050811] text-emerald-400 text-[11px] mt-1 overflow-x-auto"><code>{iss.sample_code}</code></pre>
"""
                html += "</div>"

            html += "</div>"
        html += "</div>"

    html += """
  </div>
</body>
</html>
"""
    out_path.write_text(html, encoding="utf-8")
    print(f"{Color.GREEN}✔ Đã xuất báo cáo HTML thành công tại: {out_path}{Color.RESET}")


# =============================================================================
# MAIN CLI ENTRYPOINT
# =============================================================================
def main():
    parser = argparse.ArgumentParser(description="Week 02 Smart Code Grader & Advisor")
    parser.add_argument("--file", type=str, help="Chỉ chấm riêng bài: ex01, ex02 hoặc ex03")
    parser.add_argument("--verbose", action="store_true", help="Hiển thị chi tiết từng bước kiểm thử")
    parser.add_argument("--html", action="store_true", help="Xuất báo cáo chẩn đoán ra file HTML")
    args = parser.parse_args()

    ex_dir = find_exercise_dir()
    reports: List[FileReport] = []

    targets = [
        ("ex01", ex_dir / "ex01_variables.py", diagnose_ex01),
        ("ex02", ex_dir / "ex02_type_conversion.py", diagnose_ex02),
        ("ex03", ex_dir / "ex03_input_calc.py", diagnose_ex03),
    ]

    for key, path, diag_fn in targets:
        if args.file and args.file.lower() not in key:
            continue
        if path.exists():
            reports.append(diag_fn(path))
        else:
            print(f"{Color.RED}Không tìm thấy file: {path}{Color.RESET}")

    if not reports:
        print(f"{Color.RED}Không có file nào được kiểm tra.{Color.RESET}")
        return 1

    print_cli_report(reports, show_suggestions=True)

    if args.html:
        out_html = ex_dir.parent / "assessment" / "w02_diagnostic_report.html"
        out_html.parent.mkdir(parents=True, exist_ok=True)
        export_html_report(reports, out_html)

    # Exit code: 0 nếu đạt >= 9.0 điểm, 1 nếu dưới 9.0
    total = sum(r.total_score for r in reports)
    return 0 if total >= 9.0 else 1


if __name__ == "__main__":
    sys.exit(main())
