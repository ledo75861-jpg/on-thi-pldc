# Điều 70 khoản 2: tù đến 5 năm: 2 năm; trên 5 đến 15 năm: 3 năm; trên 15 năm: 5 năm. (1 năm cho cảnh cáo, phạt tiền, cải tạo, án treo.)
def tinh(bt):
    n = bt['n']
    d = 2 if n <= 5 else 3 if n <= 15 else 5
    con = [x for x in (1, 2, 3, 5) if x != d]
    r = {'dung': d, 's1': con[0], 's2': con[1], 's3': con[2]}
    assert len(set(r.values())) == 4
    return r
