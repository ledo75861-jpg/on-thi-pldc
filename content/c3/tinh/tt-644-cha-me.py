# Điều 644: cha, mẹ, vợ không được di chúc cho hưởng vẫn nhận 2/3 suất thừa kế theo pháp luật; suất tính trên toàn bộ hàng thứ nhất (cha, mẹ, vợ và n con).
# Đơn vị: triệu đồng.
def tinh(bt):
    D, n = bt['D'], bt['n']
    k = n + 3
    assert D % (3 * k) == 0 and D % 9 == 0
    r = {'k': k, 'suat': D // k, 'dap': 2 * D // (3 * k), 's1': D // k, 's2': 2 * D // 9}
    assert len({r['dap'], r['s1'], r['s2']}) == 3
    return r
