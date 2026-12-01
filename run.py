# Menu chạy nhanh các bài tập Lab 01.
# Cách dùng: mở file này trong VS Code rồi bấm nút Run Python File (▶),
# chọn số thứ tự bài muốn chạy.

import os
import subprocess
import sys

GOC = os.path.dirname(os.path.abspath(__file__))

BAI_TAP = [
    ("Bài 01 - hello.py", "lab-01/hello.py"),
    ("Bài 02 - Câu 01: Nhập họ tên, tuổi và chào", "lab-01/ex02/ex02_01.py"),
    ("Bài 02 - Câu 02: Diện tích hình tròn", "lab-01/ex02/ex02_02.py"),
    ("Bài 02 - Câu 03: Kiểm tra số chẵn", "lab-01/ex02/ex02_03.py"),
    ("Bài 02 - Câu 04: Số chia hết cho 7, không chia hết cho 5 (2000-3200)", "lab-01/ex02/ex02_04.py"),
    ("Bài 02 - Câu 05: Tính lương thực nhận", "lab-01/ex02/ex02_05.py"),
    ("Bài 02 - Câu 06: Mảng 2 chiều i*j", "lab-01/ex02/ex02_06.py"),
    ("Bài 02 - Câu 07: Chuyển các dòng thành chữ hoa", "lab-01/ex02/ex02_07.py"),
    ("Bài 02 - Câu 08: Số nhị phân chia hết cho 5", "lab-01/ex02/ex02_08.py"),
    ("Bài 02 - Câu 09: Kiểm tra số nguyên tố", "lab-01/ex02/ex02_09.py"),
    ("Bài 02 - Câu 10: Đảo ngược chuỗi", "lab-01/ex02/ex02_10.py"),
    ("Bài 03 - Câu 01: Tổng các số chẵn trong List", "lab-01/ex03/ex03_01.py"),
    ("Bài 03 - Câu 02: Đảo ngược List", "lab-01/ex03/ex03_02.py"),
    ("Bài 03 - Câu 03: Tạo Tuple từ List", "lab-01/ex03/ex03_03.py"),
    ("Bài 03 - Câu 04: Phần tử đầu và cuối của Tuple", "lab-01/ex03/ex03_04.py"),
    ("Bài 03 - Câu 05: Đếm số lần xuất hiện (Dictionary)", "lab-01/ex03/ex03_05.py"),
    ("Bài 03 - Câu 06: Xóa phần tử Dictionary theo key", "lab-01/ex03/ex03_06.py"),
    ("Bài 04 - OOP: Quản lý sinh viên", "lab-01/ex04/Main.py"),
    ("Mở rộng - Câu 01: Hoán vị [1, 2, 3]", "lab-01/ex_mo_rong/mr_01.py"),
    ("Mở rộng - Câu 02: Tổng số dương/âm trong chuỗi", "lab-01/ex_mo_rong/mr_02.py"),
]


def chay_bai(duong_dan):
    day_du = os.path.join(GOC, *duong_dan.split("/"))
    # Chạy bằng tiến trình riêng, cwd = thư mục chứa file (để import trong ex04 hoạt động)
    subprocess.run([sys.executable, day_du], cwd=os.path.dirname(day_du))


def main():
    while True:
        print()
        print("============ LAB 01 - LÀM QUEN VỚI PYTHON ============")
        for i, (ten, _) in enumerate(BAI_TAP, start=1):
            print(f"{i:>2}. {ten}")
        print(" 0. Thoát")
        print("=======================================================")
        try:
            lua_chon = input("Chọn bài muốn chạy: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if lua_chon == "0":
            break
        if lua_chon.isdigit() and 1 <= int(lua_chon) <= len(BAI_TAP):
            ten, duong_dan = BAI_TAP[int(lua_chon) - 1]
            print(f"\n>>> Đang chạy: {ten}\n")
            try:
                chay_bai(duong_dan)
            except KeyboardInterrupt:
                print("\n(Đã dừng bài đang chạy)")
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
