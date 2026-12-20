# Điều 613, 611: con còn sống lúc mở thừa kế thì được hưởng; con chết sau đó thì phần của con thành di sản của con, chia cho hàng thứ nhất của con (vợ và các con).
# Đơn vị: triệu đồng.
def tinh(bt):
    D, n, k = bt['D'], bt['n'], bt['k']
    assert D % (n * (k + 1)) == 0 and D % (n + 1) == 0
    r = {'phan': D // n, 'dap': D // (n * (k + 1)), 's2': D // n, 's3': D // (n + 1), 'nguoi': k + 1}
    assert len({r['dap'], r['s2'], r['s3']}) == 3
    return r
