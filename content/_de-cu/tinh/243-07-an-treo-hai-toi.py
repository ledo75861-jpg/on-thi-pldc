# Đề 243 câu 7. Đang hưởng án treo mà bị xét xử về tội thực hiện trước bản án đó (Điều 56 khoản 1): buộc chấp hành
# hình phạt tù của bản án treo, thời gian thử thách không trừ; cải tạo không giam giữ đổi sang tù 3 ngày = 1 ngày.
# Đơn vị tháng. Phương án sai: đổi cải tạo theo tỉ lệ 12 tháng = 5 tháng tù (như đề gốc), bỏ án treo, cộng thẳng cải tạo.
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

def tinh(bt):
    treo, tt, da, ct, tu = bt['treo'], bt['tt'], bt['da'], bt['ctkgg'], bt['tu']
    assert treo <= 36 and 12 <= tt <= 60 and da < tt and ct % 12 == 0
    doi = ct // 3
    return {'treo0': thang0(treo), 'tt0': thang0(tt), 'da0': thang0(da), 'ct0': thang0(ct), 'tu0': thang0(tu),
            'treo_t': thang(treo), 'da_t': thang(da), 'ct_t': thang(ct), 'tu_t': thang(tu), 'doi': thang(doi),
            'chung': thang(treo + tu + doi), 'doi_sai': thang(ct * 5 // 12), 'sai_ti_le': thang(treo + tu + ct * 5 // 12),
            'bo_treo': thang(tu + doi), 'cong_thang': thang(treo + tu + ct)}
