# Lương thử việc ít nhất bằng 85% mức lương công việc (Điều 26 BLLĐ). Đơn vị: triệu đồng, hiển thị dấu phẩy.
from fractions import Fraction


def fmt(x):
    x = Fraction(x)
    s = f'{float(x):.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def tinh(bt):
    L = Fraction(str(bt['luong']))
    return {
        'dung': fmt(L * Fraction(85, 100)),
        's80': fmt(L * Fraction(80, 100)),
        's90': fmt(L * Fraction(90, 100)),
        's100': fmt(L),
    }
