# Đề 211 câu 18. Di sản ông Dũ = 1/2 tài sản chung. Di chúc: Bích, Yến được phần cố định, phần còn lại cho Sang nhưng Sang
# chết trước nên phần đó chia theo pháp luật (Điều 650 khoản 2 điểm c): Bích, Sang (My, Nhi thế vị), Yến, Vy.
# Bích (vợ) đã được không ít hơn 2/3 suất nên không phải bù (Điều 644).
def tinh(bt):
    ds = bt['C'] / 2
    con_lai = ds - bt['bich'] - bt['yen']
    suat = con_lai / 4
    assert bt['bich'] + suat >= 2 / 3 * (ds / 4)
    return {'sang_dc': con_lai, 'my_nhi': suat}
