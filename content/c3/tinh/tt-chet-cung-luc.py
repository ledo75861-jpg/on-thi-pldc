# Điều 619 + Điều 652: cha và con chết cùng thời điểm -> con không hưởng di sản của cha; cháu thế vị phần của con.
def tinh(bt):
    D = bt['D']
    assert D % 12 == 0
    r = {'dung': D // 2, 's1': 0, 's2': D // 3, 's3': D // 4}
    assert len(set(r.values())) == 4
    return r
