# Bài thực hành 02 - Câu 08
# Nhập chuỗi các số nhị phân 4 chữ số, phân cách bằng dấu phẩy.
# In ra những số chia hết cho 5, cũng phân cách bằng dấu phẩy.
# Ví dụ: 0100,0011,1010,1001 -> 1010

chuoi_nhap = input("Nhập các số nhị phân 4 chữ số, cách nhau bởi dấu phẩy: ")

ket_qua = []
for phan_tu in chuoi_nhap.split(","):
    # Bỏ khoảng trắng và dấu nháy (nếu người dùng gõ '0100','0011',...)
    so_nhi_phan = phan_tu.strip().strip("'\"").strip()
    if so_nhi_phan == "":
        continue
    if len(so_nhi_phan) != 4 or any(c not in "01" for c in so_nhi_phan):
        print(f"Bỏ qua '{so_nhi_phan}' vì không phải số nhị phân 4 chữ số")
        continue
    if int(so_nhi_phan, 2) % 5 == 0:
        ket_qua.append(so_nhi_phan)

print(",".join(ket_qua))
