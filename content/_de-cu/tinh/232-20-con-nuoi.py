# Đề 232 câu 20. Bà Hiền để lại 270, di chúc cho Hân toàn bộ. Hàng thứ nhất: Hân, Hoan, Tuấn (con nuôi = con đẻ).
# Tuấn 15 tuổi là con chưa thành niên: hưởng 2/3 một suất theo pháp luật (Điều 644). Hoan đã thành niên, có khả năng lao động: không.
def tinh(bt):
    D, n = bt['D'], bt['n']
    tuan = D / n * 2 / 3
    return {'tuan': tuan, 'han': D - tuan}
