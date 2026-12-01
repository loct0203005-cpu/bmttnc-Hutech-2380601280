# Bài thực hành 03 - Câu 01
# Tính tổng của tất cả các số chẵn trong một List.


def nhap_danh_sach_so():
    """Nhập danh sách số nguyên, các số cách nhau bởi dấu cách hoặc dấu phẩy."""
    while True:
        chuoi = input("Nhập danh sách các số nguyên (cách nhau bởi dấu cách hoặc dấu phẩy): ")
        try:
            return [int(x) for x in chuoi.replace(",", " ").split()]
        except ValueError:
            print("Danh sách chỉ được chứa số nguyên, nhập lại!")


danh_sach = nhap_danh_sach_so()
tong_chan = sum(x for x in danh_sach if x % 2 == 0)

print("Danh sách:", danh_sach)
print("Tổng các số chẵn trong danh sách:", tong_chan)
