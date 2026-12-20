# Đề 211 câu 12. Đang chấp hành án lại phạm tội mới (Điều 56 khoản 2): phần chưa chấp hành của bản án trước cộng với
# hình phạt tội mới theo Điều 55, tù có thời hạn không quá 30 năm. Đơn vị: năm.
def tinh(bt):
    cu, da, moi = bt['cu'], bt['da'], bt['moi']
    return {'cong': cu - da + moi, 'chung': min(cu - da + moi, 30)}
