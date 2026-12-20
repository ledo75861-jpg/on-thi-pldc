# Điều 55 khoản 1 điểm a, b: ba tội xét xử cùng lần; cải tạo không giam giữ đổi 3 ngày = 1 ngày tù rồi cộng. Đơn vị: tháng.
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    s = f"{y} năm {mo} tháng" if y and mo else (f"{y} năm" if y else f"{mo} tháng")
    return s + (" tù" if tu else "")

def tinh(bt):
    t1, t2, c = bt['t1'], bt['t2'], bt['c']
    assert c % 3 == 0 and 6 <= c <= 36 and t1 <= 240 and t2 <= 240
    chung = min(t1 + t2 + c // 3, 360)
    r = {'t1_txt': fmt(t1), 't2_txt': fmt(t2), 'c_txt': fmt(c), 'doi': fmt(c // 3),
         'chung': fmt(chung, True), 's1': fmt(t1 + t2 + c, True), 's2': fmt(t1 + t2, True), 's3': fmt(t1 + t2 + 3 * c, True)}
    assert t1 + t2 + c // 3 <= 360 and len({r['chung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
