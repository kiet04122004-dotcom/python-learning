"""Bài 03: luyện guard và quyết định theo thứ tự ưu tiên."""

# TODO Bài 1 — Quyết định giao dịch ATM
balance_text = input("Số dư hiện tại (VND): ").strip()
amount_text = input("Số tiền muốn rút (VND): ").strip()

balance_is_integer = balance_text.isdigit() or (
    balance_text.startswith("-") and balance_text[1:].isdigit()
)
amount_is_integer = amount_text.isdigit() or (
    amount_text.startswith("-") and amount_text[1:].isdigit()
)

if not balance_is_integer or not amount_is_integer:
    print("Dữ liệu phải là số nguyên")
else:
    balance = int(balance_text)
    amount = int(amount_text)

    if balance < 0:
        print("Số dư không hợp lệ")
    elif amount <= 0:
        print("Số tiền không hợp lệ")
    elif amount > balance:
        print("Không đủ số dư")
    elif amount % 50_000 != 0:
        print("Số tiền phải là bội số 50,000")
    else:
        print("Giao dịch thành công")

# TODO Bài 2 — Tính và phân loại BMI
height_text = input("Chiều cao (m, dùng dấu chấm): ").strip()
weight_text = input("Cân nặng (kg, dùng dấu chấm): ").strip()

height_is_number = height_text.replace(".", "", 1).isdigit()
weight_is_number = weight_text.replace(".", "", 1).isdigit()

if not height_is_number or not weight_is_number:
    print("Chiều cao và cân nặng phải là số")
else:
    height = float(height_text)
    weight = float(weight_text)

    if height <= 0 or weight < 0:
        print("Chiều cao phải lớn hơn 0 và cân nặng không được âm")
    else:
        bmi = weight / (height**2)
        print(f"BMI: {bmi:.1f}")
        if bmi < 18.5:
            print("Thiếu cân — hãy trao đổi với người lớn đáng tin cậy về dinh dưỡng")
        elif bmi < 25:
            print("Bình thường")
        elif bmi < 30:
            print("Thừa cân — nên chú ý thói quen vận động và ăn uống")
        else:
            print("Béo phì — nên trao đổi với bác sĩ để được tư vấn")

#  Bài 3 — Giá vé xem phim (quy tắc giá giả lập cho bài học)
ticket_text = input("Loại vé (thuong/vip): ").strip().lower()
day_text = input("Ngày (thuong/cuoi_tuan): ").strip().lower()
age_text = input("Tuổi: ").strip()
age_is_integer = age_text.isdigit() or (
    age_text.startswith("-") and age_text[1:].isdigit()
)

if ticket_text not in ("thuong", "vip") or day_text not in (
    "thuong",
    "cuoi_tuan",
) or not age_is_integer:
    print("Thông tin vé không hợp lệ")
else:
    age = int(age_text)
    if age < 0 or age > 120:
        print("Tuổi không hợp lệ")
    else:
        if ticket_text == "vip":
            price = 120_000
        else:
            price = 80_000

        # Tăng giá cuối tuần trước khi tính giảm giá.
        if day_text == "cuoi_tuan":
            price = price * 130 // 100

        # Mỗi người chỉ nhận một mức giảm; trẻ em/người cao tuổi được ưu tiên.
        if age < 12 or age >= 65:
            price = price // 2
        elif 18 <= age <= 25:
            price = price * 80 // 100

        print(f"Giá vé cuối cùng: {price:,.0f} VND")
