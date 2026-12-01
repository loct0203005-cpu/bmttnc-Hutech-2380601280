# Bài thực hành 03 - Câu 06
# Xóa một phần tử khỏi Dictionary theo key cho trước.

my_dict = {"a": 1, "b": 2, "c": 3, "d": 4}
print("Dictionary ban đầu:", my_dict)

key_can_xoa = input("Nhập key cần xóa: ").strip()

if key_can_xoa in my_dict:
    del my_dict[key_can_xoa]
    print(f"Đã xóa key '{key_can_xoa}'")
else:
    print(f"Không tìm thấy key '{key_can_xoa}' trong dictionary")

print("Dictionary sau khi xóa:", my_dict)
