# Điều 55 khoản 1 điểm a: cùng là tù có thời hạn thì cộng lại, không quá 30 năm.
def tinh(bt):
    a, b = bt['a'], bt['b']
    chung = a + b
    assert chung <= 30 and (a + b) % 2 == 0 and a != b
    return {'chung': chung, 'cao_nhat': max(a, b), 'trung_binh': (a + b) // 2, 'tran': 30}
