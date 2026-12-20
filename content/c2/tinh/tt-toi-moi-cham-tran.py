# Điều 56 khoản 2: phần chưa chấp hành của bản án trước + hình phạt tội mới, theo Điều 55 (trần 30 năm). Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")

def tinh(bt):
    a, d, b = bt['a'], bt['d'], bt['b']
    assert a <= 240 and b <= 240 and 0 < d < a
    con_lai = a - d; tong = con_lai + b; chung = min(tong, 360)
    r = {'a_txt': fmt(a), 'd_txt': fmt(d), 'b_txt': fmt(b), 'con_lai': fmt(con_lai), 'tong': fmt(tong),
         'buoc_tran': 'vượt 30 năm nên hạ xuống 30 năm' if tong > 360 else 'không vượt 30 năm nên giữ nguyên',
         'chung': fmt(chung, True), 's1': fmt(a + b, True), 's2': fmt(b, True), 's3': fmt(con_lai, True)}
    assert len({r['chung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
