"""Lời giải tham khảo cho bài tập điều kiện cơ bản tuần 03."""


def age_group(age: int) -> str:
    """Trả về nhóm tuổi, từ chối tuổi âm."""
    if age < 0 or age > 120:
        return "Không hợp lệ"
    if age < 13:
        return "Thiếu nhi"
    if age < 18:
        return "Thiếu niên"
    if age < 65:
        return "Người lớn"
    return "Người cao tuổi"


def classify_score(score: float) -> str:
    """Xếp loại điểm từ 0 đến 10 theo ngưỡng giảm dần."""
    if score < 0 or score > 10:
        return "Không hợp lệ"
    if score >= 9:
        return "Xuất sắc"
    if score >= 8:
        return "Giỏi"
    if score >= 6.5:
        return "Khá"
    if score >= 5:
        return "Trung bình"
    return "Yếu"


def is_leap_year(year: int) -> bool:
    """Kiểm tra năm nhuận theo quy tắc chia hết cho 4, 100 và 400."""
    if year <= 0:
        return False
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def largest_of_three(first: float, second: float, third: float) -> float:
    """Tìm số lớn nhất chỉ bằng điều kiện, không gọi max()."""
    if first >= second and first >= third:
        return first
    if second >= third:
        return second
    return third
