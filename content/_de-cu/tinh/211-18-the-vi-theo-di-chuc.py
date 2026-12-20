# Đề 211 câu 18. Di sản ông Dũ = nửa tài sản chung. Phần di chúc cho Sang (phần còn lại sau bà Bích, Yến) không có hiệu
# lực vì Sang chết trước (Điều 650 khoản 2 điểm c), chia theo pháp luật cho bà Bích, Sang (My, Nhi thế vị), Yến, Vy.
# Phương án sai: 7/8 phần của Sang (đề gốc, không ra từ cách tính nào), bỏ sót Vy (chia 3), lấy cả tài sản chung chia 4.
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
    C, bich, yen = F(bt['C']), F(bt['bich']), F(bt['yen'])
    ds = C / 2
    con_lai = ds - bich - yen
    suat = con_lai / 4
    assert bich + suat >= F(2, 3) * (ds / 4)
    return {'C_t': so(C), 'ds': so(ds), 'sang_dc': so(con_lai), 'my_nhi': so(suat), 'bay_tam': so(con_lai * 7 / 8), 'chia_ba': so(con_lai / 3), 'C_bon': so(C / 4)}
