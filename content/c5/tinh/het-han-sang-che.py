# Bằng độc quyền sáng chế: hết 20 năm kể từ ngày nộp đơn (Đ93 k2); giải pháp hữu ích 10 năm (k3).
def tinh(bt):
    n = bt['n']
    nam = 20 if bt['loai'] == 'sc' else 10
    khac = 10 if bt['loai'] == 'sc' else 20
    return {'dung': str(n + nam), 's1': str(n + nam + (bt['cap'] - n)), 's2': str(n + khac), 's3': str(n + 5)}
