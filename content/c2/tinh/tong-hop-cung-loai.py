# Định dạng "x năm y tháng tù" (1 năm = 12 tháng).
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    if y and mo: s = f"{y} năm {mo} tháng"
    elif y: s = f"{y} năm"
    else: s = f"{mo} tháng"
    return s + (" tù" if tu else "")


TRAN = 360  # 30 năm = 360 tháng (Điều 55 khoản 1 điểm a)
# Điều 55 khoản 1 điểm a: cùng là tù có thời hạn thì cộng lại, không quá 30 năm. Đơn vị: tháng.
def tinh(bt):
    a, b = bt['a'], bt['b']
    assert a <= 240 and b <= 240 and a != b and (a + b) % 2 == 0 and a + b <= TRAN
    r = {
        'a_txt': fmt(a), 'b_txt': fmt(b), 'tong': fmt(a + b),
        'chung': fmt(a + b, True), 'cao_nhat': fmt(max(a, b), True),
        'trung_binh': fmt((a + b) // 2, True), 'tran': '30 năm tù',
    }
    assert len({r['chung'], r['cao_nhat'], r['trung_binh'], r['tran']}) == 4
    return r
