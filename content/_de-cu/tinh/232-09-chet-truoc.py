# Đề 232 câu 9. Di chúc chia đều cho Hùng và Dũng. Hùng chết trước nên phần di chúc cho Hùng không có hiệu lực
# (Điều 643), phần đó chia theo pháp luật (Điều 650 khoản 2 điểm c): Dũng và Hùng (Hưng, Hóa thế vị, Điều 652).
# Phương án sai: chia sai phần của Hùng (mỗi cháu 3D/32, theo tỉ lệ của đề gốc), cháu nhận thay theo di chúc, quên thế vị.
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
    D = F(bt['D'])
    nua = D / 2
    suat = nua / 2
    chau = suat / 2
    chau_sai = D * 3 / 32
    return {'D_t': so(D), 'nua': so(nua), 'suat': so(suat), 'dung': so(nua + suat), 'chau': so(chau),
            'dung_sai': so(D - 2 * chau_sai), 'chau_sai': so(chau_sai), 'tu': so(D / 4)}
