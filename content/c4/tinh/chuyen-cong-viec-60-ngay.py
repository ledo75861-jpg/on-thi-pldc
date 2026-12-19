# Điều 29 khoản 1 BLLĐ: tạm chuyển sang công việc khác không quá 60 ngày làm việc cộng dồn trong 01 năm;
# quá 60 ngày chỉ được khi người lao động đồng ý bằng văn bản.
DUOC = 'Được, vì chưa quá 60 ngày làm việc cộng dồn trong năm'
KHONG = 'Không được, vì đã quá 60 ngày cộng dồn mà anh chưa đồng ý'
SAI2 = 'Không được, vì mọi lần tạm chuyển đều cần anh đồng ý bằng văn bản'
SAI3 = 'Được, vì nhu cầu sản xuất đã ghi trong nội quy thì không giới hạn số ngày'


def tinh(bt):
    n = bt['n']
    if n <= 60:
        return {'dung': DUOC, 'sai1': KHONG, 'sai2': SAI2, 'sai3': SAI3}
    return {'dung': KHONG, 'sai1': DUOC, 'sai2': SAI2, 'sai3': SAI3}
