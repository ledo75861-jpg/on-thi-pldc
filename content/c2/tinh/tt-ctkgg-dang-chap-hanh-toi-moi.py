# Điều 56 khoản 2 + Điều 55 khoản 1 điểm b: phần cải tạo không giam giữ chưa chấp hành đổi 3:1 ra tù,
# cộng tù của tội mới; trừ thời gian tạm giam vì tội mới (Điều 38 khoản 1, 1 ngày = 1 ngày tù). Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")

def tinh(bt):
    c, x, t, g = bt['c'], bt['x'], bt['t'], bt['g']
    assert 6 <= c <= 36 and 0 < x < c and (c - x) % 3 == 0 and c % 3 == 0 and g > 0
    doi = (c - x) // 3; chung = t + doi
    r = {'c_txt': fmt(c), 'x_txt': fmt(x), 't_txt': fmt(t), 'g_txt': fmt(g), 'con_ct': fmt(c - x), 'doi': fmt(doi),
         'chung_txt': fmt(chung), 'con': fmt(chung - g, True), 's1': fmt(t + c // 3 - g, True),
         's2': fmt(chung, True), 's3': fmt(t + (c - x) - g, True)}
    assert len({r['con'], r['s1'], r['s2'], r['s3']}) == 4
    return r
