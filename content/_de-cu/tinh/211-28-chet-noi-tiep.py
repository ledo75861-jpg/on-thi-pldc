# Đề 211 câu 28. Ông Nam chết trước, không di chúc: di sản chia cho Linh, Bình, Chi, Mai. Bình chết sau: di sản Bình
# (phần nhận thừa kế riêng) chia cho Hoa (vợ), Duy, Duyên và bà Linh (mẹ).
def tinh(bt):
    s1 = bt['D'] / 4
    return {'binh': s1, 'hoa': s1 / 4}
