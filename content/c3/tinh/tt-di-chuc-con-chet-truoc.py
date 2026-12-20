# Điều 643 k2 a, Điều 650 k2 c: phần di chúc cho người con chết trước không có hiệu lực, chia theo pháp luật cho con còn sống và các cháu thế vị (Điều 652).
# Đơn vị: triệu đồng.
def tinh(bt):
    D, m = bt['D'], bt['m']
    assert D % 4 == 0 and D % (2 * (1 + m)) == 0 and m >= 2
    r = {'nua': D // 2, 'tu': D // 4, 'dap': D // 2 + D // 4, 's1': D // 2, 's2': D, 's3': D // 2 + D // (2 * (1 + m))}
    assert len({r['dap'], r['s1'], r['s2'], r['s3']}) == 4
    return r
