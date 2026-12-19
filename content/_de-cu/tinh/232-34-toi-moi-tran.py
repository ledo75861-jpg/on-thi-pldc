# Đề 232 câu 34. Đang chấp hành án lại phạm tội mới (Điều 56 khoản 2): phần còn lại của bản án trước + hình phạt tội mới,
# hình phạt chung không quá 30 năm tù (Điều 55 khoản 1 điểm a).
def tinh(bt):
    cu, da, moi = bt['cu'], bt['da'], bt['moi']  # năm
    tong = cu - da + moi
    return {'tong': tong, 'chung': min(tong, 30)}
