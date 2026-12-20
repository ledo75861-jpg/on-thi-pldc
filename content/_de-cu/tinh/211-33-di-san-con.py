# Đề 211 câu 33. Di sản ông X = nửa tài sản chung. Phần di chúc cho H (chết cùng thời điểm) và phần chưa định đoạt chia
# theo pháp luật cho bà Y, K, H (O thế vị). Di sản K = di chúc + một suất + nửa tài sản chung với M.
# Phương án sai: bỏ phần nhận từ ông X, quên phần theo pháp luật, chỉ chia lại phần của H (quên phần chưa định đoạt).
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
    C_x, y, k, h, C_k = F(bt['C_x']), F(bt['y']), F(bt['k']), F(bt['h']), F(bt['C_k'])
    ds = C_x / 2
    theo_pl = ds - y - k
    suat = theo_pl / 3
    assert y + suat >= F(2, 3) * (ds / 3)
    k_nhan = k + suat
    nua_k = C_k / 2
    return {'C_x_t': so(C_x), 'C_k_t': so(C_k), 'y_t': so(y), 'k_t': so(k), 'h_t': so(h), 'ds': so(ds), 'dinh_doat': so(y + k + h),
            'chua': so(ds - y - k - h), 'theo_pl': so(theo_pl), 'suat': so(suat), 'k_nhan': so(k_nhan), 'nua_k': so(nua_k),
            'ds_k': so(k_nhan + nua_k), 'k_dc': so(nua_k + k), 'chi_h': so(nua_k + k + h / 3), 'h_ba': so(h / 3)}
