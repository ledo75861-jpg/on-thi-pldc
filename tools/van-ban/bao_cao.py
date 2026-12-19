"""Viết van-ban/README.md từ thong-tin.yaml và chu-thich.yaml của từng văn bản."""
import os, yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'van-ban')
THU_TU = ['hien-phap', 'blhs', 'bltths', 'pctn', 'blds', 'bltds', 'blld', 'shtt', 'vbqppl', 'vbqppl-sua', 'hngd']


def main():
    L = ['# Văn bản luật', '',
         'Tạo bằng `python3 tools/van-ban/tao.py` từ file tải trên trang nhà nước (nguồn trong `tools/van-ban/nguon.yaml`).',
         'Không sửa tay. Số chú thích chen trong câu đã bỏ; nội dung chú thích ở `chu-thich.yaml`.',
         'Chỉ giữ các chương thuộc phạm vi đề cương SP1007.', '',
         '| Văn bản | Bản dùng | Chương đã tách | Số điều đã tách / cả văn bản |', '|---|---|---|---|']
    L += ['', '**Luật Ban hành văn bản quy phạm pháp luật:** `vbqppl` là Luật 64/2025/QH15 (hiệu lực 01/4/2025); `vbqppl-sua` là Luật 87/2025/QH15 (hiệu lực 01/7/2025) sửa 25 chỗ, trong đó Điều 4 (hệ thống văn bản) được thay hoàn toàn. Điều đã bị sửa trong `vbqppl` bị script kiểm tra chặn (danh sách `dieu_da_sua` ở `config/kiem-tra.yaml`); trích bản mới từ `vbqppl-sua` Điều 1 (`dieu: 1`).']
    sau = []
    for ma in THU_TU:
        d = os.path.join(OUT, ma)
        info = yaml.safe_load(open(os.path.join(d, 'thong-tin.yaml'), encoding='utf-8'))
        ct = yaml.safe_load(open(os.path.join(d, 'chu-thich.yaml'), encoding='utf-8')) or []
        ch = ', '.join(c['chuong'] or c['phan'] or 'toàn văn' for c in info['chuong'])
        L.append(f"| {info['ten']} (`{ma}`) | [{info['so_hieu']}]({info['trang']}) | {ch} | {info['so_dieu_da_tach']} / {info['tong_so_dieu_trong_van_ban']} |")
        for x in ct:
            if x['sau_ngay_thi']:
                cho = f"Điều {x['dieu']}" if x['dieu'] else f"Chương {x['chuong']}"
                pham = 'cả điều' if x.get('ca_dieu') else 'cả chương' if x.get('ca_chuong') else f"{len(x.get('doan', []))} đoạn"
                sau.append(f"- {info['ten']}, {cho} ({pham}), từ {x['hieu_luc']}: {x['noi_dung'][:160]}")
    L += ['', '## Phần có hiệu lực sau ngày thi (không dùng để ra câu hỏi)', '',
          'Script kiểm tra báo lỗi nếu câu hỏi hay thẻ trích các đoạn này.', ''] + (sau or ['Không có.'])
    open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
