# Điều 651 BLDS: người thừa kế cùng hàng hưởng phần bằng nhau. Hàng thứ nhất: vợ, mẹ đẻ và n con.
def tinh(bt):
    D, n = bt['D'], bt['n']
    k = n + 2
    assert D % k == 0 and D % n == 0 and D % (n + 3) == 0 and D % 2 == 0
    kq = {'dung': D // k, 's1': D // n, 's2': D // (n + 3), 's3': D // 2, 'k': k, 'k3': n + 3}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
