# Đề 243 câu 25. Di chúc: Minh 360, Tuấn 90. Việt hủy di chúc nên không được quyền hưởng (Điều 621 khoản 1 điểm d)
# và không tính vào số suất. Bà Hằng (vợ) không được cho theo di chúc: hưởng 2/3 một suất theo pháp luật (Điều 644),
# suất = di sản / (Hằng, Minh, Tuấn). Phần này lấy từ Minh và Tuấn theo tỉ lệ phần di chúc cho mỗi người.
from fractions import Fraction as F

def tinh(bt):
    D, minh, tuan = F(bt['D']), F(bt['minh']), F(bt['tuan'])
    hang = F(2, 3) * D / 3
    tuan_con = tuan - hang * tuan / (minh + tuan)
    return {'hang': float(hang), 'tuan_con': float(tuan_con)}
