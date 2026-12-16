# Điều 27 khoản 2: mức cao nhất của khung -> loại tội -> thời hiệu 5/10/15/20 năm, tính từ ngày phạm tội (ngày 15/6).
def loai(m):
    return 0 if m <= 3 else 1 if m <= 7 else 2 if m <= 15 else 3


def tinh(bt):
    sh = [5, 10, 15, 20]
    d = loai(bt['max'])
    con = [s for i, s in enumerate(sh) if i != d]
    n = bt['nam']
    r = {'het': n + sh[d], 's1': n + con[0], 's2': n + con[1], 's3': n + con[2]}
    assert len(set(r.values())) == 4
    return r
