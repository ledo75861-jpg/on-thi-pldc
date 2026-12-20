# Đề 211 câu 28. Ông Nam chết trước: di sản chia 4 (bà Linh, Bình, Chi, Mai). Bình chết sau: phần nhận từ ông Nam là di
# sản của Bình, chia 4: Hoa, Duy, Duyên, bà Linh (mẹ). Phương án sai: bỏ sót bà Linh (chia 3), chia 2, chưa chia tiếp.
from fractions import Fraction as F

def so(x):
    x = F(x)
    if (x * 1000).denominator == 1:
        s = f'{float(x):.3f}'.rstrip('0').rstrip('.')
    else:
        s = f'{float(x):.1f}'
    return s.replace('.', ',')

def tien(x):  # x: triệu đồng
    x = F(x)
    if x >= 1000:
        t, r = divmod(x, 1000)
        if r == 0: return f'{t} tỷ'
        if r % 100 == 0: return f'{t},{int(r // 100)} tỷ'
        return f'{t} tỷ {so(r)} triệu'
    return f'{so(x)} triệu'

def thang(t):  # t tháng -> "X năm Y tháng"
    t = int(t)
    n, th = divmod(t, 12)
    return ' '.join(x for x in [f'{n} năm' if n else '', f'{th} tháng' if th else ''] if x) or '0 tháng'

def nguyen(x):  # bắt buộc số nguyên (đơn vị tháng, năm)
    assert F(x).denominator == 1, x
    return int(x)

def tinh(bt):
    D = F(bt['D'])
    s1 = D / 4
    return {'D_t': so(D), 'binh': so(s1), 'hoa': so(s1 / 4), 'chia_ba': so(s1 / 3), 'chia_hai': so(s1 / 2)}
