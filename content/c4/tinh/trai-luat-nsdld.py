# Điều 41 khoản 1 BLLĐ: trả thêm ít nhất 02 tháng tiền lương theo hợp đồng. Đơn vị: triệu đồng.
from fractions import Fraction


def fmt(x):
    x = Fraction(x)
    return f'{float(x):.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def tinh(bt):
    L = Fraction(str(bt['luong']))
    return {'dung': fmt(2 * L), 's1': fmt(L), 's2': fmt(3 * L), 's3': fmt(L / 2)}
