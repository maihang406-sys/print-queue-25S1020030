GIA_TRANG = 200
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    if any(lenh["ma_sv"] == ma_sv for lenh in hang_doi):
        return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    for idx, lenh in enumerate(hang_doi, start=1):
        print(f"{idx}. MSSV: {lenh['ma_sv']} | Số trang: {lenh['so_trang']}")
    return sum(lenh["so_trang"] for lenh in hang_doi)


def in_tiep():
    pass


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
