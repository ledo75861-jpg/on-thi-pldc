# Điều 66 k2 HN&GĐ, Điều 612 BLDS: di sản = nửa tài sản chung + tài sản riêng CỦA NGƯỜI CHẾT; tài sản riêng của người còn sống không vào di sản.
# Người chết (vợ) không có tài sản riêng; chồng có tài sản riêng Rc. Người thừa kế: chồng, mẹ đẻ, 1 con (3 người).
def tinh(bt):
    C, Rc = bt['C'], bt['Rc']
    assert C % 6 == 0 and (C // 2 + Rc) % 3 == 0
    nua = C // 2
    kq = {'nua': nua, 'dung': nua // 3, 's1': (nua + Rc) // 3, 's2': C // 3, 's3': nua}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
