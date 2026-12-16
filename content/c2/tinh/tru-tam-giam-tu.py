# Điều 38 khoản 1: 1 ngày tạm giam = 1 ngày tù. Hỏi phần tù còn phải chấp hành (tính theo tháng).
def nt(m):
    y, t = divmod(m, 12)
    if y and t:
        return f"{y} năm {t} tháng"
    return f"{y} năm" if y else f"{t} tháng"


def tinh(bt):
    n, m = bt['n'] * 12, bt['m']
    r = {'con': nt(n - m), 'cong': nt(n + m), 'nhan3': nt(n - 3 * m), 'khong_tru': nt(n)}
    assert n - 3 * m > 0 and len(set(r.values())) == 4
    return r
