"""Tải văn bản luật từ trang nhà nước, đổi sang chữ, tách theo chương, ghi vào van-ban/.

Chạy:  python3 tools/van-ban/tao.py            (tải nếu chưa có trong .cache/van-ban-goc/)
       python3 tools/van-ban/tao.py --khong-tai (chỉ dùng file đã tải)
       python3 tools/van-ban/tao.py --chi=ma1,ma2 (chỉ tạo các văn bản này, giữ nguyên thư mục khác)

Cần: python3 (pyyaml, pdfplumber), curl, libreoffice (đổi .doc sang .docx), pdftotext (đếm đối chiếu).
"""
import hashlib, html, json, os, re, subprocess, sys, datetime, unicodedata, urllib.parse
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.dirname(__file__))
import docx_doan, pdf_doan  # noqa: E402
from cau_truc import parse, norm, roman  # noqa: E402

CACHE = os.path.join(ROOT, '.cache', 'van-ban-goc')
OUT = os.path.join(ROOT, 'van-ban')
UA = 'Mozilla/5.0'
DUOC_PHEP = ('congbao.chinhphu.vn', 'vanban.chinhphu.vn', 'datafiles.chinhphu.vn', 'vbpl.vn',
             'g7.cdnchinhphu.vn', 'congbaocdn.chinhphu.vn')
MK = re.compile(r'⟦(\w+)⟧')


def curl(url, out):
    host = urllib.parse.urlparse(url).hostname
    if host not in DUOC_PHEP:
        sys.exit(f'Không tải từ {host}: chỉ dùng trang nhà nước.')
    subprocess.run(['curl', '-sSfL', '-m', '180', '-A', UA, '-o', out, url], check=True)


def tai(vb, ten_tep):
    d = os.path.join(CACHE, vb['ma'])
    os.makedirs(d, exist_ok=True)
    local = os.path.join(d, ten_tep.replace('/', '_'))
    if os.path.exists(local):
        return local
    if '--khong-tai' in sys.argv:
        sys.exit(f'Thiếu {local}')
    if vb['trang'].endswith('.pdf'):
        curl(vb['trang'], local)
        return local
    page = os.path.join(d, 'trang.html')
    if not os.path.exists(page):
        curl(vb['trang'], page)
    s = open(page, encoding='utf-8', errors='ignore').read()
    for m in re.findall(r'href="([^"]+)"', s):
        u = html.unescape(m)
        fn = urllib.parse.unquote_plus(u.split('file_name=')[-1]) if 'file_name=' in u else None
        if fn == ten_tep and 'g7.cdnchinhphu.vn' in u:
            curl(u, local)
            return local
    sys.exit(f'Không thấy {ten_tep} trên {vb["trang"]}')


def doc_tep(path):
    if path.endswith('.doc'):
        outdir = path + '.d'
        conv = os.path.join(outdir, os.path.basename(path) + 'x')
        if not os.path.exists(conv):
            os.makedirs(outdir, exist_ok=True)
            subprocess.run(['soffice', '--headless', '--convert-to', 'docx', '--outdir', outdir, path],
                           check=True, capture_output=True)
            os.rename(os.path.join(outdir, os.path.basename(path)[:-4] + '.docx'), conv)
        return docx_doan.run(conv)
    if path.endswith('.docx'):
        return docx_doan.run(path)
    return pdf_doan.run(path)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


NGAY = re.compile(r'hiệu lực(?: thi hành)?(?: kể)? từ ngày (\d{1,2}) tháng (\d{1,2}) năm (\d{4})')


def ngay_hieu_luc(t):
    m = NGAY.search(norm(t))
    return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


def moi_ngay(t):
    return [datetime.date(int(c), int(b), int(a)) for a, b, c in NGAY.findall(norm(t))]


def dem_dieu_pdf(paths):
    """Đếm tiêu đề điều trong bản PDF bằng pdftotext (độc lập với bản Word)."""
    s = set()
    for p in paths:
        t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
        t = unicodedata.normalize('NFC', t).replace('Ð', 'Đ')
        for m in re.finditer(r'^\s*Điều\s+(\d+[a-zđ]?)(?:\.|\s*$)', t, re.M):
            s.add(m.group(1))
    return s


def file_chuong(c):
    return f"phan-{c['phan_so']}.md" if not c['la_ma'] else f"chuong-{c['so']:02d}.md"


def pham_vi_chu_thich(chs):
    """Mỗi chú thích -> nơi nó nằm (điều, các đoạn chịu ảnh hưởng)."""
    out = {}
    for c in chs:
        for f in c['fns']:
            out.setdefault(f, []).append({'chuong': c['la_ma'], 'dieu': None, 'doan': '*'})
        for d in c['dieu']:
            for f in d['tieu_de_fns']:
                out.setdefault(f, []).append({'chuong': c['la_ma'], 'dieu': d['so'], 'doan': '*'})
            doan = d['doan']
            for i, (t, fns) in enumerate(doan):
                for f in fns:
                    pv = [t]
                    if re.match(r'^\d+[a-zđ]?\.', t):  # khoản: lấy cả các điểm a), b)... ngay sau
                        for t2, _ in doan[i + 1:]:
                            if re.match(r'^[a-zđ]\d?\)', t2):
                                pv.append(t2)
                            else:
                                break
                    out.setdefault(f, []).append({'chuong': c['la_ma'], 'dieu': d['so'], 'doan': pv})
    return out


def main():
    cfg = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), 'nguon.yaml'), encoding='utf-8'))
    ngay_thi = cfg['ngay_thi']
    bao_cao = []
    chi = next((a.split('=',1)[1].split(',') for a in sys.argv if a.startswith('--chi=')), None)
    for vb in cfg['van_ban']:
        if chi and vb['ma'] not in chi:
            continue
        paras, fns = [], {}
        nguon_tep = []
        for i, t in enumerate(vb['tep']):
            p = tai(vb, t)
            ps, fs = doc_tep(p)
            # chú thích của từng phần công báo đánh số riêng: thêm tiền tố để không trùng
            paras += [MK.sub(lambda m: f'⟦{i}_{m.group(1)}⟧', x) for x in ps]
            fns.update({f'{i}_{k}': v for k, v in fs.items()})
            nguon_tep.append({'tep': t, 'sha256': sha(p)})
        pre, chs = parse(paras)
        phan_dem = {}
        for c in chs:
            pt = (c['phan'] or {}).get('ten')
            if pt and pt not in phan_dem:
                phan_dem[pt] = len(phan_dem) + 1
            c['phan_so'] = phan_dem.get(pt, 0)
        tat_ca = [d['so'] for c in chs for d in c['dieu']]
        if len(set(tat_ca)) != len(tat_ca):
            sys.exit(f"{vb['ma']}: số điều bị trùng")
        # đối chiếu số điều với bản PDF
        doi_chieu = None
        if vb.get('doi_chieu_pdf'):
            pdfs = [tai(vb, t) for t in vb['doi_chieu_pdf']]
            sp = dem_dieu_pdf(pdfs)
            if set(sp) != set(tat_ca):
                # pdftotext dính số chú thích vào số điều (vd "Điều 1115" = Điều 111 + chú thích 5):
                # đọc lại PDF theo cỡ chữ (bỏ chữ số mũ) rồi đếm lần nữa
                ps2 = []
                for p in pdfs:
                    ps2 += pdf_doan.run(p)[0]
                sp = {d['so'] for c in parse(ps2)[1] for d in c['dieu']}
            thieu = sorted(set(sp) - set(tat_ca), key=lambda x: (int(re.match(r'\d+', x).group()), x))
            thua = sorted(set(tat_ca) - set(sp), key=lambda x: (int(re.match(r'\d+', x).group()), x))
            doi_chieu = {'so_dieu_pdf': len(sp), 'co_trong_pdf_khong_co_trong_ban_word': thieu,
                         'co_trong_ban_word_khong_co_trong_pdf': thua}
        # chọn chương theo phạm vi
        giu = vb['giu']

        def giu_chuong(c):
            if c.get('bai_bo'):
                return False
            if giu.get('chuong') == 'all':
                return True
            pt = (c['phan'] or {}).get('ten', '')
            return pt in giu.get('phan', []) or c['la_ma'] in giu.get('chuong', [])

        chon = [c for c in chs if giu_chuong(c)]
        pv = pham_vi_chu_thich(chs)
        d_out = os.path.join(OUT, vb['ma'])
        if os.path.isdir(d_out):
            for f in os.listdir(d_out):
                os.remove(os.path.join(d_out, f))
        os.makedirs(d_out, exist_ok=True)
        chuong_info = []
        chu_thich = []
        chon_dieu = set()
        for c in chon:
            lines = ['---', f"van_ban: {vb['ma']}"]
            if c['phan']:
                lines.append(f"phan: \"{c['phan']['ten']}{' - ' + c['phan']['tieu_de'] if c['phan'].get('tieu_de') else ''}\"")
            if c['la_ma']:
                lines.append(f"chuong: {c['la_ma']}")
            lines.append(f"ten: \"{c['ten']}\"")
            nums = [d['so'] for d in c['dieu']]
            lines.append(f"so_dieu: {len(nums)}")
            lines.append(f"dieu: [{', '.join(nums)}]")
            lines += ['---', '']
            tieu_de = f"Chương {c['la_ma']}. {c['ten']}" if c['la_ma'] else f"{c['phan']['ten']}. {c['ten']}" if c['phan'] else 'Toàn văn (luật không chia chương)'
            lines += [f"# {tieu_de}", '']
            muc_cu = None
            for d in c['dieu']:
                if d['muc'] is not None and d['muc'] != muc_cu:
                    m = next(x for x in c['muc'] if x['so'] == d['muc'])
                    lines += [f"## {m.get('loai', 'Mục')} {m['so']}. {m['ten']}", '']
                    muc_cu = d['muc']
                lines += [f"### Điều {d['so']}." + (f" {d['ten']}" if d['ten'] else ''), '']
                for t, _ in d['doan']:
                    lines += [t, '']
                chon_dieu.add(d['so'])
            txt = '\n'.join(lines).rstrip() + '\n'
            if '⟦' in txt or '⟨' in txt or 'CÔNG BÁO' in txt:
                sys.exit(f"{vb['ma']} {c['la_ma']}: còn ký hiệu chú thích hoặc dòng đầu trang")
            open(os.path.join(d_out, file_chuong(c)), 'w', encoding='utf-8').write(txt)
            chuong_info.append({'file': file_chuong(c), 'chuong': c['la_ma'] or None,
                                'phan': (c['phan'] or {}).get('ten'), 'ten': c['ten'],
                                'so_dieu': len(nums), 'tu_dieu': nums[0] if nums else None,
                                'den_dieu': nums[-1] if nums else None})
        # chú thích: chỉ những cái nằm trong phần đã giữ
        sau_thi = []
        for k, v in fns.items():
            for loc in pv.get(k, []):
                if loc['dieu'] is not None and loc['dieu'] not in chon_dieu:
                    continue
                if loc['dieu'] is None and loc['chuong'] not in [c['la_ma'] for c in chon]:
                    continue
                ds = moi_ngay(v)
                hl = max(ds) if ds else None   # nhiều lần sửa: lấy lần sửa muộn nhất
                rec = {'so': k, 'chuong': loc['chuong'] or None, 'dieu': loc['dieu'], 'noi_dung': norm(v),
                       'hieu_luc': hl.isoformat() if hl else None,
                       'sau_ngay_thi': bool(hl and hl > ngay_thi)}
                if loc['doan'] != '*':
                    rec['doan'] = loc['doan']
                else:
                    rec['ca_dieu' if loc['dieu'] else 'ca_chuong'] = True
                chu_thich.append(rec)
                if rec['sau_ngay_thi'] or rec.get('can_doc_lai'):
                    sau_thi.append(rec)
        # văn bản sửa đổi được nêu ở phần đầu bản hợp nhất
        dau = [norm(MK.sub('', t)) for t in paras[:80]]
        sua_doi = [t for t in dau if re.match(r'^\d+\.\s*Luật', t) and ngay_hieu_luc(t)]
        sua_doi_sau = [t for t in sua_doi if ngay_hieu_luc(t) > ngay_thi]
        yaml.safe_dump(chu_thich, open(os.path.join(d_out, 'chu-thich.yaml'), 'w', encoding='utf-8'),
                       allow_unicode=True, sort_keys=False, width=1000)
        info = {
            'ma': vb['ma'], 'ten': vb['ten'], 'so_hieu': vb['so_hieu'], 'trang': vb['trang'],
            'tai_ngay': datetime.date.today().isoformat(), 'tep_goc': nguon_tep,
            'ngay_thi': ngay_thi.isoformat(),
            'van_ban_sua_doi': sua_doi,
            'tong_so_dieu_trong_van_ban': len(tat_ca),
            'chuong_bai_bo': [c['la_ma'] for c in chs if c.get('bai_bo')],
            'so_dieu_da_tach': sum(x['so_dieu'] for x in chuong_info),
            'chuong': chuong_info,
            'doan_chua_co_hieu_luc_vao_ngay_thi': len([x for x in sau_thi if x['sau_ngay_thi']]),
        }
        if doi_chieu:
            info['doi_chieu_pdf'] = doi_chieu
        yaml.safe_dump(info, open(os.path.join(d_out, 'thong-tin.yaml'), 'w', encoding='utf-8'),
                       allow_unicode=True, sort_keys=False, width=1000)
        bao_cao.append((vb, info, sau_thi, sua_doi_sau))
    # báo cáo
    for vb, info, sau_thi, sua_doi_sau in bao_cao:
        print(f"\n== {vb['ten']} ({vb['so_hieu']}): {info['tong_so_dieu_trong_van_ban']} điều trong văn bản, "
              f"tách {len(info['chuong'])} chương/phần, {info['so_dieu_da_tach']} điều")
        if info['chuong_bai_bo']:
            print('   chương đã bãi bỏ:', info['chuong_bai_bo'])
        if 'doi_chieu_pdf' in info:
            print('   đối chiếu PDF:', info['doi_chieu_pdf'])
        for t in sua_doi_sau:
            print('   VĂN BẢN SỬA ĐỔI CÓ HIỆU LỰC SAU NGÀY THI:', t[:160])
        for r in sau_thi:
            print(f"   {'SAU NGÀY THI' if r['sau_ngay_thi'] else 'XEM LẠI'}: Điều {r['dieu']} "
                  f"(chú thích {r['so']}): {r['noi_dung'][:140]}")


if __name__ == '__main__':
    main()
    import bao_cao
    bao_cao.main()
