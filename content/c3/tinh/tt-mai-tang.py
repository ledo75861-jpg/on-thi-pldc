# Điều 658 khoản 1: chi phí mai táng thanh toán trước từ di sản, phần còn lại chia đều hàng 1 (vợ và 2 con).
def tinh(bt):
    D, m = bt['D'], bt['m']
    con = D - m
    assert con % 6 == 0 and D % 3 == 0
    r = {'con_lai': con, 'dung': con // 3, 's1': D // 3, 's2': D // 3 - m, 's3': con // 2}
    assert len({r['dung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
