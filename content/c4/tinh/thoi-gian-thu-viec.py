# Thời gian thử việc tối đa (Điều 25 BLLĐ): 180 / 60 / 30 ngày / 06 ngày làm việc.
BAC = {
    'quan_ly': ('180 ngày', 'công việc của người quản lý doanh nghiệp'),
    'cao_dang': ('60 ngày', 'công việc cần trình độ từ cao đẳng trở lên'),
    'trung_cap': ('30 ngày', 'công việc cần trình độ trung cấp, công nhân kỹ thuật, nhân viên nghiệp vụ'),
    'khac': ('06 ngày làm việc', 'công việc khác'),
}
THU_TU = ['quan_ly', 'cao_dang', 'trung_cap', 'khac']


def tinh(bt):
    d = bt['nhom']
    con = [k for k in THU_TU if k != d]
    s = [bt['sai1'], bt['sai2'], bt['sai3']]
    assert sorted(s) == sorted(con), (s, con)
    out = {'dung': BAC[d][0], 'nhom_dung': BAC[d][1]}
    for i, k in enumerate(s, 1):
        out[f's{i}'] = BAC[k][0]
        out[f'n{i}'] = BAC[k][1]
    return out
