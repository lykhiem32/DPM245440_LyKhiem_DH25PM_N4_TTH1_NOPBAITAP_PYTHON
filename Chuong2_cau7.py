#Câu 7: Trình bày một số cách nhập dữ liệu từ bàn phím.
"""
1. Dùng hàm input()
Cú pháp:
ten_bien = input("Nhập dữ liệu: ")
Đặc điểm:
Luôn nhận dữ liệu dưới dạng chuỗi (str).
Nếu cần kiểu khác (int, float...), phải ép kiểu.

2. Nhập và ép kiểu dữ liệu
Nhập số nguyên (int):
age = int(input("Nhập tuổi: "))
print("Tuổi của bạn là:", age)
Nhập số thực (float):
score = float(input("Nhập điểm: "))
print("Điểm của bạn là:", score)

3. Nhập nhiều giá trị trên 1 dòng
Dùng split() để tách dữ liệu:
a, b = input("Nhập 2 số, cách nhau bởi dấu cách: ").split()
Kết hợp với ép kiểu:
a, b = map(int, input("Nhập 2 số nguyên: ").split())
print("Tổng là:", a + b)
"""