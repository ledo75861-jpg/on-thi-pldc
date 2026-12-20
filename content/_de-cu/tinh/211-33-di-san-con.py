# Đề 211 câu 33. Di sản ông X = 1/2 tài sản chung. Di chúc: Y, K, H. H chết cùng lúc với X nên phần của H và phần chưa
# định đoạt chia theo pháp luật (Điều 650 khoản 2): Y, K, H (O thế vị). Y đã được không ít hơn 2/3 suất (Điều 644).
# K chết sau: di sản K = phần nhận từ X + 1/2 tài sản chung với M.
def tinh(bt):
    ds = bt['C_x'] / 2
    theo_pl = ds - bt['y'] - bt['k']
    suat = theo_pl / 3
    assert bt['y'] + suat >= 2 / 3 * (ds / 3)
    k_nhan = bt['k'] + suat
    return {'k_nhan': k_nhan, 'ds_k': k_nhan + bt['C_k'] / 2}
