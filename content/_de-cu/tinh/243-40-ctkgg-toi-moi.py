# Đề 243 câu 40. Bản án 1: ct tháng cải tạo không giam giữ (tại ngoại trước khi xử nên không trừ gì), chấp hành da_ct
# tháng thì phạm tội mới (Điều 56 khoản 2): phần cải tạo còn lại đổi ra tù (3 tháng = 1 tháng), cộng tu tháng tù, trừ tg
# tháng tạm giam. Đơn vị tháng. Khung: trộm cắp khoản 1 Điều 173 cải tạo đến 3 năm; lừa đảo Điều 174 khoản 1
# (6 tháng đến 3 năm) hoặc khoản 2 (2 đến 7 năm). Phương án sai: quên phần đã chấp hành, quên trừ tạm giam,
# cộng thẳng phần cải tạo còn lại như tù.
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

def thang0(t):  # "02 năm 06 tháng" như đề gốc
    n, th = divmod(int(t), 12)
    return ' '.join(x for x in [f'{n:02d} năm' if n else '', f'{th:02d} tháng' if th else ''] if x)

def ngay(m, y):
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return f'03/{m:02d}/{y}'

def tinh(bt):
    ct, da_ct, tu, tg = bt['ct'], bt['da_ct'], bt['tu'], bt['tg']
    assert 6 <= ct <= 36 and 6 <= tu <= 84
    con_ct = ct - da_ct
    assert con_ct % 3 == 0 and ct % 3 == 0
    tong = tu + con_ct // 3
    return {'ct_t': ct, 'tu_t': thang0(tu), 'tu_thang': tu,
            'd_pham': ngay(7 + da_ct, 2019), 'd_xu': ngay(7 + da_ct + tg, 2019), 'da_t': da_ct, 'tg_t': tg, 'con_ct': con_ct,
            'doi': con_ct // 3, 'tong': tong, 'con': tong - tg, 'quen_da': tu + ct // 3 - tg, 'doi_ca': ct // 3, 'cong_thang': tu + con_ct - tg}
