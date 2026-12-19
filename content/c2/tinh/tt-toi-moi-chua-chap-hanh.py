# Điều 56 khoản 2: tội mới khi đang chấp hành án -> cộng hình phạt tội mới với phần chưa chấp hành (Điều 55). Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")


def tinh(bt):
    a, d, b = bt['a'], bt['d'], bt['b']
    assert 0 < d < a <= 240 and b <= 240 and a + b < 360
    con = a - d
    r = {'a_txt': fmt(a), 'd_txt': fmt(d), 'b_txt': fmt(b), 'con_lai': fmt(con),
         'chung': fmt(con + b, True), 's1': fmt(a + b, True), 's2': fmt(b, True), 's3': fmt(con + b - d, True)}
    assert len({r['chung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
