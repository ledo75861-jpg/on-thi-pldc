# Định dạng "x năm y tháng tù" (1 năm = 12 tháng).
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    if y and mo: s = f"{y} năm {mo} tháng"
    elif y: s = f"{y} năm"
    else: s = f"{mo} tháng"
    return s + (" tù" if tu else "")


TRAN = 360  # 30 năm = 360 tháng (Điều 55 khoản 1 điểm a)
# Điều 55 khoản 1 điểm b: 03 ngày cải tạo không giam giữ = 01 ngày tù, nên 03 tháng = 01 tháng tù.
def tinh(bt):
    t, c = bt['t'], bt['c']          # t năm tù, c tháng cải tạo không giam giữ (c <= 36, chia hết cho 3)
    assert c <= 36 and c % 3 == 0
    r = {
        'c3': c // 3,
        'dap': fmt(12 * t + c // 3, True),
        'cong_thang': fmt(12 * t + c, True),   # lỗi: cộng thẳng, không đổi
        'nhan': fmt(12 * t + 3 * c, True),     # lỗi: nhân 3 thay vì chia 3
        'chi_tu': fmt(12 * t, True),           # lỗi: bỏ phần cải tạo
    }
    assert len({r['dap'], r['cong_thang'], r['nhan'], r['chi_tu']}) == 4
    return r
