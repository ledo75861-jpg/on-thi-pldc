# Điều 55 khoản 1 điểm b: 3 ngày cải tạo không giam giữ = 1 ngày tù, cộng với tù thành hình phạt chung.
# Điều 38 khoản 1: thời gian tạm giam trừ vào tù, 1 ngày = 1 ngày. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")

def tinh(bt):
    c, t, g = bt['c'], bt['t'], bt['g']
    assert c % 3 == 0 and 6 <= c <= 36 and 3 <= t <= 240 and g > 0
    chung = t + c // 3
    r = {'c_txt': fmt(c), 't_txt': fmt(t), 'g_txt': fmt(g), 'doi': fmt(c // 3), 'chung_txt': fmt(chung),
         'con': fmt(chung - g, True), 's1': fmt(chung, True), 's2': fmt(t + c - g, True), 's3': fmt(t - g, True)}
    assert len({r['con'], r['s1'], r['s2'], r['s3']}) == 4
    return r
