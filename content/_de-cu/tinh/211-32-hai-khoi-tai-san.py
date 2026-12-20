# Đề 211 câu 32. Di sản ông An = nửa tài sản chung với bà Bích + nửa phần của ông trong khối với bà Lệ (phần đó có trong
# thời kỳ hôn nhân nên là tài sản chung với bà Bích, khoản 1 Điều 33 Luật HN&GĐ). Phương án sai: bỏ khối với bà Lệ,
# cộng nguyên hai khối, lấy nguyên nửa khối với bà Lệ.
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
    Cv, Ck = F(bt['C_vo']), F(bt['C_khac'])
    return {'Cv_t': so(Cv), 'Ck_t': so(Ck), 'nua_v': so(Cv / 2), 'nua_k': so(Ck / 2), 'tu_k': so(Ck / 4), 'ds': so(Cv / 2 + Ck / 4),
            'cong_hai': so(Cv + Ck), 'nua_ca': so(Cv / 2 + Ck / 2)}
