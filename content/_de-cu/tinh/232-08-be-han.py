# Đề 232 câu 8. Hân 14 tuổi không được lập di chúc (Điều 625: từ đủ 15 tuổi), chia theo pháp luật.
# Hàng thứ nhất: cha (ông Nam) và mẹ (bà An); ông Nam bỏ rơi con nên không được quyền hưởng (Điều 621 khoản 1 điểm b).
# Phương án sai: quên Điều 621 (chia đôi), chia 1/3 - 2/3 (đề gốc, không căn cứ), Nhà nước nhận.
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
    hang_nhat = ['Nam', 'An']
    con = [x for x in hang_nhat if x != 'Nam']
    return {'D_t': tien(D), 'an': tien(D / len(con)), 'nua': tien(D / 2), 'mot_ba': tien(D / 3), 'hai_ba': tien(D * 2 / 3)}
