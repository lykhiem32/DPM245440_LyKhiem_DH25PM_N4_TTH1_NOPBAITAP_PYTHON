#Câu 8: Trình bày các loại lỗi khi lập trình và cách bắt lỗi trong Python.
"""
1. Các loại lỗi khi lập trình trong Python
a) Lỗi cú pháp (SyntaxError)
Xảy ra khi viết sai quy tắc ngôn ngữ Python (thiếu dấu, sai từ khóa, v.v.)
if True
    print("Hello")  # thiếu dấu hai chấm
b) Lỗi khi chạy (Runtime Error)
Chỉ xảy ra khi chương trình đang chạy.
Ví dụ: chia cho 0, truy cập phần tử không tồn tại, ép kiểu sai.
x = 10 / 0           # ZeroDivisionError
int("abc")           # ValueError
my_list = [1, 2]
print(my_list[5])    # IndexError
c) Lỗi logic (Logic Error)
Chương trình chạy được nhưng cho kết quả sai do sai thuật toán, công thức.
# Tính diện tích hình tròn nhưng sai công thức
r = 5
area = 2 * 3.14 * r   # Sai (đây là chu vi)

2. Cách bắt lỗi trong Python Dùng try...except
Cú pháp cơ bản:
try:
    # Khối mã có thể gây lỗi
    ...
except TênLỗi:
    # Xử lý khi lỗi xảy ra
    ...
Ví dụ đơn giản:
try:
    x = int(input("Nhập số: "))
    print(10 / x)
except ValueError:
    print("Vui lòng nhập một số hợp lệ!")
except ZeroDivisionError:
    print("Không thể chia cho 0!")

3. Các từ khóa bắt lỗi nâng cao:
Từ khóa	Chức năng
try	Đặt khối mã có thể gây lỗi
except	Bắt và xử lý lỗi
else	Thực thi nếu không có lỗi xảy ra trong try
finally	Luôn thực thi, dù có lỗi hay không (thường dùng để đóng file, giải phóng tài nguyên...)
"""
