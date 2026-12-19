# Đề 232 câu 21. Bà Bé sống chung không đăng ký kết hôn nên không phải vợ, không thừa kế.
# Hàng thứ nhất: Như (con chung, 17 tuổi) và Lắm (con nuôi). Như là con chưa thành niên: 2/3 một suất (Điều 644).
def tinh(bt):
    D, n = bt['D'], bt['n']
    return {'nhu': D / n * 2 / 3}
