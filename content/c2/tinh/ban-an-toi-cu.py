# Định dạng "x năm y tháng tù" (1 năm = 12 tháng).
def fmt(m, tu=False):
    y, mo = divmod(m, 12)
    if y and mo: s = f"{y} năm {mo} tháng"
    elif y: s = f"{y} năm"
    else: s = f"{mo} tháng"
    return s + (" tù" if tu else "")


TRAN = 360  # 30 năm = 360 tháng (Điều 55 khoản 1 điểm a)
# Điều 56 khoản 1: hình phạt chung theo Điều 55 (cộng, trần 30 năm) rồi trừ thời gian đã chấp hành.
# Hỏi: phần còn phải chấp hành. Đơn vị: tháng.
def tinh(bt):
    a, b, d = bt['a'], bt['b'], bt['d']
    assert a <= 240 and b <= 240 and 0 < d < a
    tong = a + b
    chung = min(tong, TRAN)
    qua_tran = tong > TRAN
    r = {
        'a_txt': fmt(a), 'b_txt': fmt(b), 'd_txt': fmt(d), 'tong_txt': fmt(tong),
        'buoc_tran': 'vượt trần 30 năm nên hạ xuống 30 năm' if qua_tran else 'không vượt trần 30 năm nên giữ nguyên',
        'chung_txt': fmt(chung),
        'con': fmt(chung - d, True),
        's1': fmt(chung, True),
        'ly1': f'Quên trừ {fmt(d)} đã chấp hành. Đó mới là hình phạt chung, chưa phải phần còn phải chấp hành.',
        's2': fmt(b - d, True),
        'ly2': f'Trừ {fmt(d)} vào bản án mới ({fmt(b)}). Thời gian đã chấp hành phải trừ vào hình phạt chung.',
    }
    if qua_tran:
        r['s3'] = fmt(tong - d, True)
        r['ly3'] = 'Quên trần 30 năm: cộng cả hai bản án rồi trừ luôn, không hạ hình phạt chung xuống 30 năm trước.'
    else:
        r['s3'] = fmt(max(a, b), True)
        r['ly3'] = 'Chỉ lấy bản án nặng hơn. Điều 56 yêu cầu tổng hợp hai bản án theo Điều 55 (cộng lại).'
    assert len({r['con'], r['s1'], r['s2'], r['s3']}) == 4
    return r
