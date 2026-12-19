# Đề 243 câu 33. Đang chấp hành án lại bị xét xử về tội phạm trước (Điều 56 khoản 1): cộng hai bản án theo Điều 55,
# hình phạt chung không quá 30 năm; thời gian đã chấp hành được trừ vào thời hạn chấp hành hình phạt chung.
def tinh(bt):
    cu, da, moi = bt['cu'], bt['da'], bt['moi']
    chung = min(cu + moi, 30)
    return {'chung': chung, 'con': chung - da}
