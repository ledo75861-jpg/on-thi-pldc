# Đề 211 câu 37. Di chúc lập khi đã bị tuyên bố mất năng lực hành vi không hợp pháp (Điều 630 khoản 1 điểm a), chia theo
# pháp luật: bà Xuân (ly thân vẫn là vợ), Yến, Vũ; bà Hoa không phải vợ. Phương án sai: coi di chúc có hiệu lực chia đôi;
# coi di chúc có hiệu lực rồi bù 2/3 suất cho bà Xuân (phần mỗi người 7D/18, cả hai 7D/9).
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
    return {'D_t': so(D), 'suat': so(D / n), 'nua': so(D / 2), 'bu_mot': so(D * 7 / 18), 'bu_hai': so(D * 7 / 9)}
