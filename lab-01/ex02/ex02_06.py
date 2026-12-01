# Bài thực hành 02 - Câu 06
# Nhập X, Y rồi tạo mảng hai chiều, phần tử tại hàng i, cột j có giá trị i*j
# (i chạy từ 0 đến X-1, j chạy từ 0 đến Y-1).
# Ví dụ X=3, Y=5 -> [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]


def nhap_so_nguyen_duong(thong_bao):
    while True:
        try:
            gia_tri = int(input(thong_bao))
            if gia_tri <= 0:
                print("Vui lòng nhập số nguyên dương!")
                continue
            return gia_tri
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")


x = nhap_so_nguyen_duong("Nhập X: ")
y = nhap_so_nguyen_duong("Nhập Y: ")

mang_2_chieu = [[i * j for j in range(y)] for i in range(x)]
print(mang_2_chieu)
