# Đề 211 câu 31. Ông Mẫn (cha ông Vỹ) không được cho theo di chúc: 2/3 một suất theo pháp luật (Điều 644 khoản 1 điểm a).
# Hàng thứ nhất tính suất: ông Mẫn, Tú, Duy (bà Kim đã mất). Phần bù lấy từ Tú, Duy theo tỉ lệ di chúc.
# Phương án sai: phần Tú phải trích, lấy phần Duy phải trích trừ vào Tú, 7D/18 (đề gốc, không ra từ cách tính nào).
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
    D, tu, duy = F(bt['D']), F(bt['tu']), F(bt['duy'])
    assert tu + duy == D
    suat = D / 3
    man = F(2, 3) * suat
    tru_tu = man * tu / D
    tru_duy = man * duy / D
    ti = tu / duy
    return {'D_t': so(D), 'tu_t': so(tu), 'duy_t': so(duy), 'suat': so(suat), 'man': so(man), 'ti_le': f'{so(ti)}:1',
            'tru_tu': so(tru_tu), 'tru_duy': so(tru_duy), 'tu_con': so(tu - tru_tu), 'tru_nham': so(tu - tru_duy), 'sai_bay': so(D * 7 / 18)}
