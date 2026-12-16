# Điều 129 khoản 1 BLLĐ: sơ suất, thiệt hại không nghiêm trọng, giá trị không quá 10 tháng lương tối thiểu vùng
# thì bồi thường nhiều nhất 03 tháng tiền lương. Đơn vị: triệu đồng. Điều kiện của biến thể: 3 tháng lương < thiệt hại <= 10 tháng lương tối thiểu vùng.
def tinh(bt):
    vung, luong, gia = bt['vung'], bt['luong'], bt['gia']
    assert 3 * luong < gia <= 10 * vung
    return {'tran': 10 * vung, 'dung': 3 * luong, 's1': gia, 's2': 10 * vung, 's3': luong}
