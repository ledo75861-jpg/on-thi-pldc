# Điều 56 khoản 1: (BA1 + BA2) - thời gian đã chấp hành. Hỏi: phần còn phải chấp hành.
def tinh(bt):
    a, b, d = bt['a'], bt['b'], bt['d']
    r = {'con': a + b - d, 'quen_tru': a + b, 'tru_vao_moi': b - d, 'nang_hon': max(a, b)}
    assert len(set(r.values())) == 4
    return r
