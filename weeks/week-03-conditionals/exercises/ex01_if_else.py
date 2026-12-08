"""Bài 01: luyện if/elif/else, ngưỡng và thứ tự điều kiện."""

# TODO Bài 1 — Phân loại tuổi
age_text = input("Tuổi (0-120): ").strip()
age_is_integer = age_text.isdigit() or (
    age_text.startswith("-") and age_text[1:].isdigit()
)

if not age_is_integer:
    print("Tuổi không hợp lệ")
else:
    age = int(age_text)
    if age < 0 or age > 120:
        print("Tuổi không hợp lệ")
    elif age < 13:
        print("Thiếu nhi")
    elif age < 18:
        print("Thiếu niên")
    elif age < 65:
        print("Người lớn")
    else:
        print("Người cao tuổi")

# TODO Bài 2 — Xếp loại điểm. Chấp nhận số nguyên hoặc số thập phân dùng dấu chấm.
score_text = input("Điểm (0-10): ").strip()
score_is_number = score_text.replace(".", "", 1).isdigit() or (
    score_text.startswith("-")
    and score_text[1:].replace(".", "", 1).isdigit()
)

if not score_is_number:
    print("Điểm không hợp lệ")
else:
    score = float(score_text)
    if score < 0 or score > 10:
        print("Điểm không hợp lệ")
    elif score >= 9:
        print("Xuất sắc")
    elif score >= 8:
        print("Giỏi")
    elif score >= 6.5:
        print("Khá")
    elif score >= 5:
        print("Trung bình")
    else:
        print("Yếu")

# TODO Bài 3 — Năm nhuận
year_text = input("Năm: ").strip()
if not year_text.isdigit() or int(year_text) == 0:
    print("Năm không hợp lệ")
else:
    year = int(year_text)
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(f"{year} là năm nhuận")
    else:
        print(f"{year} không phải năm nhuận")

# TODO Bài 4 — Tìm số lớn nhất trong ba số nguyên, không dùng max().
first_text = input("Số thứ nhất: ").strip()
second_text = input("Số thứ hai: ").strip()
third_text = input("Số thứ ba: ").strip()

first_is_integer = first_text.isdigit() or (
    first_text.startswith("-") and first_text[1:].isdigit()
)
second_is_integer = second_text.isdigit() or (
    second_text.startswith("-") and second_text[1:].isdigit()
)
third_is_integer = third_text.isdigit() or (
    third_text.startswith("-") and third_text[1:].isdigit()
)

if not first_is_integer or not second_is_integer or not third_is_integer:
    print("Ba giá trị phải là số nguyên")
else:
    first = int(first_text)
    second = int(second_text)
    third = int(third_text)

    if first >= second and first >= third:
        largest = first
    elif second >= third:
        largest = second
    else:
        largest = third

    print(f"Số lớn nhất: {largest}")
