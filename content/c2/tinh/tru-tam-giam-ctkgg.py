# Điều 36 khoản 1: 1 ngày tạm giam = 3 ngày cải tạo không giam giữ. d ngày tạm giam (d chia hết cho 30) trừ 3d ngày = d/10 tháng.
def nt(m):
    y, t = divmod(m, 12)
    if y and t:
        return f"{y} năm {t} tháng"
    return f"{y} năm" if y else f"{t} tháng"


def tinh(bt):
    n, d = bt['n'], bt['d']
    assert d % 30 == 0
    k = d // 10
    r = {'con': nt(n - k), 'mot_mot': nt(n - d // 30), 'khong_tru': nt(n), 'cong': nt(n + k)}
    assert len(set(r.values())) == 4
    r['k'] = k
    return r
