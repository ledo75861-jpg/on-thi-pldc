# Đề 211 câu 35. Việt hủy di chúc nên không được quyền hưởng di sản (Điều 621 khoản 1 điểm d) và không tính suất.
# Bà Hằng (vợ) không được cho: 2/3 suất, suất = di sản / (Hằng, Minh, Tuấn). Phần bù lấy từ Minh, Tuấn theo tỉ lệ.
from fractions import Fraction as F
def tinh(bt):
    D, minh, tuan = F(bt['D']), F(bt['minh']), F(bt['tuan'])
    hang = F(2, 3) * D / 3
    return {'hang': float(hang), 'tuan_con': float(tuan - hang * tuan / (minh + tuan))}
