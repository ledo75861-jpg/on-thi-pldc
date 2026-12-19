# Điều 651, 653 BLDS: hàng thứ nhất gồm vợ, chồng, cha mẹ đẻ, cha mẹ nuôi, con đẻ, con nuôi; cùng hàng hưởng bằng nhau.
# Mẹ chồng không thuộc hàng thừa kế của con dâu. Người chết còn chồng, cha đẻ và n con (có một con nuôi).
def tinh(bt):
    D, n = bt['D'], bt['n']
    k = n + 2
    assert D % k == 0 and D % (n + 3) == 0 and D % n == 0 and D % (2 * k) == 0
    kq = {'dung': D // k, 's1': D // (n + 3), 's2': D // (2 * k), 's3': D // n, 'k': k, 'k3': n + 3}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
