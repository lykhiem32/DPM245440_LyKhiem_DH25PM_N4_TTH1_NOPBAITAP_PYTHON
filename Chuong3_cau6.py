#Câu 6: Nhập một số n có tối đa 2 chữ số. Hãy cho biết cách đọc ra dạng chữ.(vd: n=35 => Ba mươi lăm, n=5 => năm). 
def doc_so_hai_chu_so(n):
    don_vi = ["", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
    chuc = ["", "mười", "hai mươi", "ba mươi", "bốn mươi",
            "năm mươi", "sáu mươi", "bảy mươi", "tám mươi", "chín mươi"]
    if n < 10:
        # Số có 1 chữ số
        if n == 0:
            return "không"
        else:
            return don_vi[n]
    else:
        hang_chuc = n // 10
        hang_don_vi = n % 10
        # Xử lý trường hợp đặc biệt
        if hang_chuc == 1:
            if hang_don_vi == 0:
                return "mười"
            elif hang_don_vi == 5:
                return "mười lăm"
            else:
                return "mười " + don_vi[hang_don_vi]
        else:
            if hang_don_vi == 0:
                return chuc[hang_chuc]
            elif hang_don_vi == 1:
                return chuc[hang_chuc] + " mốt"
            elif hang_don_vi == 5:
                return chuc[hang_chuc] + " lăm"
            else:
                return chuc[hang_chuc] + " " + don_vi[hang_don_vi]
# Nhập số từ người dùng
n = int(input("Nhập số n (0 <= n < 100): "))
if 0 <= n < 100:
    print(doc_so_hai_chu_so(n).capitalize())
else:
    print("Số không hợp lệ! Vui lòng nhập số từ 0 đến 99.")
