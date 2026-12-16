# Điều 29 khoản 1 BLLĐ: tạm chuyển sang công việc khác không quá 60 ngày làm việc cộng dồn trong 01 năm;
# quá 60 ngày chỉ được khi người lao động đồng ý bằng văn bản.
DUOC = 'Được, vì chưa quá 60 ngày làm việc cộng dồn trong năm'
KHONG = 'Không được, vì quá 60 ngày làm việc cộng dồn trong năm mà chưa có sự đồng ý bằng văn bản'


def tinh(bt):
    n = bt['n']
    if n <= 60:
        return {'dung': DUOC, 'sai1': KHONG}
    return {'dung': KHONG, 'sai1': DUOC}
