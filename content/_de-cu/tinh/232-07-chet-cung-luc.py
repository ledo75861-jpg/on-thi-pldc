# Đề 232 câu 7. Di chúc cho Cảnh không có hiệu lực vì Cảnh chết cùng thời điểm (Điều 643 khoản 2 điểm a BLDS),
# nên chia theo pháp luật (Điều 650): hàng thứ nhất gồm Bình và Cảnh; phần của Cảnh do Dương, Mai thế vị (Điều 652).
def tinh(bt):
    D = bt['D']
    suat = D / 2
    return {'binh': suat, 'chau': suat / 2}
