# Đề 211 câu 27. Di sản ông Vinh = nửa tài sản chung với bà Mỹ. Hàng thứ nhất: bà Mỹ (vợ lúc ông chết), Thành, Nguyệt
# (con ngoài giá thú); bà Dậu không phải vợ. Phương án sai: cả di sản, chia 2 bỏ sót Nguyệt, lấy cả tài sản chung chia 3.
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
    C, n = F(bt['C_vo']), bt['n']
    ds = C / 2
    return {'C_t': so(C), 'ds': so(ds), 'suat': so(ds / n), 'chia_hai': so(ds / 2), 'C_ba': so(C / 3)}
