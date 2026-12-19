# Đề 243 câu 7. Đang hưởng án treo bị xét xử thêm hai tội: buộc chấp hành 2 năm 6 tháng tù của bản án cho hưởng án treo,
# tổng hợp với hai tội mới xét xử (Điều 55, 56). Cải tạo không giam giữ đổi sang tù 3 ngày = 1 ngày (3 tháng = 1 tháng).
# Thời gian thử thách đã qua không được trừ.
def fmt(t):
    n, th = divmod(t, 12)
    return ' '.join(x for x in [f'{n} năm' if n else '', f'{th} tháng' if th else ''] if x) + ' tù'

def tinh(bt):
    treo, ctkgg, tu = bt['treo'], bt['ctkgg'], bt['tu']  # tháng
    assert ctkgg % 3 == 0
    return {'chung': fmt(treo + tu + ctkgg // 3)}
