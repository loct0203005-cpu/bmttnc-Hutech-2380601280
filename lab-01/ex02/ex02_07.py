# Bài thực hành 02 - Câu 07
# Nhận các dòng văn bản do người dùng nhập, chuyển thành chữ hoa rồi hiển thị.
# Nhập dòng trống (chỉ nhấn Enter) để kết thúc việc nhập.

print("Nhập các dòng văn bản (nhấn Enter ở dòng trống để kết thúc):")

cac_dong = []
while True:
    try:
        dong = input()
    except EOFError:
        break
    if dong == "":
        break
    cac_dong.append(dong.upper())

print("Kết quả:")
for dong in cac_dong:
    print(dong)
