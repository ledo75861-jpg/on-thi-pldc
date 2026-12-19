# Điều 56 khoản 1: tội phạm trước khi có bản án -> hình phạt chung theo Điều 55 (cộng, trần 30 năm),
# rồi trừ thời gian đã chấp hành. Hỏi phần còn phải chấp hành. Mọi biến thể đều vượt trần. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")


def tinh(bt):
    a, b, d = bt['a'], bt['b'], bt['d']
    assert 0 < d < a <= 240 and b <= 240 and a + b - d > 360
    r = {'a_txt': fmt(a), 'b_txt': fmt(b), 'd_txt': fmt(d), 'tong': fmt(a + b),
         'con': fmt(360 - d, True), 's1': fmt(a + b - d, True), 's2': fmt(360, True), 's3': fmt(b, True)}
    assert len({r['con'], r['s1'], r['s2'], r['s3']}) == 4
    return r
