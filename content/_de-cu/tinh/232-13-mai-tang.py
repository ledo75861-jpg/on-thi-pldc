# Đề 232 câu 13. Tài sản chung còn lại 800 sau khi đã chi 100 tiền mai táng, nên trước khi chi là 900.
# Phần của ông Tín là một nửa; chi phí mai táng ông Tín thanh toán từ di sản của ông trước (Điều 658 khoản 1),
# nên di sản còn để chia = nửa tài sản chung trước khi chi trừ tiền mai táng.
def tinh(bt):
    con_lai, mai_tang = bt['con_lai'], bt['mai_tang']
    truoc = con_lai + mai_tang
    return {'ds': truoc / 2 - mai_tang}
