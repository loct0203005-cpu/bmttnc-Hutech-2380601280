# Bài thực hành 02 - Câu 03
# Kiểm tra số nhập vào có phải là số chẵn hay không.

while True:
    try:
        so = int(input("Nhập một số nguyên: "))
        break
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")

if so % 2 == 0:
    print(f"{so} là số chẵn")
else:
    print(f"{so} không phải là số chẵn (là số lẻ)")
