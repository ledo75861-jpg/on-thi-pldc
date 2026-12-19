# Điều 55 khoản 1 điểm c: hình phạt nặng nhất là tù chung thân -> hình phạt chung là tù chung thân.
def tinh(bt):
    x = bt['x']
    assert 3 <= x <= 20 and x != 20
    return {'x_txt': f"{x} năm", 'kep': f"Tù chung thân và {x} năm tù"}
