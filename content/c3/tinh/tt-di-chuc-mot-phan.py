# Điều 650 k2 a: phần không được định đoạt trong di chúc chia theo pháp luật; người được di chúc cho vẫn là người thừa kế theo pháp luật của phần đó.
# Đơn vị: triệu đồng.
def tinh(bt):
    D, x, n = bt['D'], bt['x'], bt['n']
    assert (D - x) % (n + 1) == 0 and D % (n + 1) == 0
    con = (D - x) // (n + 1)
    r = {'con_lai': D - x, 'nguoi': n + 1, 'moi': con, 'dap': x + con, 's1': x, 's2': D // (n + 1), 's3': con}
    assert len({r['dap'], r['s1'], r['s2'], r['s3']}) == 4
    return r
