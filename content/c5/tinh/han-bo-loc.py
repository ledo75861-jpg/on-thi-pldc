# Hạn nộp đơn sau khi tự bộc lộ: sáng chế, giải pháp hữu ích 12 tháng (Đ60 k3); kiểu dáng 6 tháng (Đ65 k4).
HAN = {'sc': 12, 'gphi': 12, 'kd': 6}


def tinh(bt):
    d = HAN[bt['loai']]
    kho = [3, 6, 9, 12, 18, 24]
    s = [bt['s1'], bt['s2'], bt['s3']]
    ds = f'{d} tháng'
    assert bt['dung'] == ds, (bt['dung'], ds)
    assert ds not in s and len(set(s)) == 3
    return {'dung': ds}
