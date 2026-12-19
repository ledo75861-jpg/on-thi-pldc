# Đề 243 câu 40. Bản án 1: 27 tháng cải tạo không giam giữ, chấp hành từ khi tuyên án (03/7/2019) tới khi phạm tội mới
# và bị tạm giam (03/01/2020): 6 tháng. Bản án 2 (Điều 56 khoản 2): phần cải tạo còn lại đổi sang tù (3 tháng = 1 tháng),
# cộng 36 tháng tù, trừ 6 tháng tạm giam (03/01/2020 tới 03/7/2020).
def tinh(bt):
    ct, da_ct, tu, tg = bt['ct'], bt['da_ct'], bt['tu'], bt['tg']
    con_ct = ct - da_ct
    assert con_ct % 3 == 0
    return {'con': tu + con_ct // 3 - tg}
