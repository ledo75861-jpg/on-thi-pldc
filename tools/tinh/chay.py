"""Chạy lại script tính số của một câu cho mọi biến thể.

Script của câu (content/cX/tinh/<tên>.py) có hàm tinh(bt) nhận một biến thể (dict) và trả về dict
các giá trị tính được. Mỗi giá trị trả về phải bằng giá trị cùng tên ghi trong biến thể.

Vào (stdin): JSON [{"noi": ..., "script": ..., "bien_the": [...]}, ...]
Ra (stdout): JSON [{"noi": ..., "loi": "..."}] chỉ gồm các biến thể sai.
"""
import json, runpy, sys
from fractions import Fraction


def bang(a, b):
    if isinstance(a, (int, float, Fraction)) and isinstance(b, (int, float, Fraction)):
        return abs(Fraction(a) - Fraction(b)) < Fraction(1, 10**9)
    return str(a).strip() == str(b).strip()


def main():
    viec = json.load(sys.stdin)
    loi = []
    for v in viec:
        try:
            ham = runpy.run_path(v['script'])['tinh']
        except Exception as e:  # noqa: BLE001
            loi.append({'noi': v['noi'], 'loi': f'không chạy được script {v["script"]}: {e}'})
            continue
        for i, bt in enumerate(v['bien_the']):
            try:
                kq = ham(dict(bt))
            except Exception as e:  # noqa: BLE001
                loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: script lỗi: {e!r}'})
                continue
            if not isinstance(kq, dict) or not kq:
                loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: hàm tinh phải trả về dict các giá trị tính được'})
                continue
            for k, x in kq.items():
                if k not in bt:
                    loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: script tính "{k}" = {x} nhưng biến thể không ghi "{k}"'})
                elif not bang(x, bt[k]):
                    loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: biến thể ghi {k} = {bt[k]}, script tính ra {x}'})
    json.dump(loi, sys.stdout, ensure_ascii=False)


if __name__ == '__main__':
    main()
