# Đề 232 câu 39. Bản án 1: 21 tháng cải tạo không giam giữ, trước đó tạm giam 3 tháng (1 ngày tạm giam = 3 ngày cải tạo,
# Điều 36 khoản 1), rồi chấp hành từ khi tuyên án tới khi phạm tội mới. Bản án 2 (tội mới, Điều 56 khoản 2):
# phần cải tạo còn lại đổi sang tù (3 ngày = 1 ngày tù), cộng 5 năm tù, trừ tạm giam của vụ sau.
def fmt(t):
    n, th = divmod(t, 12)
    return ' '.join(x for x in [f'{n} năm' if n else '', f'{th} tháng' if th else ''] if x) + ' tù'

def tinh(bt):
    ct, tg1, da_ct, tu, tg2 = bt['ct'], bt['tg1'], bt['da_ct'], bt['tu'], bt['tg2']  # tháng
    con_ct = ct - tg1 * 3 - da_ct
    assert con_ct % 3 == 0 and con_ct >= 0
    chung = tu + con_ct // 3
    return {'con_ct': con_ct, 'con': fmt(chung - tg2)}
