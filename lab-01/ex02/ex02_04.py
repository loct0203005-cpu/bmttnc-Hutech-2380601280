# Bài thực hành 02 - Câu 04
# Tìm các số từ 2000 đến 3200 (bao gồm cả hai đầu) chia hết cho 7
# và không phải là bội số của 5. In trên một dòng, ngăn cách bởi dấu phẩy.

ket_qua = []
for so in range(2000, 3201):
    if so % 7 == 0 and so % 5 != 0:
        ket_qua.append(str(so))

print(",".join(ket_qua))
