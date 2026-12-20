# Điều 643 k2 a: di chúc cho người con chết cùng thời điểm không có hiệu lực; chia theo pháp luật, cháu thế vị phần của cha (Điều 652).
# Đơn vị: triệu đồng.
def tinh(bt):
    D, m = bt['D'], bt['m']
    assert D % (2 * m) == 0 and D % m == 0 and D % (m + 1) == 0 and m >= 2
    r = {'nua': D // 2, 'dap': D // (2 * m), 's2': D // m, 's3': D // (m + 1)}
    assert len({r['dap'], r['s2'], r['s3']}) == 3
    return r
