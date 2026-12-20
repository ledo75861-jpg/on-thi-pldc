# Đề 243 câu 23. C chết 2019: di sản C (nửa tài sản chung với H) chia 5: H, X, Y, ông Z, bà B. Di sản ông Z = nửa tài sản
# chung với bà B + phần nhận từ C. Di chúc: nửa di sản cho D, E (mỗi người 1/4). Nửa còn lại chia theo pháp luật cho
# bà B, C (X, Y thế vị), D, E. Bà B (vợ) được ít nhất 2/3 một suất tính trên cả di sản (Điều 644); phần thiếu lấy từ
# D và E theo di chúc, chia đều. Phương án sai: quên bù cho bà B, để E gánh hết phần bù.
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

def ty(x):  # "1 tỷ 460 triệu" như đề gốc
    t, r = divmod(int(x), 1000)
    return f'{t} tỷ {r} triệu' if t and r else (f'{t} tỷ' if t else f'{r} triệu')

def tinh(bt):
    C_zb, C_ch = F(bt['C_zb']), F(bt['C_ch'])
    ds_c = C_ch / 2
    tu_c = ds_c / 5
    ds_z = C_zb / 2 + tu_c
    dc = ds_z / 4
    pl = ds_z / 2
    suat_pl = pl / 4
    hai_phan_ba = F(2, 3) * ds_z / 4
    thieu = hai_phan_ba - suat_pl
    assert thieu > 0
    e = dc + suat_pl - thieu / 2
    return {'C_zb_t': ty(C_zb), 'C_ch_t': so(C_ch), 'ds_c': so(ds_c), 'tu_c': so(tu_c), 'nua_zb': so(C_zb / 2), 'ds_z': so(ds_z),
            'dc': so(dc), 'pl': so(pl), 'suat_pl': so(suat_pl), 'mot_suat': so(ds_z / 4), 'hai_phan_ba': so(hai_phan_ba),
            'thieu': so(thieu), 'nua_thieu': so(thieu / 2), 'e': so(e), 'quen_bu': so(dc + suat_pl), 'ganh_het': so(dc + suat_pl - thieu)}
