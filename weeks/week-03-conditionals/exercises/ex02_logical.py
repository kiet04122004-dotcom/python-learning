"""Bài 02: luyện and/or/not với input hợp lệ và ca biên."""

# TODO Bài 1 — Kiểm tra điều kiện lái xe
age_text = input("Tuổi: ").strip()
license_text = input("Có bằng lái? (y/n): ").strip().lower()
alert_text = input("Đang tỉnh táo? (y/n): ").strip().lower()
age_is_integer = age_text.isdigit() or (
    age_text.startswith("-") and age_text[1:].isdigit()
)

if (
    not age_is_integer
    or license_text not in ("y", "n")
    or alert_text not in ("y", "n")
):
    print("Dữ liệu không hợp lệ")
else:
    age = int(age_text)
    has_license = license_text == "y"
    is_alert = alert_text == "y"
    if age < 0 or age > 120:
        print("Tuổi không hợp lệ")
    elif age >= 18 and has_license and is_alert:
        print("Đủ điều kiện lái xe")
    else:
        print("Chưa đủ điều kiện lái xe")

# TODO Bài 2 — Kiểm tra và phân loại tam giác có cạnh nguyên dương
first_text = input("Cạnh thứ nhất: ").strip()
second_text = input("Cạnh thứ hai: ").strip()
third_text = input("Cạnh thứ ba: ").strip()

if not first_text.isdigit() or not second_text.isdigit() or not third_text.isdigit():
    print("Ba cạnh phải là số nguyên dương")
else:
    first = int(first_text)
    second = int(second_text)
    third = int(third_text)

    if first <= 0 or second <= 0 or third <= 0:
        print("Ba cạnh phải là số nguyên dương")
    elif (
        first + second <= third
        or first + third <= second
        or second + third <= first
    ):
        print("Không tạo thành tam giác")
    elif first == second and second == third:
        print("Tam giác đều")
    elif first == second or first == third or second == third:
        print("Tam giác cân")
    else:
        print("Tam giác thường")

#  Bài 3 — Kiểm tra mật khẩu mạnh
password = input("Mật khẩu: ")
has_uppercase = any(character.isupper() for character in password)
has_lowercase = any(character.islower() for character in password)
has_digit = any(character.isdigit() for character in password)

if len(password) >= 8 and has_uppercase and has_lowercase and has_digit:
    print("Mật khẩu mạnh")
else:
    print("Mật khẩu chưa đủ mạnh")

# Bài 4 — FizzBuzz
number_text = input("Nhập số nguyên n: ").strip()
number_is_integer = number_text.isdigit() or (
    number_text.startswith("-") and number_text[1:].isdigit()
)

if not number_is_integer:
    print("Vui lòng nhập số nguyên")
else:
    number = int(number_text)
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
