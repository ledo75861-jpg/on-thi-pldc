# Đề 211 các câu 25, 27, 30, 32, 36, 37 (câu 37 cho sẵn di sản D): chia theo pháp luật một lần.
# di_san = phần của người chết trong tài sản chung với vợ/chồng (chia đôi) + phần riêng khác; suất = di_san / so_nguoi.
# Câu 32, 36: tài sản chung với người sống chung không đăng ký được chia đôi; phần của người chết trong đó tạo ra trong
# thời kỳ hôn nhân nên là tài sản chung với vợ hợp pháp, lại chia đôi (Điều 33 Luật HN&GĐ).
def tinh(bt):
    ds = bt['D'] if 'D' in bt else bt['C_vo'] / 2 + bt.get('C_khac', 0) / 4
    return {'ds': ds, 'suat': ds / bt['n']}
