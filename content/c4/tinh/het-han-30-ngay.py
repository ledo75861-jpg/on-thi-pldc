# Điều 20 khoản 2 BLLĐ: hết hạn hợp đồng xác định thời hạn mà người lao động vẫn làm việc.
# Trong 30 ngày: phải ký mới, chưa đổi loại. Quá 30 ngày không ký: thành không xác định thời hạn.
CHUA = 'Vẫn thực hiện theo hợp đồng cũ, hai bên còn thời gian để ký hợp đồng mới'
DA = 'Đã trở thành hợp đồng lao động không xác định thời hạn'


def tinh(bt):
    n = bt['n']
    assert n != 30
    if n < 30:
        return {'dung': CHUA, 'sai1': DA}
    return {'dung': DA, 'sai1': CHUA}
