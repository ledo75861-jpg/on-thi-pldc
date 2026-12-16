# Thù lao tác giả khi không có thỏa thuận (Đ135 k1): tự sử dụng 10% lợi nhuận trước thuế; chuyển giao 15% số tiền nhận. Đơn vị: triệu đồng.
def tinh(bt):
    v = bt['so']
    tu = bt['loai'] == 'tu'
    dung = v * 10 // 100 if tu else v * 15 // 100
    assert (v * 10) % 100 == 0 and (v * 15) % 100 == 0
    khac = v * 15 // 100 if tu else v * 10 // 100
    return {'dung': str(dung), 'khac': str(khac), 'nua': str(v * 5 // 100) if (v * 5) % 100 == 0 else str(v * 20 // 100), 'het': str(v)}
