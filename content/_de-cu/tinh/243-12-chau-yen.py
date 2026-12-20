# Đề 243 câu 12. Di sản ông Nam = nửa tài sản chung. Phần di chúc cho Huy (chết cùng thời điểm) và phần chưa định đoạt
# chia theo pháp luật (Điều 650 khoản 2) cho bà Hiền, Khánh, Oanh (thế vị Huy, Điều 652). Khánh nhận di chúc + một suất,
# là tài sản riêng; năm 2022 di sản Khánh = phần đó + nửa tài sản chung với Mi, chia 4: Mi, Xuân, Yến, bà Hiền (mẹ).
# Phương án sai: quên Oanh thế vị (chia 2), quên bà Hiền ở hàng thứ nhất của Khánh (chia 3), chỉ lấy 60 triệu theo di chúc.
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
    C_nam, C_khanh = F(bt['C_nam']), F(bt['C_khanh'])
    hien, khanh, huy = 90, 60, 60
    ds_nam = C_nam / 2
    theo_pl = ds_nam - hien - khanh
    suat = theo_pl / 3
    assert hien + suat >= F(2, 3) * (ds_nam / 3)
    khanh_nhan = khanh + suat
    ds_khanh = khanh_nhan + C_khanh / 2
    quen_the_vi = (khanh + theo_pl / 2 + C_khanh / 2) / 4
    return {'C_nam_t': so(C_nam), 'C_k_t': so(C_khanh), 'ds_nam': so(ds_nam), 'theo_pl': so(theo_pl), 'chua_dinh_doat': so(theo_pl - huy),
            'suat': so(suat), 'khanh_nhan': so(khanh_nhan), 'nua_k': so(C_khanh / 2), 'ds_khanh': so(ds_khanh), 'yen': so(ds_khanh / 4),
            'chia_ba': so(ds_khanh / 3), 'quen_the_vi': so(quen_the_vi)}
