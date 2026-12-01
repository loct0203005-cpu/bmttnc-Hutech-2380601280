# Bài thực hành 04 - Lớp QuanLySinhVien (quản lý danh sách sinh viên)


class QuanLySinhVien:
    def __init__(self):
        self.ds_sinh_vien = []

    # ---------- Thêm ----------
    def them_sinh_vien(self, sinh_vien):
        self.ds_sinh_vien.append(sinh_vien)

    # ---------- Tìm theo ID ----------
    def tim_theo_id(self, id_sv):
        for sv in self.ds_sinh_vien:
            if sv.id == id_sv:
                return sv
        return None

    # ---------- Cập nhật theo ID ----------
    def cap_nhat_sinh_vien(self, id_sv, ten=None, gioi_tinh=None, chuyen_nganh=None, diem_tb=None):
        """Chỉ cập nhật những thuộc tính được truyền vào (khác None).
        Trả về True nếu tìm thấy sinh viên, ngược lại False."""
        sv = self.tim_theo_id(id_sv)
        if sv is None:
            return False
        if ten is not None:
            sv.ten = ten
        if gioi_tinh is not None:
            sv.gioi_tinh = gioi_tinh
        if chuyen_nganh is not None:
            sv.chuyen_nganh = chuyen_nganh
        if diem_tb is not None:
            sv.diem_tb = diem_tb
        return True

    # ---------- Xóa theo ID ----------
    def xoa_sinh_vien(self, id_sv):
        sv = self.tim_theo_id(id_sv)
        if sv is None:
            return False
        self.ds_sinh_vien.remove(sv)
        return True

    # ---------- Tìm kiếm theo tên ----------
    def tim_theo_ten(self, ten):
        """Tìm các sinh viên có tên chứa chuỗi cần tìm (không phân biệt hoa thường)."""
        tu_khoa = ten.strip().lower()
        return [sv for sv in self.ds_sinh_vien if tu_khoa in sv.ten.lower()]

    # ---------- Sắp xếp ----------
    def sap_xep_theo_diem_tb(self):
        """Sắp xếp theo điểm trung bình tăng dần."""
        self.ds_sinh_vien.sort(key=lambda sv: sv.diem_tb)

    def sap_xep_theo_chuyen_nganh(self):
        """Sắp xếp theo tên chuyên ngành (A -> Z), cùng chuyên ngành thì xếp theo tên."""
        self.ds_sinh_vien.sort(key=lambda sv: (sv.chuyen_nganh.lower(), sv.ten.lower()))

    # ---------- Hiển thị ----------
    @staticmethod
    def hien_thi_danh_sach(ds):
        if not ds:
            print("Danh sách trống!")
            return
        tieu_de = (f"{'ID':<6}{'Họ tên':<25}{'Giới tính':<10}"
                   f"{'Chuyên ngành':<22}{'Điểm TB':<8}Học lực")
        print(tieu_de)
        print("-" * len(tieu_de))
        for sv in ds:
            print(sv)

    def hien_thi(self):
        self.hien_thi_danh_sach(self.ds_sinh_vien)
