# Điều 129 khoản 2 BLDS: đã thực hiện ít nhất 2/3 nghĩa vụ thì Tòa có thể công nhận hiệu lực.
from fractions import Fraction
CO = 'Tòa án có thể công nhận hiệu lực, các bên không phải công chứng lại'
KHONG = 'Giao dịch vô hiệu vì chưa thực hiện đủ hai phần ba nghĩa vụ'
S3 = 'Giao dịch vô hiệu vì không công chứng, dù đã thực hiện bao nhiêu nghĩa vụ'
S4 = 'Tòa án công nhận hiệu lực nhưng các bên vẫn phải đi công chứng bổ sung'
def tinh(bt):
    du = Fraction(bt['x'], bt['y']) >= Fraction(2, 3)
    if du:
        return {'dung': CO, 's1': KHONG, 's2': S3, 's3': S4,
                'v1': 'Đã thực hiện {} trên {}, tức không dưới hai phần ba, nên không phải vô hiệu.'.format(bt['x'], bt['y']),
                'v2': 'Luật chỉ coi vô hiệu khi chưa đạt hai phần ba; ở đây đã đạt nên có ngoại lệ.',
                'v3': 'Khi được công nhận hiệu lực thì các bên không phải công chứng lại.'}
    return {'dung': KHONG, 's1': CO, 's2': S3, 's3': S4,
            'v1': 'Mới thực hiện {} trên {}, chưa đạt hai phần ba nên chưa thuộc ngoại lệ để được công nhận.'.format(bt['x'], bt['y']),
            'v2': 'Có ngoại lệ: đạt hai phần ba nghĩa vụ thì Tòa có thể công nhận, nhưng ở đây chưa đạt nên kết luận vô hiệu là do chưa đủ mức này.',
            'v3': 'Nếu công nhận được thì các bên không phải công chứng bổ sung; ở đây chưa đạt mức để được công nhận.'}
