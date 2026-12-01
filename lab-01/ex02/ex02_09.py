# Bài thực hành 02 - Câu 09
# Viết hàm kiểm tra một số được nhập vào có phải là số nguyên tố hay không.


def la_so_nguyen_to(n):
    """Trả về True nếu n là số nguyên tố, ngược lại trả về False."""
    if n < 2:
        return False
    if n < 4:  # 2 và 3
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


while True:
    try:
        so = int(input("Nhập một số nguyên: "))
        break
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")

if la_so_nguyen_to(so):
    print(f"{so} là số nguyên tố")
else:
    print(f"{so} không phải là số nguyên tố")
