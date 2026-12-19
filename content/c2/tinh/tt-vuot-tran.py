# Điều 55 khoản 1 điểm a: hai hình phạt tù có thời hạn cộng lại, hình phạt chung không quá 30 năm. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")


def tinh(bt):
    a, b = bt['a'], bt['b']
    assert a <= 240 and b <= 240 and a + b > 360 and max(a, b) != 240
    r = {'a_txt': fmt(a), 'b_txt': fmt(b), 'tong': fmt(a + b, True), 'cao': fmt(max(a, b), True), 'chung': fmt(360, True)}
    assert len({r['tong'], r['cao'], r['chung'], '20 năm tù'}) == 4
    return r
