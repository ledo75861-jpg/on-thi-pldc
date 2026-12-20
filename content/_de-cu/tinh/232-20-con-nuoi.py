# Đề 232 câu 20. Bà Hiền để lại D, di chúc cho Hân toàn bộ. Hàng thứ nhất: Hân, Hoan, Tuấn (con nuôi = con đẻ).
# Tuấn 15 tuổi là con chưa thành niên: hưởng 2/3 một suất theo pháp luật (Điều 644). Hoan đã thành niên, có khả năng lao động: không.
# Phương án sai: bù cả cho Hoan, cho Tuấn đủ một suất, quên Tuấn.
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
    D, n = F(bt['D']), bt['n']
    suat = D / n
    tuan = suat * 2 / 3
    return {'D_t': so(D), 'suat': so(suat), 'tuan': so(tuan), 'han': so(D - tuan), 'han_hai': so(D - 2 * tuan), 'han_suat': so(D - suat)}
