# Đề 211 câu 15. Ông Phú chết trước: di sản (nửa tài sản chung) chia 3: bà Quỳnh, Ngân, Quý. Bà Quỳnh và Quý chết cùng
# thời điểm nên không thừa kế của nhau (Điều 619): di sản bà Quỳnh chia cho Ngân và Quý (Tài, Tú thế vị, Điều 652).
# Di sản Quý (phần nhận từ ông Phú) chia 3: Linh, Tài, Tú (bà Quỳnh chết cùng lúc nên không hưởng).
# Phương án sai: Ngân nhận hết, quên thế vị, chia sai di sản của Quý (tỉ lệ như đề gốc).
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
    C = F(bt['C'])
    phu = C / 2
    s1 = phu / 3
    quynh = C / 2 + s1
    s2 = quynh / 2
    s3 = s1 / 3
    ngan = s1 + s2
    return {'C_t': so(C), 'phu': so(phu), 's1': so(s1), 'quynh': so(quynh), 's2': so(s2), 's2_nua': so(s2 / 2), 's3': so(s3),
            'ngan': so(ngan), 'linh': so(s3), 'tai': so(s2 / 2 + s3),
            'ngan_quen': so(s1 + quynh), 'linh_sai': so(2 * s3), 'tai_sai': so((C - ngan - 2 * s3) / 2)}
