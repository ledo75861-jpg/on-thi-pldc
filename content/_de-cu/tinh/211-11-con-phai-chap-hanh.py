# Đề 211 câu 11. Hai tội xét xử cùng một lần (Điều 55): cải tạo không giam giữ đổi sang tù 3 ngày = 1 ngày, cộng với tù.
# Thời gian tạm giam trừ vào thời hạn tù, 1 ngày tạm giam = 1 ngày tù (Điều 38). Đơn vị: tháng.
def fmt(t):
    n, th = divmod(t, 12)
    return ' '.join(x for x in [f'{n} năm' if n else '', f'{th} tháng' if th else ''] if x) + ' tù'

def tinh(bt):
    ctkgg, tu, tam_giam = bt['ctkgg'], bt['tu'], bt['tam_giam']
    assert ctkgg % 3 == 0
    chung = min(tu + ctkgg // 3, 360)
    return {'chung': fmt(chung), 'con': fmt(chung - tam_giam)}
