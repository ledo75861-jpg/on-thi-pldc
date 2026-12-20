# Đề 211 câu 38. Di chúc miệng còn hiệu lực (chết trong 3 tháng). Ông Tài (chồng) được ít nhất 2/3 một suất theo pháp
# luật (Điều 644): hàng thứ nhất ông Tài, Hạ, Thu. Di chúc cho ông ít hơn nên được bù lên 2/3 suất.
# Phương án sai: chia theo pháp luật (cả suất), 2/3 tài sản chung (đề gốc, không ra từ cách tính nào), cả di sản.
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
    C, tai_dc = F(bt['C']), F(bt['tai_dc'])
    ds = C / 2
    suat = ds / 3
    hai_ba = F(2, 3) * suat
    assert tai_dc < hai_ba
    return {'C_t': so(C), 'tai_dc_t': so(tai_dc), 'ds': so(ds), 'suat': so(suat), 'tai': so(max(tai_dc, hai_ba)), 'hai_ba_c': so(C * 2 / 3)}
