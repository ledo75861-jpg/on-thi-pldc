# Đề 211 câu 12. Phạm tội mới khi đang chấp hành án (Điều 56 khoản 2): phần chưa chấp hành + hình phạt tội mới,
# hình phạt chung không quá 30 năm (Điều 55 khoản 1 điểm a). Đơn vị năm. Khung: cướp tài sản khoản 4 Điều 168
# 18 đến 20 năm; cố ý gây thương tích Điều 134 khoản 4 (7 đến 14 năm) hoặc khoản 5 (12 đến 20 năm).
# Phương án sai: trần cộng phần đã chấp hành, quên trừ và quên trần, quên trần.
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
    cu, da, moi = bt['cu'], bt['da'], bt['moi']
    assert 18 <= cu <= 20 and 7 <= moi <= 20
    cong = cu - da + moi
    assert cong > 30
    return {'cu_t': cu, 'da_t': da, 'moi_t': moi, 'con_cu': cu - da, 'cong': cong, 'chung': min(cong, 30), 'tran_cong': 30 + da, 'quen': cu + moi}
