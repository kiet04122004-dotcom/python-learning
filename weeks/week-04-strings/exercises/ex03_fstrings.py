"""
Bài tập 03: f-string formatting 💅
====================================
Mục tiêu: Định dạng output đẹp với f-string
"""

# TODO 1: Cho ten = "An", tuoi = 20, diem = 8.567
# In ra: "Học sinh An, 20 tuổi, điểm TB: 8.57"
# Gợi ý: dùng :.2f để làm tròn 2 chữ số thập phân
ten = "An"
tuoi = 20
diem = 8.567
print(f"Học sinh {ten}, {tuoi} tuổi, điểm TB: {diem:.2f}")


# TODO 2: In bảng cửu chương 5 với cột thẳng hàng
# Dùng f-string width: f"{value:>4}"
# 5 x  1 =   5
# 5 x  2 =  10
# ...
# 5 x 10 =  50
for multiplier in range(1, 11):
    print(f"5 x {multiplier:>2} = {5 * multiplier:>3}")


# TODO 3: In hóa đơn mua hàng đẹp
# Dùng f-string để căn lề trái/phải
# ===========================
# SẢN PHẨM          GIÁ (VNĐ)
# ---------------------------
# Cà phê              35,000
# Bánh mì             25,000
# Nước suối            10,000
# ---------------------------
# TỔNG CỘNG           70,000
# ===========================
# Gợi ý: dùng f"{name:<20}{price:>10,}"
products = [
    ("Cà phê", 35_000),
    ("Bánh mì", 25_000),
    ("Nước suối", 10_000),
]
total = sum(price for _, price in products)
print("=" * 31)
print(f"{'SẢN PHẨM':<20}{'GIÁ (VNĐ)':>11}")
print("-" * 31)
for product_name, price in products:
    print(f"{product_name:<20}{price:>11,}")
print("-" * 31)
print(f"{'TỔNG CỘNG':<20}{total:>11,}")
print("=" * 31)


# TODO 4 (Thử thách): Tạo progress bar bằng f-string
# Nhập phần trăm (0-100)
# In ra: [████████░░░░░░░░░░░░] 40%
try:
    percent = int(input("Nhập phần trăm hoàn thành (0-100): "))
except ValueError:
    print("Phần trăm phải là số nguyên từ 0 đến 100.")
else:
    if not 0 <= percent <= 100:
        print("Phần trăm phải nằm trong khoảng 0-100.")
    else:
        filled = percent // 5
        progress = "█" * filled + "░" * (20 - filled)
        print(f"[{progress}] {percent}%")
