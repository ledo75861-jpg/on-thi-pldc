# Đề 243 câu 23. Năm 2019 anh C chết không di chúc: di sản C = 800/2 = 400, hàng thứ nhất H, X, Y, ông Z, bà B: mỗi người 80.
# Năm 2023 ông Z chết: di sản Z = 1460/2 + 80 (phần nhận từ C). Di chúc cho D và E một nửa (mỗi người một phần tư).
# Nửa còn lại chia theo pháp luật: B, C (X, Y thế vị), D, E. Bà B (vợ) không được cho theo di chúc, chỉ nhận phần chia
# theo pháp luật; nếu ít hơn 2/3 một suất (suất tính trên toàn bộ di sản chia theo pháp luật, Điều 644) thì phần thiếu
# lấy từ phần của người hưởng theo di chúc (D và E, chia đều vì được hưởng bằng nhau).
from fractions import Fraction as F

def tinh(bt):
    C_zb, C_ch = F(bt['C_zb']), F(bt['C_ch'])
    tu_c = C_ch / 2 / 5
    ds_z = C_zb / 2 + tu_c
    di_chuc_moi = ds_z / 4
    pl = ds_z / 2
    suat_pl = pl / 4
    hai_phan_ba = F(2, 3) * ds_z / 4
    thieu = max(F(0), hai_phan_ba - suat_pl)
    e = di_chuc_moi + suat_pl - thieu / 2
    return {'tu_c': float(tu_c), 'ds_z': float(ds_z), 'e': float(e)}
