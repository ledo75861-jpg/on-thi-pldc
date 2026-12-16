# Điều 236 BLDS: chiếm hữu ngay tình, liên tục, công khai 10 năm (động sản), 30 năm (bất động sản).
def tinh(bt):
    bds = bt['loai'] == 'bds'
    dung = 30 if bds else 10
    s1 = 10 if bds else 30
    return {'dung': dung, 's1': s1, 's2': 15 if bds else 5, 's3': 20}
