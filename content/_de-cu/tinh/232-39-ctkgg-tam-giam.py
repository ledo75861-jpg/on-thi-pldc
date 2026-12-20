# Đề 232 câu 39. Bản án 1: ct tháng cải tạo không giam giữ, trước đó tạm giam tg1 tháng (1 ngày tạm giam = 3 ngày cải tạo,
# Điều 36 khoản 1), rồi chấp hành da_ct tháng tới khi phạm tội mới. Bản án 2 (tội mới, Điều 56 khoản 2):
# phần cải tạo còn lại đổi sang tù (3 ngày = 1 ngày tù), cộng tu tháng tù, trừ tg2 tháng tạm giam của vụ sau.
# Khung: trộm cắp khoản 1 Điều 173 cải tạo đến 3 năm; cướp giật khoản 1 Điều 171 tù 1 đến 5 năm.
# Phương án sai: quên trừ hai lần tạm giam và phần đã chấp hành (tu + ct/3), quên trừ tạm giam vụ sau.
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

CHU = {1: 'Một', 2: 'Hai', 3: 'Ba', 4: 'Bốn', 5: 'Năm', 6: 'Sáu'}

def cong_thang(ngay, thang_them):  # ngày dạng (ngày, tháng, năm), luôn mùng 1
    d, m, y = ngay
    m += thang_them
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return f'{d}/{m}/{y}'

def tinh(bt):
    ct, tg1, da_ct, tu, tg2 = bt['ct'], bt['tg1'], bt['da_ct'], bt['tu'], bt['tg2']
    assert 6 <= ct <= 36 and 12 <= tu <= 60
    con_ct = ct - tg1 * 3 - da_ct
    assert con_ct % 3 == 0 and con_ct > 0
    chung = tu + con_ct // 3
    d1 = cong_thang((1, 7, 2009), tg1)
    d2 = cong_thang((1, 7, 2009), tg1 + da_ct)
    return {'tg1_chu': CHU[tg1], 'tg2_chu': CHU[tg2], 'd1': d1, 'd2': d2, 'ct_t': ct, 'tu_t': thang(tu), 'tg1_t': tg1, 'tg2_t': tg2,
            'tg1x3': tg1 * 3, 'da_t': da_ct, 'con_ct': con_ct, 'doi': con_ct // 3, 'chung': thang(chung), 'con': thang(chung - tg2),
            'quen_het': thang(tu + ct // 3), 'quen_tg2': thang(chung)}
