# Đề 232 câu 12. Di sản ông Tài = tài sản riêng + nửa tài sản chung. Di chúc cho tổ chức từ thiện toàn bộ.
# Bà Hoa (vợ) thuộc diện không phụ thuộc nội dung di chúc: 2/3 một suất theo pháp luật (Điều 644).
# Hàng thứ nhất: bà Hoa và 2 con (đề không nêu cha mẹ ông Tài nên coi như không còn).
# Phương án sai: cả suất, nửa tài sản chung của bà Hoa, nửa tài sản chung cộng phần thừa kế.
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
    R, C, n = F(bt['R']), F(bt['C']), bt['n']
    ds = R + C / 2
    suat = ds / n
    hoa = suat * 2 / 3
    return {'R_t': so(R), 'C_t': so(C), 'ds': so(ds), 'suat': so(suat), 'hoa': so(hoa), 'nua_c': so(C / 2), 'cong': so(C / 2 + hoa)}
