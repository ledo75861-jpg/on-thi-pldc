# Đề 232 câu 35. Đang hưởng án treo mà bị xét xử về tội thực hiện trước đó: buộc chấp hành hình phạt tù của bản án
# cho hưởng án treo và tổng hợp với hình phạt tội mới xét xử (Điều 56 khoản 1, Điều 55). Thời gian thử thách không trừ.
def tinh(bt):
    x, y = bt['x'], bt['y']  # năm tù
    return {'chung': x + y}
