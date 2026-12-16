# Điều 56 khoản 2: (BA1 - thời gian đã chấp hành) + BA2. Hỏi: hình phạt chung.
def tinh(bt):
    a, b, d = bt['a'], bt['b'], bt['d']
    r = {'chung': a - d + b, 'quen_tru': a + b, 'chi_cu': a - d, 'chi_moi': b}
    assert len(set(r.values())) == 4
    return r
