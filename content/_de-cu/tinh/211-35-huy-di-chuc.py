# Đề 211 câu 35. Việt hủy di chúc: không có quyền hưởng (Điều 621 khoản 1 điểm d), không tính suất. Bà Hằng (vợ) được
# 2/3 một suất (hàng thứ nhất tính suất: bà Hằng, Minh, Tuấn), lấy từ Minh, Tuấn theo tỉ lệ di chúc.
# Phương án sai: D/6 (vẫn tính Việt), phần Tuấn trích khi vẫn tính Việt, 7D/60 (đề gốc, không ra từ cách tính nào).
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
    D, minh, tuan = F(bt['D']), F(bt['minh']), F(bt['tuan'])
    assert minh + tuan == D
    suat = D / 3
    hang = F(2, 3) * suat
    tru = hang * tuan / D
    return {'D_t': so(D), 'minh_t': so(minh), 'tuan_t': so(tuan), 'suat': so(suat), 'hang': so(hang), 'ti_le': f'{so(minh / tuan)}:1',
            'tru': so(tru), 'tuan_con': so(tuan - tru), 'sau': so(D / 6), 'tru_sai': so(F(2, 3) * D / 4 * tuan / D), 'bay': so(D * 7 / 60)}
