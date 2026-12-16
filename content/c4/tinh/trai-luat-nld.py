# Điều 40 khoản 2 BLLĐ: nửa tháng lương + lương những ngày không báo trước. Đơn vị: triệu đồng.
from fractions import Fraction


def fmt(x):
    x = Fraction(x)
    return f'{float(x):.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def tinh(bt):
    L = Fraction(str(bt['luong']))
    ngay = Fraction(bt['n']) * Fraction(str(bt['d'])) / 1000
    nua = L / 2
    return {
        'nua': fmt(nua), 'ngay_tien': fmt(ngay), 'dung': fmt(nua + ngay),
        's1': fmt(ngay), 's2': fmt(nua), 's3': fmt(L + ngay),
    }
