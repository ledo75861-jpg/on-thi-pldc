# Điều 55 khoản 1 điểm a: cộng hai hình phạt cải tạo không giam giữ, trần 03 năm.
# Điều 36 khoản 1: 1 ngày tạm giam = 3 ngày cải tạo không giam giữ. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")

def tinh(bt):
    c1, c2, g = bt['c1'], bt['c2'], bt['g']
    assert 6 <= c1 <= 36 and 6 <= c2 <= 36 and c1 + c2 > 36 and g > 0
    chung = 36
    r = {'c1_txt': fmt(c1), 'c2_txt': fmt(c2), 'g_txt': fmt(g), 'tong': fmt(c1 + c2), 'tru': fmt(3 * g),
         'con': fmt(chung - 3 * g), 's1': fmt(chung - g), 's2': fmt(c1 + c2 - 3 * g), 's3': fmt(c1 + c2 - g)}
    assert len({r['con'], r['s1'], r['s2'], r['s3']}) == 4
    return r
