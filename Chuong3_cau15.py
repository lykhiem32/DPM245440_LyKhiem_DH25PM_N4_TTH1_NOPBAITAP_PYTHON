#Câu 15: Giải thích cách chạy các dòng lệnh range
"""
(a) range(5)
Tương đương range(0, 5, 1)
Tạo dãy số từ 0 đến 4 (5 không bao gồm)
Kết quả: 0, 1, 2, 3, 4

(b) range(5, 10)
Tạo dãy số từ 5 đến 9
Kết quả: 5, 6, 7, 8, 9

(c) range(5, 20, 3)
Tạo dãy số từ 5 đến dưới 20, bước nhảy 3
Kết quả: 5, 8, 11, 14, 17

(d) range(20, 5, -1)
Tạo dãy số từ 20 đến trên 5, giảm dần từng bước 1
Kết quả: 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6

(e) range(20, 5, -3)
Tạo dãy số từ 20 đến trên 5, giảm dần từng bước 3
Kết quả: 20, 17, 14, 11, 8

(f) range(10, 5)
Bước nhảy mặc định là 1 (tăng dần)
Nhưng start > stop, nên không có số nào được tạo
Kết quả: rỗng (empty range)

(g) range(0)
Tương đương range(0, 0, 1)
Không có số nào được tạo ra
Kết quả: rỗng

(h) range(10, 101, 10)
Tạo dãy số từ 10 đến 100, bước 10
Kết quả: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100

(i) range(10, -1, -1)
Tạo dãy số từ 10 đến 0, bước -1
Kết quả: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0

(j) range(-3, 4)
Tạo dãy số từ -3 đến 3
Kết quả: -3, -2, -1, 0, 1, 2, 3

(k) range(0, 10, 1)
Tạo dãy số từ 0 đến 9, bước 1
Kết quả: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
"""