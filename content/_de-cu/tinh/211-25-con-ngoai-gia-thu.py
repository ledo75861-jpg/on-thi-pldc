# Đề 211 câu 25. Di sản ông Vinh = nửa tài sản chung với bà Ngọc. Hàng thứ nhất: bà Ngọc, Minh, Nga, Bình (con ngoài giá
# thú vẫn là con đẻ); chị Ly không phải vợ. Phương án sai: 5C/36 (đề gốc, không ra từ cách tính nào), lấy cả tài sản chung
# chia 4, cho rằng con ngoài giá thú không được hưởng.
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
    return {'C_t': so(C), 'ds': so(ds), 'suat': so(ds / n), 'sai_nam': so(C * 5 / 36), 'C_bon': so(C / 4)}
