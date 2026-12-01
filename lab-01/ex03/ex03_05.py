# Bài thực hành 03 - Câu 05
# Đếm số lần xuất hiện của mỗi phần tử trong một List và lưu kết quả vào Dictionary.


def chuyen_kieu(x):
    """Nếu phần tử là số nguyên thì chuyển sang int, ngược lại giữ nguyên chuỗi."""
    try:
        return int(x)
    except ValueError:
        return x


chuoi = input("Nhập các phần tử của danh sách (cách nhau bởi dấu cách hoặc dấu phẩy): ")
danh_sach = [chuyen_kieu(x) for x in chuoi.replace(",", " ").split()]

dem = {}
for phan_tu in danh_sach:
    dem[phan_tu] = dem.get(phan_tu, 0) + 1

print("Danh sách:", danh_sach)
print("Số lần xuất hiện của mỗi phần tử:", dem)
