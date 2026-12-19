# Đề 232 câu 8. Hân 14 tuổi không được lập di chúc (Điều 625: từ đủ 15 tuổi), chia theo pháp luật.
# Hàng thứ nhất: cha (ông Nam) và mẹ (bà An); ông Nam bỏ rơi con nên không được quyền hưởng (Điều 621 khoản 1 điểm b).
def tinh(bt):
    D = bt['D']
    hang_nhat = ['Nam', 'An']
    khong_duoc = ['Nam']
    con = [x for x in hang_nhat if x not in khong_duoc]
    return {'an': D / len(con)}
