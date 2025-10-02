#Câu 7: Nhập vào một ngày (ngày, tháng, năm). Tìm ngày kế sau ngàyvừa nhập (ngày/tháng/năm).
def ngay_ke_sau(ngay, thang, nam):
    # Số ngày của từng tháng (tháng 2 tạm đặt 28)
    ngay_trong_thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    # Kiểm tra năm nhuận
    if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
        ngay_trong_thang[1] = 29
    ngay += 1  # tăng ngày lên 1
    if ngay > ngay_trong_thang[thang - 1]:
        ngay = 1
        thang += 1
    if thang > 12:
        thang = 1
        nam += 1
    return ngay, thang, nam
# Nhập ngày tháng năm
ngay = int(input("Nhập ngày: "))
thang = int(input("Nhập tháng: "))
nam = int(input("Nhập năm: "))
# Kiểm tra ngày tháng năm hợp lệ đơn giản (có thể bổ sung chi tiết hơn)
if thang < 1 or thang > 12:
    print("Tháng không hợp lệ!")
elif ngay < 1 or ngay > 31:
    print("Ngày không hợp lệ!")
else:
    ngay_moi, thang_moi, nam_moi = ngay_ke_sau(ngay, thang, nam)
    print(f"Ngày kế sau là: {ngay_moi}/{thang_moi}/{nam_moi}")
