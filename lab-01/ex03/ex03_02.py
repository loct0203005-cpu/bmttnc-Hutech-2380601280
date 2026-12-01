# Bài thực hành 03 - Câu 02
# Đảo ngược vị trí của các phần tử trong một danh sách.

chuoi = input("Nhập các phần tử của danh sách (cách nhau bởi dấu cách hoặc dấu phẩy): ")
danh_sach = chuoi.replace(",", " ").split()

print("Danh sách ban đầu:", danh_sach)

danh_sach.reverse()  # đảo ngược tại chỗ
print("Danh sách sau khi đảo ngược:", danh_sach)
