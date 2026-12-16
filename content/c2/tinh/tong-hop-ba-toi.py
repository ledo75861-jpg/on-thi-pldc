# Điều 55 khoản 1 điểm a: ba hình phạt tù cùng loại cộng lại (không quá 30 năm). Dùng tháng.
def nt(m):
    y, t = divmod(m, 12)
    if y and t:
        return f"{y} năm {t} tháng"
    return f"{y} năm" if y else f"{t} tháng"


def tinh(bt):
    t = bt['a'] + bt['b'] + bt['c']
    assert t < 30 * 12
    cao = max(bt['a'], bt['b'], bt['c'])
    r = {'chung': nt(t), 'cao': nt(cao), 'hai': nt(t - min(bt['a'], bt['b'], bt['c'])), 'tb': nt(t // 3)}
    assert t % 3 == 0 and len(set(r.values())) == 4
    return r
