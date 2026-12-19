# Điều 66 k2 HN&GĐ; Điều 612, 615 k1, 651 BLDS: chia đôi tài sản chung, di sản = nửa chung + riêng; trả nợ riêng của người chết từ di sản rồi chia đều.
# Người thừa kế: chồng và 2 con (3 người). Hỏi tổng tài sản của người chồng sau khi chia.
def tinh(bt):
    C, R, N = bt['C'], bt['R'], bt['N']
    assert C % 2 == 0
    nua = C // 2
    con = nua + R - N
    assert con % 3 == 0 and (nua + R) % 3 == 0 and (C + R - N) % 3 == 0
    suat = con // 3
    kq = {'nua': nua, 'ds': nua + R, 'con': con, 'suat': suat, 'dung': nua + suat,
          's1': nua + (nua + R) // 3, 's2': suat, 's3': (C + R - N) // 3}
    assert len({kq['dung'], kq['s1'], kq['s2'], kq['s3']}) == 4
    return kq
