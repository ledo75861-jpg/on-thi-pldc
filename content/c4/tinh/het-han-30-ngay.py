# Điều 20 khoản 2 BLLĐ: hết hạn hợp đồng xác định thời hạn mà người lao động vẫn làm việc.
# Trong 30 ngày: quyền, nghĩa vụ theo hợp đồng đã giao kết. Quá 30 ngày không ký: thành không xác định thời hạn.
CHUA = 'Vẫn thực hiện theo hợp đồng đã giao kết'
DA = 'Đã trở thành hợp đồng không xác định thời hạn'
SAI2 = 'Đã chấm dứt vì hết hạn mà chưa ký hợp đồng mới'
SAI3 = 'Tự gia hạn thêm một kỳ bằng thời hạn cũ'


def tinh(bt):
    n = bt['n']
    assert n != 30
    if n < 30:
        return {'dung': CHUA, 'sai1': DA, 'sai2': SAI2, 'sai3': SAI3}
    return {'dung': DA, 'sai1': CHUA, 'sai2': SAI2, 'sai3': SAI3}
