# Đề 211 câu 29. Tân (con nuôi = con đẻ) chết cùng thời điểm ông Mao: My thế vị (Điều 652). Hàng thứ nhất: Sang, Duy,
# Tân (My). Phương án sai: bỏ Tân (chia 2), cho Xuyến (con dâu) một nửa phần của Tân, vừa tính Xuyến vừa tách My.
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
    return {'D_t': so(D), 'suat': so(D / 3), 'chia_hai': so(D / 2), 'chia_bon': so(D / 4), 'nua_suat': so(D / 6)}
