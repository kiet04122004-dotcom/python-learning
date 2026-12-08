"""
Bài tập 02: Phương thức chuỗi 🛠️
===================================
Mục tiêu: Dùng thành thạo các string methods
"""

# TODO 1: Cho email = "  User@Example.COM  "
# Chuẩn hóa email: xóa khoảng trắng, chuyển thường
# In kết quả: "user@example.com"
email = "  User@Example.COM  "
normalized_email = email.strip().lower()
print(f"Email chuẩn hóa: {normalized_email}")


# TODO 2: Cho sentence = "hello world python programming"
# a) Chuyển thành Title Case: "Hello World Python Programming"
# b) Đếm số lần chữ "o" xuất hiện
# c) Thay "python" thành "PYTHON"
sentence = "hello world python programming"
print(f"Title Case: {sentence.title()}")
print(f"Số lần chữ o: {sentence.count('o')}")
print(f"Thay thế: {sentence.replace('python', 'PYTHON')}")


# TODO 3: Nhập họ tên đầy đủ, tách ra họ và tên
# Ví dụ: "Mai Tuấn Kiệt" → Họ: "Mai", Tên: "Kiệt"
# Gợi ý: dùng split() và indexing
full_name = input("Nhập họ tên đầy đủ: ").strip()
name_parts = full_name.split()
if len(name_parts) >= 2:
    print(f"Họ: {name_parts[0]}")
    print(f"Tên: {name_parts[-1]}")
else:
    print("Vui lòng nhập ít nhất họ và tên.")


# TODO 4: Kiểm tra tên file hợp lệ
# Nhập tên file, kiểm tra có kết thúc bằng .py, .txt, hoặc .csv không
# Gợi ý: dùng endswith()
filename = input("Nhập tên file: ").strip()
is_supported_file = filename.lower().endswith((".py", ".txt", ".csv"))
print(is_supported_file)


# TODO 5 (Thử thách): Mã hóa Caesar
# Nhập chuỗi và số bước dịch (shift)
# Dịch mỗi ký tự đi shift bước trong bảng chữ cái
# "abc" với shift=3 → "def"
message = input("Nhập nội dung cần mã hóa: ")
try:
    shift = int(input("Nhập số bước dịch: ")) % 26
except ValueError:
    print("Số bước dịch phải là số nguyên.")
else:
    encrypted_chars = []
    for char in message:
        if "a" <= char <= "z":
            encrypted_chars.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            encrypted_chars.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            encrypted_chars.append(char)
    print(f"Bản mã Caesar: {''.join(encrypted_chars)}")
