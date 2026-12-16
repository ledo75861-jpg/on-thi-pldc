# Điều 123 khoản 1 BLLĐ: thời hiệu xử lý kỷ luật 06 tháng; liên quan trực tiếp tài chính, tài sản,
# bí mật công nghệ, bí mật kinh doanh thì 12 tháng. Ngày hiển thị dd/mm/yyyy, ngày trong tháng <= 28.
from datetime import date, timedelta


def cong_thang(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, d.day)


def doc(s):
    d, m, y = (int(x) for x in s.split('/'))
    return date(y, m, d)


def hien(d):
    return f'{d.day:02d}/{d.month:02d}/{d.year}'


def tinh(bt):
    d = doc(bt['ngay'])
    assert d.day <= 28
    thang_dung = 12 if bt['loai'] == 'tai_chinh' else 6
    thang_kia = 6 if thang_dung == 12 else 12
    return {
        'dung': hien(cong_thang(d, thang_dung)),
        's1': hien(cong_thang(d, thang_kia)),
        's2': hien(cong_thang(d, thang_dung) + timedelta(days=60)),
        's3': hien(cong_thang(d, 3)),
        'thang_dung': thang_dung, 'thang_kia': thang_kia,
    }
