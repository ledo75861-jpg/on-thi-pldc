# Điều 55 khoản 2 điểm a: phạt tiền (hình phạt bổ sung) của hai tội được cộng lại. Tù dài hơn ở tội 1 (a > b), tiền phạt ở tội 1 ít hơn (x < y).
def tinh(bt):
    x, y = bt['x'], bt['y']
    assert bt['a'] > bt['b'] and x < y and (x + y) % 2 == 0
    r = {'chung': x + y, 'toi_nang': x, 'cao': y, 'tb': (x + y) // 2}
    assert len(set(r.values())) == 4
    return r
