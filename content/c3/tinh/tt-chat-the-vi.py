# Điều 652: cháu cũng chết trước thì chắt hưởng phần mà cha mẹ của chắt được hưởng.
# Đơn vị: triệu đồng.
def tinh(bt):
    D, m = bt['D'], bt['m']
    assert D % (2 * m) == 0 and D % (m + 1) == 0 and m >= 2
    r = {'nua': D // 2, 'dap': D // (2 * m), 's2': D // (m + 1), 's3': D // 2}
    assert len({r['dap'], r['s2'], r['s3']}) == 3
    return r
