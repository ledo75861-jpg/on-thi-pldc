# Nhãn hiệu: 10 năm kể từ ngày nộp đơn, gia hạn nhiều lần, mỗi lần 10 năm (Đ93 k6).
def tinh(bt):
    n, k = bt['n'], bt['k']
    return {'dung': str(n + 10 + 10 * k), 's1': str(n + 10 * k), 's2': str(n + 20 + 10 * k), 's3': str(n + 5 + 10 * k)}
