# Đề 232 câu 12. Di sản ông Tài = tài sản riêng + nửa tài sản chung. Di chúc cho tổ chức từ thiện toàn bộ.
# Bà Hoa (vợ) thuộc diện không phụ thuộc nội dung di chúc: 2/3 một suất theo pháp luật (Điều 644).
# Hàng thứ nhất: bà Hoa và 2 con (đề không nêu cha mẹ ông Tài nên coi như không còn).
def tinh(bt):
    R, C, n = bt['R'], bt['C'], bt['n']
    ds = R + C / 2
    suat = ds / n
    return {'ds': ds, 'hoa': suat * 2 / 3}
