# Đề 211 câu 38. Di sản bà Thủy = 1/2 tài sản chung. Di chúc miệng hợp pháp: ông Tài một khoản, còn lại cho em gái.
# Ông Tài (chồng) được ít hơn 2/3 suất theo pháp luật, suất = di sản / (Tài, Hạ, Thu): được bù đủ 2/3 suất (Điều 644).
def tinh(bt):
    ds = bt['C'] / 2
    suat = ds / 3
    return {'ds': ds, 'suat': suat, 'tai': max(bt['tai_dc'], 2 / 3 * suat)}
