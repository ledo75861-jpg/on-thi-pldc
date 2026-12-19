# Điều 65 khoản 5 + Điều 56 khoản 2: phạm tội mới trong thời gian thử thách -> chấp hành án tù của bản án treo
# (chưa chấp hành ngày nào) cộng với hình phạt tội mới. Thời gian thử thách đã qua không được trừ. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")


def tinh(bt):
    a, T, x, b = bt['a'], bt['T'], bt['x'], bt['b']
    assert a <= 36 and 12 <= T <= 60 and 0 < x < T and a + b - x > 0
    r = {'a_txt': fmt(a), 'T_txt': fmt(T), 'x_txt': fmt(x), 'b_txt': fmt(b),
         'chung': fmt(a + b, True), 's1': fmt(b, True), 's2': fmt(a + b - x, True), 's3': fmt(a, True)}
    assert len({r['chung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
