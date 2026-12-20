# Đề 232 câu 33. Xét xử cùng lần 2 tội (Điều 55): cải tạo không giam giữ đổi sang tù, 3 ngày = 1 ngày tù
# (tính theo tháng: 3 tháng cải tạo = 1 tháng tù), cộng lại, rồi trừ thời gian tạm giam (1 ngày = 1 ngày tù).
# Đơn vị tháng. Khung: trộm cắp khoản 1 Điều 173 cải tạo đến 3 năm; cướp tài sản Điều 168 (3 năm đến 20 năm).
# Phương án sai: hình phạt chung chưa trừ tạm giam, lấy tù trừ cải tạo, cộng thẳng cải tạo như tù rồi trừ tạm giam.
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
    ct, tu, tg = bt['ctkgg'], bt['tu'], bt['tam_giam']
    assert ct % 3 == 0 and 6 <= ct <= 36 and 36 <= tu <= 240
    chung = min(tu + ct // 3, 360)
    return {'ct_t': thang(ct), 'tu_t': thang(tu), 'tg_t': thang(tg), 'doi': thang(ct // 3), 'chung': thang(chung),
            'con': thang(chung - tg), 'tru': thang(tu - ct), 'cong_thang': thang(tu + ct - tg)}
