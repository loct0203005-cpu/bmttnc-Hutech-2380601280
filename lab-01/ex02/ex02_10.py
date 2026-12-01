# Bài thực hành 02 - Câu 10
# Viết hàm nhận vào một chuỗi và trả về chuỗi đảo ngược của nó.


def dao_nguoc_chuoi(chuoi):
    """Trả về chuỗi đảo ngược của chuỗi đầu vào."""
    return chuoi[::-1]


chuoi_nhap = input("Nhập một chuỗi: ")
print("Chuỗi đảo ngược:", dao_nguoc_chuoi(chuoi_nhap))
