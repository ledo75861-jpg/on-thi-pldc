# Đề 243 câu 33. Bị xét xử về tội phạm trước khi có bản án đang chấp hành (Điều 56 khoản 1): cộng hai bản án,
# hình phạt chung tù có thời hạn không quá 30 năm (Điều 55); phần đã chấp hành trừ vào thời hạn chấp hành, không trừ
# vào hình phạt chung. Đơn vị năm. Khung: giết người khoản 1 Điều 123 có tù 12 đến 20 năm; mua bán trái phép chất ma túy
# khoản 2 Điều 251 tù 7 đến 15 năm. Phương án sai: lấy tổng trừ phần đã chấp hành, quên trần, phần còn phải chấp hành.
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
    assert 12 <= cu <= 20 and 7 <= moi <= 15 and cu + moi > 30
    chung = min(cu + moi, 30)
    return {'cu_t': cu, 'da_t': da, 'moi_t': moi, 'tong': cu + moi, 'chung': chung, 'con': chung - da, 'tong_tru': cu + moi - da}
