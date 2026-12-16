# Điều 615 BLDS: người thừa kế thực hiện nghĩa vụ tài sản của người chết trong phạm vi di sản đã nhận.
def tinh(bt):
    D, no = bt['D'], bt['no']
    assert no > D
    return {'dung': D, 's1': no, 's2': no - D, 's3': 0}
