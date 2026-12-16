# Điều 195 khoản 2, 3 BLTTDS: thụ lý khi nộp biên lai tạm ứng án phí; hạn nộp 07 ngày kể từ ngày nhận giấy báo.
def _cong(ngay, n):
    d, m = map(int, ngay.split('/'))
    lim = {1:31,2:28,3:31,4:30,5:31,6:30,7:31,8:31,9:30,10:31,11:30,12:31}[m]
    d += n
    while d > lim:
        d -= lim
        m = m % 12 + 1
        lim = {1:31,2:28,3:31,4:30,5:31,6:30,7:31,8:31,9:30,10:31,11:30,12:31}[m]
    return '{:02d}/{:02d}'.format(d, m)
def tinh(bt):
    assert len({bt['d1'], bt['d2'], bt['d3'], _cong(bt['d2'], 7)}) == 4
    return {'d4': _cong(bt['d2'], 7)}
