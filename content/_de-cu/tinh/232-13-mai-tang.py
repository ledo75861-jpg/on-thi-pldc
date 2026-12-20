# Đề 232 câu 13. Tài sản chung còn lại sau khi đã chi tiền mai táng, nên trước khi chi là con_lai + mai_tang.
# Phần của ông Tín là một nửa; chi phí mai táng ông Tín thanh toán từ di sản của ông trước (Điều 658 khoản 1),
# nên di sản còn để chia = nửa tài sản chung trước khi chi trừ tiền mai táng.
# Phương án sai: chưa trừ mai táng, chia đôi phần còn lại, trừ mai táng hai lần.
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
    con_lai, mai_tang = F(bt['con_lai']), F(bt['mai_tang'])
    truoc = con_lai + mai_tang
    return {'con_lai_t': so(con_lai), 'mt': so(mai_tang), 'truoc': so(truoc), 'nua': so(truoc / 2), 'ds': so(truoc / 2 - mai_tang),
            'chia_doi': so(con_lai / 2), 'tru_hai': so(truoc / 2 - 2 * mai_tang)}
