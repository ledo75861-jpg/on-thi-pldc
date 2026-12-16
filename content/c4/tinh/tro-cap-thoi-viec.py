# Điều 46 BLLĐ: mỗi năm làm việc được nửa tháng lương; thời gian tính = tổng thời gian trừ thời gian tham gia BHTN.
from fractions import Fraction


def fmt(x):
    x = Fraction(x)
    return f'{float(x):.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def tinh(bt):
    L = Fraction(str(bt['luong']))
    tinh_nam = bt['nam'] - bt['bhtn']
    assert tinh_nam > 0
    return {
        'nam_tinh': tinh_nam,
        'dung': fmt(tinh_nam * L / 2),
        's1': fmt(bt['nam'] * L / 2),      # quên trừ thời gian bảo hiểm thất nghiệp
        's2': fmt(tinh_nam * L),           # nhầm một tháng lương mỗi năm
        's3': fmt(bt['bhtn'] * L / 2),     # chỉ tính thời gian bảo hiểm thất nghiệp
    }
