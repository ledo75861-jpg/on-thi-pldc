# Điều 55 khoản 1 điểm b: 03 ngày cải tạo không giam giữ = 01 ngày tù. Đáp số tính bằng tháng.
def tinh(bt):
    t, c = bt['t'], bt['c']          # t năm tù, c năm cải tạo không giam giữ (c <= 3)
    assert c <= 3
    return {
        'dap': 12 * t + 4 * c,          # c năm cải tạo = 12c/3 = 4c tháng tù
        'cong_thang': 12 * t + 12 * c,  # lỗi: cộng thẳng, không đổi
        'nhan': 12 * t + 36 * c,        # lỗi: nhân 3 thay vì chia 3
        'chi_tu': 12 * t,               # lỗi: bỏ phần cải tạo
    }
