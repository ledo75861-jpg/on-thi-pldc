# Đề 211 câu 30. Di sản H = nửa tài sản chung với P. Hàng thứ nhất: ông M, bà N (cha mẹ), P (vợ), X, Y (con): 5 người.
# Phương án sai: quên cha mẹ (chia 3), cộng cả nửa tài sản chung của P, 3C/32 (đề gốc, không ra từ cách tính nào).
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
    return {'C_t': so(C), 'ds': so(ds), 'suat': so(ds / n), 'chia_ba': so(ds / 3), 'cong_nua': so(ds + ds / n), 'sai_ba': so(C * 3 / 32)}
