# Bài thực hành 04 - Lớp SinhVien


class SinhVien:
    # Thuộc tính lớp: bộ đếm dùng để tự động tăng mã sinh viên cho mỗi đối tượng mới
    _id_tiep_theo = 1

    def __init__(self, ten, gioi_tinh, chuyen_nganh, diem_tb):
        self.id = SinhVien._id_tiep_theo
        SinhVien._id_tiep_theo += 1
        self.ten = ten
        self.gioi_tinh = gioi_tinh
        self.chuyen_nganh = chuyen_nganh
        self.diem_tb = diem_tb

    @property
    def hoc_luc(self):
        """Xếp loại học lực dựa trên điểm trung bình (hệ 10)."""
        if self.diem_tb >= 8:
            return "Giỏi"
        if self.diem_tb >= 6.5:
            return "Khá"
        if self.diem_tb >= 5:
            return "Trung bình"
        return "Yếu"

    def __str__(self):
        return (f"{self.id:<6}{self.ten:<25}{self.gioi_tinh:<10}"
                f"{self.chuyen_nganh:<22}{self.diem_tb:<8.2f}{self.hoc_luc}")
