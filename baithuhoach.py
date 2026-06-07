import json
import os

DATA_FILE = "data.json"

SAMPLE_DATA = [
    {"ma_ct": "CR7",  "ten_ct": "Ronaldo",  "so_tran": 20, "ban_thang": 15, "kien_tao": 5,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "LM10", "ten_ct": "Messi",    "so_tran": 18, "ban_thang": 12, "kien_tao": 9,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "NMB7", "ten_ct": "Neymar",   "so_tran": 15, "ban_thang": 8,  "kien_tao": 7,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "MB9",  "ten_ct": "Mbappe",   "so_tran": 22, "ban_thang": 18, "kien_tao": 4,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "SL11", "ten_ct": "Salah",    "so_tran": 19, "ban_thang": 10, "kien_tao": 6,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "BZ9",  "ten_ct": "Benzema",  "so_tran": 16, "ban_thang": 7,  "kien_tao": 3,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "HK9",  "ten_ct": "Haaland",  "so_tran": 21, "ban_thang": 22, "kien_tao": 2,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "LM19", "ten_ct": "Lemar",    "so_tran": 14, "ban_thang": 3,  "kien_tao": 11, "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "PD10", "ten_ct": "Pogba",    "so_tran": 12, "ban_thang": 2,  "kien_tao": 8,  "diem_thanh_tich": 0, "danh_hieu": ""},
    {"ma_ct": "RM11", "ten_ct": "Rashford", "so_tran": 17, "ban_thang": 5,  "kien_tao": 4,  "diem_thanh_tich": 0, "danh_hieu": ""},
]

def tinh_diem_thanh_tich(ct):
    """Tính điểm thành tích = ban_thang * 2 + kien_tao"""
    ct["diem_thanh_tich"] = ct["ban_thang"] * 2 + ct["kien_tao"]

def tinh_danh_hieu(ct):
    """
    Xếp danh hiệu dựa trên điểm thành tích:
      > 40  : 'Vàng'
      > 20  : 'Bạc'
      else  : 'Đồng'
    """
    d = ct["diem_thanh_tich"]
    if d > 40:
        ct["danh_hieu"] = "Vàng"
    elif d > 20:
        ct["danh_hieu"] = "Bạc"
    else:
        ct["danh_hieu"] = "Đồng"


def cap_nhat_tat_ca(ds):
    for ct in ds:
        tinh_diem_thanh_tich(ct)
        tinh_danh_hieu(ct)


def doc_du_lieu():
    """Đọc dữ liệu từ file data.json hoặc data.csv (nếu tồn tại), ngược lại dùng mẫu."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            ds = json.load(f)
        cap_nhat_tat_ca(ds)
        return ds
    # Dùng dữ liệu mẫu khi chưa có file
    cap_nhat_tat_ca(SAMPLE_DATA)
    return [ct.copy() for ct in SAMPLE_DATA]


def luu_du_lieu(ds):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)


def in_bang(ds):
    """In danh sách dưới dạng bảng."""
    if not ds:
        print("  (Danh sách trống)")
        return
    header = f"{'STT':<5}{'Mã CT':<10}{'Tên cầu thủ':<18}{'Số trận':<9}{'Bàn thắng':<11}{'Kiến tạo':<10}{'Điểm TT':<9}{'Danh hiệu'}"
    sep = "─" * len(header)
    print(sep)
    print(header)
    print(sep)
    for i, ct in enumerate(ds, 1):
        print(f"{i:<5}{ct['ma_ct']:<10}{ct['ten_ct']:<18}{ct['so_tran']:<9}{ct['ban_thang']:<11}{ct['kien_tao']:<10}{ct['diem_thanh_tich']:<9}{ct['danh_hieu']}")
    print(sep)


def tim_theo_ma(ds, ma):
    for ct in ds:
        if ct["ma_ct"].upper() == ma.upper():
            return ct
    return None

def hien_thi_danh_sach(ds):
    """1. Hiển thị danh sách cầu thủ"""
    print("\n===== DANH SÁCH CẦU THỦ =====")
    in_bang(ds)


def them_cau_thu(ds):
    """2. Thêm mới cầu thủ"""
    print("\n===== THÊM MỚI CẦU THỦ =====")
    ma = input("  Mã CT        : ").strip()
    if not ma:
        print(" Mã không được để trống.")
        return
    if tim_theo_ma(ds, ma):
        print(" Mã đã tồn tại.")
        return
    ten = input("  Tên cầu thủ  : ").strip()
    try:
        so_tran   = int(input("  Số trận      : "))
        ban_thang = int(input("  Bàn thắng    : "))
        kien_tao  = int(input("  Kiến tạo     : "))
    except ValueError:
        print(" Các chỉ số phải là số nguyên >= 0.")
        return
    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print(" Các chỉ số >= 0.")
        return
    ct = {
        "ma_ct": ma, "ten_ct": ten,
        "so_tran": so_tran, "ban_thang": ban_thang, "kien_tao": kien_tao,
        "diem_thanh_tich": 0, "danh_hieu": ""
    }
    tinh_diem_thanh_tich(ct)
    tinh_danh_hieu(ct)
    ds.append(ct)
    luu_du_lieu(ds)
    print(f" Đã thêm cầu thủ [{ct['ten_ct']}] – Danh hiệu: {ct['danh_hieu']}")


def cap_nhat_cau_thu(ds):
    """3. Cập nhật thông tin cầu thủ (Bàn thắng, Kiến tạo)"""
    print("\n===== CẬP NHẬT CẦU THỦ =====")
    ma = input("  Nhập Mã CT cần cập nhật: ").strip()
    ct = tim_theo_ma(ds, ma)
    if not ct:
        print(" Không tìm thấy cầu thủ.")
        return
    print(f"  Cầu thủ: {ct['ten_ct']} | Bàn thắng hiện tại: {ct['ban_thang']} | Kiến tạo: {ct['kien_tao']}")
    try:
        ban_thang = int(input("  Bàn thắng mới : "))
        kien_tao  = int(input("  Kiến tạo mới  : "))
    except ValueError:
        print(" Giá trị không hợp lệ.")
        return
    if ban_thang < 0 or kien_tao < 0:
        print(" Các chỉ số >= 0.")
        return
    ct["ban_thang"] = ban_thang
    ct["kien_tao"]  = kien_tao
    tinh_diem_thanh_tich(ct)
    tinh_danh_hieu(ct)
    luu_du_lieu(ds)
    print(f" Cập nhật thành công – Điểm TT: {ct['diem_thanh_tich']} – Danh hiệu: {ct['danh_hieu']}")


def xoa_cau_thu(ds):
    """4. Xóa cầu thủ"""
    print("\n===== XÓA CẦU THỦ =====")
    ma = input("  Nhập Mã CT cần xóa: ").strip()
    ct = tim_theo_ma(ds, ma)
    if not ct:
        print(" Không tìm thấy cầu thủ.")
        return
    xn = input(f"  Bạn có chắc muốn xóa [{ct['ten_ct']}]? (y/n): ").strip().lower()
    if xn == "y":
        ds.remove(ct)
        luu_du_lieu(ds)
        print(" Đã xóa cầu thủ.")
    else:
        print(" Hủy thao tác.")


def tim_kiem_cau_thu(ds):
    """5. Tìm kiếm cầu thủ theo Tên (gần đúng) hoặc Mã CT"""
    print("\n===== TÌM KIẾM CẦU THỦ =====")
    kw = input("  Nhập từ khóa (Tên hoặc Mã CT): ").strip().lower()
    ket_qua = [ct for ct in ds if kw in ct["ten_ct"].lower() or kw in ct["ma_ct"].lower()]
    if ket_qua:
        print(f"  Tìm thấy {len(ket_qua)} kết quả:")
        in_bang(ket_qua)
    else:
        print("  Không tìm thấy cầu thủ phù hợp.")


def sap_xep_danh_sach(ds):
    """6. Sắp xếp danh sách cầu thủ theo Điểm thành tích (giảm dần), Bàn thắng (giảm dần)"""
    print("\n===== SẮP XẾP DANH SÁCH =====")
    sap = sorted(ds, key=lambda x: (x["diem_thanh_tich"], x["ban_thang"]), reverse=True)
    in_bang(sap)


def thong_ke_danh_hieu(ds):
    """7. Thống kê điểm cầu thủ đạt danh hiệu Vàng, Bạc, Đồng"""
    print("\n===== THỐNG KÊ DANH HIỆU =====")
    for dh in ("Vàng", "Bạc", "Đồng"):
        nhom = [ct for ct in ds if ct["danh_hieu"] == dh]
        print(f"\n  🏅 Danh hiệu {dh} ({len(nhom)} cầu thủ):")
        if nhom:
            in_bang(nhom)
        else:
            print(" (Không có)")


def thong_ke_so_luong(ds):
    """8. Thống kê số lượng cầu thủ theo danh hiệu"""
    print("\n===== THỐNG KÊ SỐ LƯỢNG THEO DANH HIỆU =====")
    for dh in ("Vàng", "Bạc", "Đồng"):
        so = sum(1 for ct in ds if ct["danh_hieu"] == dh)
        print(f"  {dh:6s}: {so} cầu thủ")


def hien_thi_nhieu_it_danh_hieu(ds):
    """9. Hiển thị danh sách cầu thủ có nhiều danh hiệu nhất và ít danh hiệu nhất"""
    print("\n===== CẦU THỦ XUẤT SẮC & KÉM NHẤT =====")
    if not ds:
        print("  (Danh sách trống)")
        return
    max_diem = max(ct["diem_thanh_tich"] for ct in ds)
    min_diem = min(ct["diem_thanh_tich"] for ct in ds)
    nhom_max = [ct for ct in ds if ct["diem_thanh_tich"] == max_diem]
    nhom_min = [ct for ct in ds if ct["diem_thanh_tich"] == min_diem]
    print(f" Nhiều danh hiệu nhất (Điểm TT = {max_diem}):")
    in_bang(nhom_max)
    print(f"\n Ít danh hiệu nhất (Điểm TT = {min_diem}):")
    in_bang(nhom_min)


MENU = """
╔══════════════════════════════════════════════╗
║       QUẢN LÝ CẦU THỦ BÓNG ĐÁ               ║
╠══════════════════════════════════════════════╣
║  1. Hiển thị danh sách cầu thủ               ║
║  2. Thêm mới cầu thủ                         ║
║  3. Cập nhật thông tin cầu thủ               ║
║  4. Xóa cầu thủ                              ║
║  5. Tìm kiếm cầu thủ                         ║
║  6. Sắp xếp danh sách cầu thủ                ║
║  7. Thống kê danh hiệu                       ║
║  8. Thống kê số lượng cầu thủ theo danh hiệu ║
║  9. Hiển thị cầu thủ nhiều/ít danh hiệu nhất ║
║ 10. Thoát                                    ║
╚══════════════════════════════════════════════╝
"""

def main():
    ds = doc_du_lieu()
    while True:
        print(MENU)
        chon = input("  Nhập lựa chọn (1-10): ").strip()
        if   chon == "1":  hien_thi_danh_sach(ds)
        elif chon == "2":  them_cau_thu(ds)
        elif chon == "3":  cap_nhat_cau_thu(ds)
        elif chon == "4":  xoa_cau_thu(ds)
        elif chon == "5":  tim_kiem_cau_thu(ds)
        elif chon == "6":  sap_xep_danh_sach(ds)
        elif chon == "7":  thong_ke_danh_hieu(ds)
        elif chon == "8":  thong_ke_so_luong(ds)
        elif chon == "9":  hien_thi_nhieu_it_danh_hieu(ds)
        elif chon == "10":
            print("\n  Tạm biệt! \n")
            break
        else:
            print(" Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 10.")
        input("\n  [Nhấn Enter để tiếp tục...]")

if __name__ == "__main__":
    main()