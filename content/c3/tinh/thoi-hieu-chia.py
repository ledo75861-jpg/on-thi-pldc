# Điều 623 khoản 1 BLDS: 30 năm (bất động sản), 10 năm (động sản) kể từ thời điểm mở thừa kế.
def tinh(bt):
    nam, bds = bt['nam'], bt['loai'] == 'bds'
    dung = nam + (30 if bds else 10)
    return {'dung': dung, 's1': nam + (10 if bds else 30), 's2': nam + 3, 's3': nam + 20}
