# Đề 232 câu 35. Đang hưởng án treo mà bị xét xử về tội thực hiện trước đó: buộc chấp hành hình phạt tù của bản án
# cho hưởng án treo và tổng hợp với hình phạt tội mới xét xử (Điều 56 khoản 1, Điều 55). Thời gian thử thách không trừ.
# Đơn vị năm. Án treo: phạt tù không quá 3 năm, thử thách 1 đến 5 năm (Điều 65).
# Phương án sai: không tổng hợp, lấy thời gian thử thách thay mức án, đảo mức án hai tội.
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
    x, tt, da, y = bt['x'], bt['tt'], bt['da'], bt['y']
    assert x <= 3 and 1 <= tt <= 5 and da < tt and tt != x and x != y
    return {'x_t': x, 'tt_t': tt, 'da_t': da, 'y_t': y, 'chung': x + y, 'lay_tt': tt + y}
