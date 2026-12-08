# Bài tập tuần 03 — Điều kiện và logic

Ba file Python trong thư mục này đã được hoàn thiện để chạy trực tiếp. Mỗi
file hỏi lần lượt dữ liệu cho các bài nhỏ trong cùng chủ đề:

| File | Nội dung |
|---|---|
| `ex01_if_else.py` | Nhóm tuổi, xếp loại điểm, năm nhuận và số lớn nhất trong ba số |
| `ex02_logical.py` | Điều kiện lái xe, phân loại tam giác, mật khẩu mạnh và FizzBuzz |
| `ex03_nested.py` | Rút tiền ATM, phân loại BMI và tính giá vé theo quy tắc giả lập |

## Chạy bài

Từ gốc repository `python-journey/`:

```bash
python weeks/week-03-conditionals/exercises/ex01_if_else.py
python weeks/week-03-conditionals/exercises/ex02_logical.py
python weeks/week-03-conditionals/exercises/ex03_nested.py
```

Mỗi file sẽ hỏi input cho từng phần theo thứ tự. Chạy lại file để thử một bộ
input khác. Nên thử cả ngưỡng và dữ liệu sai, ví dụ: điểm `5`, `6.5`, `8`,
`9`, `11`, `abc`; ba cạnh `3, 3, 4` và `1, 2, 3`; số rút `-1`, lớn hơn số dư,
hoặc không chia hết cho `50000`.

Các lời giải được viết bằng `if/elif/else`, so sánh và `and/or/not`. Input số
được kiểm tra trước khi chuyển kiểu để tránh lỗi khi người dùng nhập chữ.

## Lời giải tham khảo

Sau khi tự dự đoán và chạy bài, đối chiếu các hàm trong [`../solutions/`](../solutions/).
Có thể chạy checker mẫu từ gốc repository:

```bash
python weeks/week-03-conditionals/checks/check_solutions.py
```

Checker kiểm tra lời giải tham khảo trong `solutions/`; nó không chấm output
của các file trong thư mục này.

## Tự chấm điểm bài exercises

Sau khi lưu bài làm, chạy từ gốc repository:

```bash
python scripts/grade_week_exercises.py --week 03
```

Rubric kiểm tra ba file bài tập với các case thường, biên và input sai; báo cáo JSON nằm ở `.learner-output/week03-exercises-result.json`. Đây là điểm tự luyện, không phải điểm học phần. Chỉ chạy code do bạn viết hoặc tin cậy trên máy cá nhân; bộ chấm không phải sandbox.

Mỗi tiêu chí có nhiều case; điểm tiêu chí được chia đều theo số case đạt. Maintainer có thể kiểm tra liên kết rubric/test mà không chạy bài bằng `python scripts/grade_week_exercises.py --week 03 --audit-tests`.

> Giá vé và các ngưỡng BMI ở đây chỉ là dữ liệu học câu lệnh điều kiện. Kết
> quả BMI không phải chẩn đoán sức khỏe.
