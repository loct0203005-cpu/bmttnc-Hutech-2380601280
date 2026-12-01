# Bài thực hành 03 - Câu 03
# Tạo một Tuple từ một List nhập vào từ bàn phím.

chuoi = input("Nhập các phần tử của danh sách (cách nhau bởi dấu cách hoặc dấu phẩy): ")
danh_sach = chuoi.replace(",", " ").split()

tuple_ket_qua = tuple(danh_sach)

print("List :", danh_sach)
print("Tuple:", tuple_ket_qua)
