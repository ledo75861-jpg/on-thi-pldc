# Điều 132 khoản 1 BLDS: thời hiệu 02 năm kể từ ngày người bị lừa dối biết hoặc phải biết.
def _cong(ngay, n):
    d, m, y = map(int, ngay.split('/'))
    return '{:02d}/{:02d}/{}'.format(d, m, y + n)
def tinh(bt):
    ngay = bt['ngay']
    return {'dung': _cong(ngay, 2), 's1': _cong(ngay, 1), 's2': _cong(ngay, 3), 's3': _cong(ngay, 5)}
