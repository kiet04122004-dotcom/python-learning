# Bài tập tuần 04 — Strings và xử lý văn bản

Bốn bài tập chính của tuần nằm trong thư mục này. TODO được đánh số trong từng
file; các mục ghi **Thử thách** không tính vào điểm tự luyện.

## Tự chấm điểm

Từ gốc repository `python-journey`, chạy:

```bash
python scripts/grade_week_exercises.py --week 04
```

Rubric 10 điểm kiểm index/slice, string methods, f-string và regex bằng các
input/output case được lưu tại
[`../assessment/tests/exercise-cases.json`](../assessment/tests/exercise-cases.json).
Báo cáo kết quả nằm ở
`.learner-output/week04-exercises-result.json`. Điểm này dùng để tự luyện,
không phải điểm học phần.

Điểm từng tiêu chí được chia đều cho các case; với tuần này, bộ chấm còn xác
nhận các thao tác yêu cầu trong đề qua AST, ví dụ `.strip()`, f-string và
`re.fullmatch`. Kiểm tra tính nhất quán của rubric/test mà không chạy bài:

```bash
python scripts/grade_week_exercises.py --week 04 --audit-tests
```

Bộ chấm chạy file Python trong thư mục exercises tại máy của bạn; subprocess
và timeout không tạo sandbox. Chỉ dùng với bài do bạn viết hoặc code bạn tin cậy.

## Lời giải tham khảo

Sau khi tự làm, đối chiếu các file trong [`../solutions/`](../solutions/) và
chạy checker lời giải mẫu:

```bash
python weeks/week-04-strings/checks/check_solutions.py
```

Checker này chỉ kiểm tra `solutions/`; nó không thay thế điểm bài làm trong
`exercises/`.
