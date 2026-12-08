"""Lời giải tham khảo cho bài tập toán tử logic tuần 03."""


def can_drive(age: int, has_license: bool, is_alert: bool) -> bool:
    """Chỉ cho phép lái xe khi đủ tuổi, có bằng và tỉnh táo."""
    return age >= 18 and has_license and is_alert


def triangle_type(first: float, second: float, third: float) -> str:
    """Kiểm tra ba cạnh và phân loại tam giác."""
    if first <= 0 or second <= 0 or third <= 0:
        return "Không hợp lệ"
    if first + second <= third:
        return "Không hợp lệ"
    if first + third <= second:
        return "Không hợp lệ"
    if second + third <= first:
        return "Không hợp lệ"
    if first == second and second == third:
        return "Đều"
    if first == second or first == third or second == third:
        return "Cân"
    return "Thường"


def strong_password(password: str) -> bool:
    """Kiểm tra mật khẩu có đủ dài, hoa, thường và chữ số."""
    has_uppercase = any(character.isupper() for character in password)
    has_lowercase = any(character.islower() for character in password)
    has_digit = any(character.isdigit() for character in password)
    return len(password) >= 8 and has_uppercase and has_lowercase and has_digit


def fizzbuzz(number: int) -> str:
    """Trả FizzBuzz, kiểm tra trường hợp chia hết cho cả hai trước."""
    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)
