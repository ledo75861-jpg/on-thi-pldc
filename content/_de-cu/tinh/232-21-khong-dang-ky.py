# Đề 232 câu 21. Bà Bé sống chung không đăng ký kết hôn nên không phải vợ, không thừa kế.
# Hàng thứ nhất: Như (con chung, 17 tuổi) và Lắm (con nuôi). Như là con chưa thành niên: 2/3 một suất (Điều 644).
# Phương án sai: cả suất, tính cả bà Bé (D/3 rồi 2/3), D/9 (đề gốc, không có cách tính theo luật).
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
    return {'D_t': so(D), 'suat': so(D / n), 'nhu': so(D / n * 2 / 3), 'ba_nguoi': so(D / 3 * 2 / 3), 'chin': so(D / 9)}
