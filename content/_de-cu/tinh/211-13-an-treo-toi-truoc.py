# Đề 211 câu 13. Đang hưởng án treo bị xét xử về tội đã phạm trước bản án treo (Điều 56 khoản 1): buộc chấp hành
# hình phạt tù của bản án treo, cộng với hình phạt tù của tội bị xét xử sau. Thời gian thử thách không được trừ. Đơn vị: năm.
def tinh(bt):
    return {'chung': bt['treo'] + bt['tu'], 'lay_thu_thach': bt['thu_thach'] + bt['tu']}
