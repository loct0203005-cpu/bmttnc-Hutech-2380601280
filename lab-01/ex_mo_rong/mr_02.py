# Bài tập mở rộng - Câu 02
# Tính tổng các số nguyên dương và âm có trong một chuỗi nhập vào.
#
# Ví dụ trong đề: "-100#^sdfkj8902w3ir021@swf-20"
#   -> Giá trị dương: 9046. Giá trị âm: -120.
#
# Cách tính khớp với ví dụ của đề:
#   - Giá trị dương = tổng của mọi dãy chữ số tìm được (không kể dấu "-"):
#                     100 + 8902 + 3 + 21 + 20 = 9046
#   - Giá trị âm    = tổng các số có dấu "-" đứng ngay trước: -100 + (-20) = -120

import re

MAC_DINH = "-100#^sdfkj8902w3ir021@swf-20"

chuoi = input(f"Nhập chuỗi (Enter để dùng chuỗi mẫu '{MAC_DINH}'): ")
if chuoi == "":
    chuoi = MAC_DINH

tong_duong = sum(int(so) for so in re.findall(r"\d+", chuoi))
tong_am = sum(int(so) for so in re.findall(r"-\d+", chuoi))

print(f"Chuỗi: {chuoi}")
print(f"Giá trị dương: {tong_duong}. Giá trị âm: {tong_am}")
