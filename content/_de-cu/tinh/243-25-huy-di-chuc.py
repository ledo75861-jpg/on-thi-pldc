# Đề 243 câu 25. Việt hủy di chúc nên không có quyền hưởng (Điều 621 khoản 1 điểm d), không tính suất. Bà Hằng (vợ)
# được 2/3 một suất theo pháp luật (Điều 644): hàng thứ nhất tính suất gồm bà Hằng, Minh, Tuấn. Phần bù lấy từ Minh,
# Tuấn theo tỉ lệ di chúc. Phương án sai: 7D/60 (đề gốc, không ra từ cách tính nào), phần Tuấn trích khi vẫn tính Việt
# (2/3 của D/4, nhân tỉ lệ của Tuấn), D/6 (vẫn tính Việt vào số suất).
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
    hang_sai = F(2, 3) * D / 4
    return {'D_t': so(D), 'minh_t': so(minh), 'tuan_t': so(tuan), 'suat': so(suat), 'hang': so(hang), 'ti_le': f'{int(minh / tuan)}:1' if minh % tuan == 0 else f'{so(minh)}:{so(tuan)}',
            'tru': so(tru), 'tuan_con': so(tuan - tru), 'bay': so(D * 7 / 60), 'tru_sai': so(hang_sai * tuan / D), 'sau': so(D / 6)}
