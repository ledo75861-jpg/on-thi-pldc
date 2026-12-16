# Thời hạn quyền tác giả: ảnh/điện ảnh/mỹ thuật ứng dụng 75 năm kể từ công bố lần đầu; tác phẩm khác: đời tác giả + 50 năm tiếp theo năm chết (Đ27 k2).
def tinh(bt):
    y = bt['y']
    if bt['loai'] == 'anh':
        return {'dung': str(y + 75), 's1': str(y + 50), 's2': str(y + 25), 's3': str(y + 100)}
    return {'dung': str(y + 50), 's1': str(y + 75), 's2': str(y + 25), 's3': str(y + 100)}
