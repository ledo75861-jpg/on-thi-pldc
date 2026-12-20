# Đề 211 câu 15. Ông Phú chết trước: di sản = 1/2 tài sản chung, chia cho Quỳnh (vợ), Ngân, Quý (Quý còn sống lúc đó).
# Sau đó Quỳnh và Quý chết cùng thời điểm (Điều 619): không thừa kế của nhau. Di sản Quỳnh = 1/2 tài sản chung + phần
# nhận từ Phú, chia cho Ngân và Quý (Tài, Tú thế vị, Điều 652). Di sản Quý = phần nhận từ Phú, chia cho Linh, Tài, Tú.
def tinh(bt):
    C = bt['C']
    phu = C / 2
    s1 = phu / 3
    quynh = C / 2 + s1
    s2 = quynh / 2
    quy = s1
    s3 = quy / 3
    return {'ngan': s1 + s2, 'linh': s3, 'tai': s2 / 2 + s3, 'tu': s2 / 2 + s3}
