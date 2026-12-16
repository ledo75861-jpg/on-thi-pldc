# Định dạng "x năm y tháng tù" (1 năm = 12 tháng).
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    if y and mo: s = f"{y} năm {mo} tháng"
    elif y: s = f"{y} năm"
    else: s = f"{mo} tháng"
    return s + (" tù" if tu else "")


TRAN = 360  # 30 năm = 360 tháng (Điều 55 khoản 1 điểm a)
# Điều 56 khoản 2: (bản án trước - thời gian đã chấp hành) + bản án mới, theo Điều 55 (trần 30 năm).
# Hỏi: hình phạt chung. Đơn vị: tháng.
def tinh(bt):
    a, b, d = bt['a'], bt['b'], bt['d']
    assert a <= 240 and b <= 240 and 0 < d < a
    con_lai = a - d
    tong = con_lai + b
    chung = min(tong, TRAN)
    qua_tran = tong > TRAN
    r = {
        'a_txt': fmt(a), 'b_txt': fmt(b), 'd_txt': fmt(d), 'con_lai_txt': fmt(con_lai), 'tong_txt': fmt(tong),
        'buoc_tran': 'vượt trần 30 năm nên hạ xuống 30 năm' if qua_tran else 'không vượt trần 30 năm nên giữ nguyên',
        'chung': fmt(chung, True),
        's2': fmt(con_lai, True),
        'ly2': f'Chỉ lấy phần còn lại của bản án trước ({fmt(a)} − {fmt(d)}), bỏ quên tội mới.',
        's3': fmt(b, True),
        'ly3': f'Chỉ lấy bản án mới ({fmt(b)}). Luật yêu cầu tổng hợp với phần chưa chấp hành của bản án trước.',
    }
    if qua_tran:
        r['s1'] = fmt(tong, True)
        r['ly1'] = 'Quên trần 30 năm: hình phạt chung không được vượt 30 năm tù.'
    else:
        r['s1'] = fmt(min(a + b, TRAN), True)
        r['ly1'] = f'Cộng cả {fmt(a)} và {fmt(b)} mà không bỏ phần đã chấp hành. Với tội mới, chỉ lấy phần chưa chấp hành của bản án trước.'
    assert len({r['chung'], r['s1'], r['s2'], r['s3']}) == 4
    return r
