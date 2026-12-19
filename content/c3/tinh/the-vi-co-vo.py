# Điều 651, 652 BLDS: người chết còn vợ và 2 con, một con chết trước có m con thế vị; các cháu chia đều phần của cha/mẹ mình.
def tinh(bt):
    D, m = bt['D'], bt['m']
    assert D % (3 * m) == 0 and D % (m + 2) == 0 and D % (2 * m) == 0
    kq = {'dung': D // (3 * m), 's1': D // 3, 's2': D // (m + 2), 's3': D // (2 * m), 'suat': D // 3, 'k2': m + 2}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
