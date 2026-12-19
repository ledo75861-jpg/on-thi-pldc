# Đề 232 câu 9. Di chúc chia đều cho Hùng và Dũng. Hùng chết trước nên phần di chúc cho Hùng không có hiệu lực
# (Điều 643), phần đó chia theo pháp luật (Điều 650 khoản 2 điểm c): Dũng và Hùng (Hưng, Hóa thế vị, Điều 652).
def tinh(bt):
    D = bt['D']
    phan_hung = D / 2
    dung = D / 2 + phan_hung / 2
    chau = phan_hung / 2 / 2
    return {'dung': dung, 'chau': chau}
