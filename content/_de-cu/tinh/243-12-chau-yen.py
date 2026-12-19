# Đề 243 câu 12. Ông Nam: di sản = 600/2. Di chúc cho Hiền 90, Khánh 60, Huy 60. Huy chết cùng lúc với ông Nam nên phần 60
# của Huy và phần chưa định đoạt chia theo pháp luật (Điều 650 khoản 2): Hiền, Khánh, Huy (Oanh thế vị, Điều 652).
# Bà Hiền đã được 90 theo di chúc, không ít hơn 2/3 suất, nên không phải bù (Điều 644).
# Khánh chết sau: di sản Khánh = phần nhận từ ông Nam + 200/2. Hàng thứ nhất của Khánh: Mi, Xuân, Yến, bà Hiền (mẹ).
def tinh(bt):
    C_nam, C_khanh = bt['C_nam'], bt['C_khanh']
    ds_nam = C_nam / 2
    di_chuc = {'hien': 90, 'khanh': 60, 'huy': 60}
    theo_pl = ds_nam - di_chuc['hien'] - di_chuc['khanh']  # gồm cả 60 của Huy và phần chưa định đoạt
    suat = theo_pl / 3  # Hiền, Khánh, Oanh (thế vị Huy)
    assert di_chuc['hien'] + suat >= 2 / 3 * (ds_nam / 3)
    khanh_nhan = di_chuc['khanh'] + suat
    ds_khanh = khanh_nhan + C_khanh / 2
    return {'khanh_nhan': khanh_nhan, 'ds_khanh': ds_khanh, 'yen': ds_khanh / 4}
