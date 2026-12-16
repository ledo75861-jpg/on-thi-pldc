# Điều 652 BLDS: cháu thế vị hưởng phần của cha/mẹ đã chết trước; các cháu chia đều. Người để lại di sản có 2 con.
def tinh(bt):
    D, m = bt['D'], bt['m']
    assert D % (2 * m) == 0 and D % (m + 1) == 0 and D % m == 0
    kq = {'dung': D // (2 * m), 's1': D // 2, 's2': D // (m + 1), 's3': D // m, 'nua': D // 2, 'm1': m + 1}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
