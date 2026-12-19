# Điều 66 khoản 2 Luật HN&GĐ: chia đôi tài sản chung trước; di sản = nửa của người chết + tài sản riêng của người chết (Điều 612 BLDS).
# Điều 651 BLDS: người cùng hàng hưởng bằng nhau. Đầu vào: C (tài sản chung), R (tài sản riêng của người chết), n (số người cùng hàng, gồm vợ hoặc chồng).
def tinh(bt):
    C, R, n = bt['C'], bt['R'], bt['n']
    assert C % 2 == 0
    nua = C // 2
    ds = nua + R
    assert ds % n == 0
    suat = ds // n
    kq = {
        'nua': nua,
        'ds': ds,
        'suat': suat,
        'vo_tong': nua + suat,
        'tong': C + R,
        'ca': (C + R) // n if (C + R) % n == 0 else None,
    }
    if kq['ca'] is None:
        del kq['ca']
    if n > 2 and ds % (n - 1) == 0:
        kq['hai'] = ds // (n - 1)
    return kq
