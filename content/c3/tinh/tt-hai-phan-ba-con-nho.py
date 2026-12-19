# Điều 644 + 651: di chúc cho người ngoài toàn bộ; hàng 1 có vợ, con chưa thành niên, con thành niên có khả năng lao động.
# Suất theo pháp luật = D/3; con chưa thành niên được 2/3 suất.
def tinh(bt):
    D = bt['D']
    assert D % 36 == 0
    suat = D // 3
    r = {'suat': suat, 'dung': 2 * suat // 3, 's1': suat, 's2': 0, 's3': 2 * (D // 4) // 3}
    assert len({r['dung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
