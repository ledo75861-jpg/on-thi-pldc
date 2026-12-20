# Đề 211 câu 31. Di chúc cho Tú, Duy hết di sản. Ông Mẫn (cha) không được cho: hưởng 2/3 suất theo pháp luật (Điều 644),
# suất = di sản / (Mẫn, Tú, Duy). Phần bù lấy từ Tú và Duy theo tỉ lệ phần di chúc cho mỗi người.
from fractions import Fraction as F
def tinh(bt):
    D, tu, duy = F(bt['D']), F(bt['tu']), F(bt['duy'])
    assert tu + duy == D
    man = F(2, 3) * D / 3
    tru_tu = man * tu / D
    return {'man': float(man), 'tru_tu': float(tru_tu), 'tu_con': float(tu - tru_tu)}
