# Bài tập mở rộng - Câu 01
# Liệt kê tất cả các hoán vị của danh sách [1, 2, 3] bằng itertools.permutations().

from itertools import permutations

danh_sach = [1, 2, 3]
cac_hoan_vi = list(permutations(danh_sach))

print(f"Các hoán vị của {danh_sach} ({len(cac_hoan_vi)} hoán vị):")
for hoan_vi in cac_hoan_vi:
    print(list(hoan_vi))
