# Đề 232 câu 34. Đang chấp hành án lại phạm tội mới (Điều 56 khoản 2): phần còn lại của bản án trước + hình phạt tội mới,
# hình phạt chung không quá 30 năm tù (Điều 55 khoản 1 điểm a). Đơn vị năm. Khung: cướp tài sản khoản 4 Điều 168
# 18 đến 20 năm; cố ý gây thương tích Điều 134 khoản 4 (7 đến 14 năm) hoặc khoản 5 (12 đến 20 năm).
# Phương án sai: quên trừ phần đã chấp hành và quên trần, quên trần, tổng cộng thêm 1 năm (đề gốc, không có cách tính nào).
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
    tong = cu - da + moi
    assert tong > 30
    return {'cu_t': cu, 'da_t': da, 'moi_t': moi, 'con_cu': cu - da, 'tong': tong, 'chung': min(tong, 30), 'quen': cu + moi, 'them': tong + 1}
