# Định dạng "x năm y tháng tù" (1 năm = 12 tháng).
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    if y and mo: s = f"{y} năm {mo} tháng"
    elif y: s = f"{y} năm"
    else: s = f"{mo} tháng"
    return s + (" tù" if tu else "")


TRAN = 360  # 30 năm = 360 tháng (Điều 55 khoản 1 điểm a)
# Phân loại tội phạm theo mức cao nhất của khung (Điều 9 BLHS): đến 3 / đến 7 / đến 15 / trên 15.
TEN = ['Tội phạm ít nghiêm trọng', 'Tội phạm nghiêm trọng', 'Tội phạm rất nghiêm trọng', 'Tội phạm đặc biệt nghiêm trọng']
KHOANG = ['đến 03 năm tù', 'trên 03 đến 07 năm tù', 'trên 07 đến 15 năm tù', 'trên 15 đến 20 năm tù']


def bac(n):
    return 0 if n <= 3 else 1 if n <= 7 else 2 if n <= 15 else 3


def tinh(bt):
    d = bac(bt['b'])
    t = bac(bt['a'])           # lỗi: nhìn mức thấp nhất
    con = [i for i in range(4) if i not in (d, t)]
    assert t != d and len(con) == 2
    return {
        'dung': TEN[d], 's1': TEN[t], 's2': TEN[con[0]], 's3': TEN[con[1]],
        'khoang_dung': KHOANG[d], 'khoang_s1': KHOANG[t],
        'khoang_s2': KHOANG[con[0]], 'khoang_s3': KHOANG[con[1]],
    }
