"""Lời giải tham khảo cho bài tập quyết định có điều kiện tuần 03."""


def withdraw_decision(balance: int, amount: int) -> str:
    """Kiểm tra lần lượt số tiền, số dư và mệnh giá rút ATM."""
    if balance < 0:
        return "Số dư không hợp lệ"
    if amount <= 0:
        return "Số tiền không hợp lệ"
    if amount > balance:
        return "Không đủ số dư"
    if amount % 50_000 != 0:
        return "Cần là bội số 50,000"
    return "Được phép rút"


def classify_bmi(height_m: float, weight_kg: float) -> str:
    """Tính BMI và trả lời theo các ngưỡng nêu trong đề bài."""
    if height_m <= 0 or weight_kg < 0:
        return "Dữ liệu không hợp lệ"

    bmi = weight_kg / (height_m**2)
    if bmi < 18.5:
        return "Thiếu cân — hãy trao đổi với người lớn đáng tin cậy về dinh dưỡng"
    if bmi < 25:
        return "Bình thường"
    if bmi < 30:
        return "Thừa cân — nên chú ý thói quen vận động và ăn uống"
    return "Béo phì — nên trao đổi với bác sĩ để được tư vấn"


def ticket_price(ticket_type: str, weekend: bool, age: int) -> int | None:
    """Tính giá vé giả lập; trả None nếu loại vé hoặc tuổi không hợp lệ."""
    if ticket_type not in ("thuong", "vip") or age < 0 or age > 120:
        return None

    if ticket_type == "vip":
        price = 120_000
    else:
        price = 80_000

    if weekend:
        price = price * 130 // 100

    # Trẻ em/người cao tuổi được ưu tiên trước nhóm giảm giá sinh viên.
    if age < 12 or age >= 65:
        price = price // 2
    elif 18 <= age <= 25:
        price = price * 80 // 100

    return price
