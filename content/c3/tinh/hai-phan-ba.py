# Điều 644 khoản 1 BLDS: 2/3 suất theo pháp luật. Hàng thứ nhất có 4 người (vợ, 2 con chưa thành niên, 1 con thành niên khỏe).
def tinh(bt):
    D = bt['D']
    assert D % 36 == 0
    kq = {'dung': D // 6, 's1': D // 4, 's2': 2 * D // 9, 's3': 2 * D // 3, 'suat': D // 4}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
