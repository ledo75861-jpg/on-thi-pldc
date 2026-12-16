# Điều 35 khoản 1 BLLĐ: người lao động báo trước 45 ngày / 30 ngày / 03 ngày làm việc.
MOC = {'kxd': '45 ngày', 'xd_dai': '30 ngày', 'xd_ngan': '03 ngày làm việc'}
MO_TA = {
    '45 ngày': 'của hợp đồng không xác định thời hạn',
    '30 ngày': 'của hợp đồng xác định thời hạn từ 12 đến 36 tháng',
    '03 ngày làm việc': 'của hợp đồng xác định thời hạn dưới 12 tháng',
    '60 ngày': 'không phải mốc nào trong khoản 1 Điều 35',
}
POOL = ['45 ngày', '30 ngày', '03 ngày làm việc', '60 ngày']


def tinh(bt):
    d = MOC[bt['loai']]
    con = [x for x in POOL if x != d]
    s = [bt['s1'], bt['s2'], bt['s3']]
    assert sorted(s) == sorted(con), (s, con)
    out = {'dung': d}
    for i, x in enumerate(s, 1):
        out[f'm{i}'] = MO_TA[x]
    return out
