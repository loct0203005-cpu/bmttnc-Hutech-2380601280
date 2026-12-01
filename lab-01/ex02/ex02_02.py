# Bài thực hành 02 - Câu 02
# Tính diện tích hình tròn với bán kính nhập từ người dùng (Pi = 3.14).

PI = 3.14

while True:
    try:
        ban_kinh = float(input("Nhập bán kính hình tròn: "))
        if ban_kinh < 0:
            print("Bán kính không được âm, nhập lại!")
            continue
        break
    except ValueError:
        print("Vui lòng nhập một số hợp lệ!")

dien_tich = PI * ban_kinh ** 2
print(f"Diện tích hình tròn có bán kính {ban_kinh} là: {dien_tich}")
