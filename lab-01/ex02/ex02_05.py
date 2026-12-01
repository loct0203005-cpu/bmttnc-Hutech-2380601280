# Bài thực hành 02 - Câu 05
# Tính tiền lương thực nhận của nhân viên.
# Số giờ chuẩn mỗi tuần là 44 giờ, mỗi giờ làm thêm được trả 150% lương giờ chuẩn.

GIO_CHUAN = 44
HE_SO_LAM_THEM = 1.5


def nhap_so(thong_bao):
    while True:
        try:
            gia_tri = float(input(thong_bao))
            if gia_tri < 0:
                print("Giá trị không được âm, nhập lại!")
                continue
            return gia_tri
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")


so_gio = nhap_so("Nhập số giờ làm việc trong tuần: ")
luong_gio = nhap_so("Nhập mức lương theo giờ: ")

if so_gio <= GIO_CHUAN:
    thuc_nhan = so_gio * luong_gio
else:
    gio_lam_them = so_gio - GIO_CHUAN
    thuc_nhan = GIO_CHUAN * luong_gio + gio_lam_them * luong_gio * HE_SO_LAM_THEM

print(f"Số tiền thực nhận: {thuc_nhan:,.2f}")
