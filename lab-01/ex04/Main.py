# Bài thực hành 04 - Chương trình quản lý sinh viên (chạy file này)

from QuanLySinhVien import QuanLySinhVien
from SinhVien import SinhVien


def nhap_diem(thong_bao):
    """Nhập điểm trung bình hệ 10 (chấp nhận cả dấu phẩy, ví dụ 6,5)."""
    while True:
        try:
            diem = float(input(thong_bao).replace(",", "."))
            if 0 <= diem <= 10:
                return diem
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")


def nhap_id(thong_bao):
    while True:
        try:
            return int(input(thong_bao))
        except ValueError:
            print("ID phải là số nguyên!")


def nhap_chuoi_bat_buoc(thong_bao):
    while True:
        gia_tri = input(thong_bao).strip()
        if gia_tri:
            return gia_tri
        print("Không được để trống!")


def them_sinh_vien(ql):
    print("--- Thêm sinh viên ---")
    ten = nhap_chuoi_bat_buoc("Họ tên: ")
    gioi_tinh = nhap_chuoi_bat_buoc("Giới tính: ")
    chuyen_nganh = nhap_chuoi_bat_buoc("Chuyên ngành: ")
    diem_tb = nhap_diem("Điểm trung bình (hệ 10): ")
    sv = SinhVien(ten, gioi_tinh, chuyen_nganh, diem_tb)
    ql.them_sinh_vien(sv)
    print(f"Đã thêm sinh viên với ID = {sv.id}")


def cap_nhat_sinh_vien(ql):
    print("--- Cập nhật sinh viên ---")
    id_sv = nhap_id("Nhập ID sinh viên cần cập nhật: ")
    sv = ql.tim_theo_id(id_sv)
    if sv is None:
        print(f"Không tìm thấy sinh viên có ID = {id_sv}")
        return

    print("Thông tin hiện tại:")
    QuanLySinhVien.hien_thi_danh_sach([sv])
    print("(Nhấn Enter để giữ nguyên giá trị cũ)")

    ten = input(f"Họ tên [{sv.ten}]: ").strip() or None
    gioi_tinh = input(f"Giới tính [{sv.gioi_tinh}]: ").strip() or None
    chuyen_nganh = input(f"Chuyên ngành [{sv.chuyen_nganh}]: ").strip() or None

    diem_tb = None
    while True:
        chuoi_diem = input(f"Điểm TB [{sv.diem_tb}]: ").strip().replace(",", ".")
        if chuoi_diem == "":
            break
        try:
            diem = float(chuoi_diem)
            if 0 <= diem <= 10:
                diem_tb = diem
                break
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")

    ql.cap_nhat_sinh_vien(id_sv, ten, gioi_tinh, chuyen_nganh, diem_tb)
    print("Cập nhật thành công!")


def xoa_sinh_vien(ql):
    print("--- Xóa sinh viên ---")
    id_sv = nhap_id("Nhập ID sinh viên cần xóa: ")
    if ql.xoa_sinh_vien(id_sv):
        print("Xóa thành công!")
    else:
        print(f"Không tìm thấy sinh viên có ID = {id_sv}")


def tim_kiem_sinh_vien(ql):
    print("--- Tìm kiếm sinh viên theo tên ---")
    ten = nhap_chuoi_bat_buoc("Nhập tên cần tìm: ")
    ket_qua = ql.tim_theo_ten(ten)
    if ket_qua:
        QuanLySinhVien.hien_thi_danh_sach(ket_qua)
    else:
        print("Không tìm thấy sinh viên nào!")


def hien_thi_menu():
    print()
    print("========== QUẢN LÝ SINH VIÊN ==========")
    print("1. Thêm sinh viên")
    print("2. Cập nhật thông tin sinh viên theo ID")
    print("3. Xóa sinh viên theo ID")
    print("4. Tìm kiếm sinh viên theo tên")
    print("5. Sắp xếp danh sách theo điểm trung bình")
    print("6. Sắp xếp danh sách theo tên chuyên ngành")
    print("7. Hiển thị danh sách sinh viên")
    print("0. Thoát")
    print("=======================================")


def main():
    ql = QuanLySinhVien()

    while True:
        hien_thi_menu()
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "1":
            them_sinh_vien(ql)
        elif lua_chon == "2":
            cap_nhat_sinh_vien(ql)
        elif lua_chon == "3":
            xoa_sinh_vien(ql)
        elif lua_chon == "4":
            tim_kiem_sinh_vien(ql)
        elif lua_chon == "5":
            ql.sap_xep_theo_diem_tb()
            print("Đã sắp xếp theo điểm trung bình (tăng dần):")
            ql.hien_thi()
        elif lua_chon == "6":
            ql.sap_xep_theo_chuyen_nganh()
            print("Đã sắp xếp theo tên chuyên ngành:")
            ql.hien_thi()
        elif lua_chon == "7":
            ql.hien_thi()
        elif lua_chon == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nĐã thoát chương trình.")
