# Điều 55 khoản 1 điểm a: hai hình phạt cải tạo không giam giữ cộng lại, không quá 3 năm (36 tháng).
def nt(m):
    y, t = divmod(m, 12)
    if y and t:
        return f"{y} năm {t} tháng"
    return f"{y} năm" if y else f"{t} tháng"


def tinh(bt):
    a, b = bt['a'], bt['b']
    assert a + b > 36 and max(a, b) < 36
    r = {'chung': nt(36), 'cong': nt(a + b), 'cao': nt(max(a, b)), 'tb': nt((a + b) // 2)}
    assert (a + b) % 2 == 0 and len(set(r.values())) == 4
    return r
