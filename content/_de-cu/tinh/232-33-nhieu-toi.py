# Đề 232 câu 33. Xét xử cùng lần 2 tội (Điều 55): cải tạo không giam giữ đổi sang tù, 3 ngày = 1 ngày tù
# (tính theo tháng: 3 tháng cải tạo = 1 tháng tù), cộng lại, rồi trừ thời gian tạm giam (1 ngày = 1 ngày tù).
def fmt(t):
    n, th = divmod(t, 12)
    return ' '.join(x for x in [f'{n} năm' if n else '', f'{th} tháng' if th else ''] if x) + ' tù'

def tinh(bt):
    ctkgg, tu, tam_giam = bt['ctkgg'], bt['tu'], bt['tam_giam']  # đơn vị tháng
    assert ctkgg % 3 == 0
    chung = min(tu + ctkgg // 3, 360)
    return {'chung': fmt(chung), 'con': fmt(chung - tam_giam)}
