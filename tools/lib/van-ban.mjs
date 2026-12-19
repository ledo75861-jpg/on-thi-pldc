// Đọc văn bản luật trong van-ban/ (do tools/van-ban/tao.py tạo) và kiểm đoạn trích.
// Mỗi văn bản: van-ban/<ma>/thong-tin.yaml, chu-thich.yaml, chuong-XX.md (hoặc phan-N.md).
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import * as yaml from 'js-yaml';

/** Chuẩn hóa để so từng chữ: Unicode NFC, khoảng trắng gộp một, bỏ đầu cuối. Không đổi chữ hoa thường, dấu câu. */
export function chuanHoa(s) {
  return String(s ?? '')
    .normalize('NFC')
    .replace(/[   ]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

// Dấu lược trong đoạn trích: "…" hoặc "[...]" (hai phần hai bên phải nằm đúng thứ tự trong điều luật).
const DAU_LUOC = /\s*(?:\[\s*(?:\.\.\.|…)\s*\]|…|\.\.\.)\s*/;

/** Đọc một file chương: trả về { meta, dieu: Map(so -> { ten, doan: [chuỗi] }) }. */
function docChuong(file) {
  const raw = readFileSync(file, 'utf8');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error(`${file}: thiếu phần đầu (front matter)`);
  const meta = yaml.load(m[1]);
  const dieu = new Map();
  let cur = null;
  for (const block of m[2].split(/\n\s*\n/)) {
    const b = block.trim();
    if (!b) continue;
    const h = b.match(/^### Điều (\d+[a-zđ]?)\.(?: (.*))?$/);
    if (h) {
      cur = { so: h[1], ten: h[2] ?? '', doan: [] };
      dieu.set(h[1], cur);
      continue;
    }
    if (b.startsWith('#')) continue;
    if (cur) cur.doan.push(b);
  }
  return { meta, dieu };
}

export function docVanBan(goc = 'van-ban') {
  const vb = new Map();
  if (!existsSync(goc)) return vb;
  for (const ma of readdirSync(goc, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name)) {
    const dir = join(goc, ma);
    const info = yaml.load(readFileSync(join(dir, 'thong-tin.yaml'), 'utf8'));
    const chuThich = existsSync(join(dir, 'chu-thich.yaml')) ? yaml.load(readFileSync(join(dir, 'chu-thich.yaml'), 'utf8')) ?? [] : [];
    const dieu = new Map();
    const loiCauTruc = [];
    for (const f of readdirSync(dir).filter((f) => /\.md$/.test(f)).sort()) {
      const c = docChuong(join(dir, f));
      const ds = [...c.dieu.keys()];
      const khai = (c.meta.dieu ?? []).map(String);
      if (ds.join(',') !== khai.join(',')) loiCauTruc.push(`${ma}/${f}: danh sách điều ở phần đầu khác với các tiêu đề "### Điều" trong file`);
      for (const [so, d] of c.dieu) dieu.set(so, { ...d, file: `${ma}/${f}`, chuong: c.meta.chuong ?? null });
    }
    vb.set(ma, { ma, info, chuThich, dieu, loiCauTruc });
  }
  return vb;
}

/** Các đoạn của một khoản: đoạn bắt đầu bằng "<khoản>." và các điểm a), b)... ngay sau nó. */
function doanCuaKhoan(d, khoan) {
  const i = d.doan.findIndex((x) => x.startsWith(`${khoan}.`));
  if (i < 0) return null;
  const out = [d.doan[i]];
  for (const x of d.doan.slice(i + 1)) {
    if (/^[a-zđ]\d?\)/.test(x)) out.push(x);
    else break;
  }
  return out;
}

/**
 * Kiểm một căn cứ { van_ban, dieu, khoan?, diem?, trich }.
 * Trả về danh sách lỗi (chuỗi). ngayThi: 'YYYY-MM-DD'.
 */
export function kiemCanCu(cc, vbs, dieuDaSua = []) {
  const loi = [];
  const v = vbs.get(String(cc?.van_ban));
  if (!v) return [`văn bản "${cc?.van_ban}" không có trong van-ban/ (có: ${[...vbs.keys()].join(', ')})`];
  const so = String(cc.dieu ?? '');
  const d = v.dieu.get(so);
  if (!d) return [`${v.ma}: không có Điều ${so} trong các chương đã tách (xem van-ban/${v.ma}/thong-tin.yaml)`];
  // Điều đã bị luật sửa đổi thay thế: trích từ văn bản sửa đổi, không trích bản gốc.
  for (const x of dieuDaSua) {
    if (x.van_ban !== v.ma || String(x.dieu) !== so) continue;
    if (x.khoan != null && cc.khoan != null && !x.khoan.map(String).includes(String(cc.khoan))) continue;
    return [`${v.ma} Điều ${so}${x.khoan ? ` (khoản ${x.khoan.join(', ')})` : ''}: ${x.ghi_chu} Trích từ ${x.thay_bang}.`];
  }
  let pham = d.doan;
  if (cc.khoan != null) {
    pham = doanCuaKhoan(d, cc.khoan);
    if (!pham) return [`${v.ma} Điều ${so}: không có khoản ${cc.khoan}`];
  }
  if (cc.diem != null) {
    const x = pham.find((p) => p.startsWith(`${cc.diem})`));
    if (!x) return [`${v.ma} Điều ${so}${cc.khoan != null ? ` khoản ${cc.khoan}` : ''}: không có điểm ${cc.diem}`];
    pham = [x];
  }
  const vanBan = chuanHoa(pham.join(' '));
  const trich = String(cc.trich ?? '');
  if (!chuanHoa(trich)) return [`${v.ma} Điều ${so}: thiếu "trich" (đoạn trích nguyên văn)`];
  let tu = 0;
  const cacPhan = trich.split(DAU_LUOC).map(chuanHoa).filter(Boolean);
  for (const phan of cacPhan) {
    const i = vanBan.indexOf(phan, tu);
    if (i < 0) {
      // tìm chỗ lệch đầu tiên để báo dễ sửa
      let k = 0;
      while (k < phan.length && vanBan.indexOf(phan.slice(0, k + 1), tu) >= 0) k++;
      const j = vanBan.indexOf(phan.slice(0, k), tu);
      loi.push(
        `${v.ma} Điều ${so}${cc.khoan != null ? ` khoản ${cc.khoan}` : ''}: đoạn trích không khớp từng chữ. ` +
          `Khớp tới: "…${phan.slice(Math.max(0, k - 30), k)}", trích tiếp "${phan.slice(k, k + 30)}…", luật ghi "${j >= 0 ? vanBan.slice(j + k, j + k + 30) : ''}…"`,
      );
      return loi;
    }
    tu = i + phan.length;
  }
  // Không trích phần có hiệu lực sau ngày thi.
  for (const ct of v.chuThich) {
    if (!ct.sau_ngay_thi) continue;
    const trungDieu = ct.dieu != null && String(ct.dieu) === so;
    const trungChuong = ct.dieu == null && ct.ca_chuong && ct.chuong === d.chuong;
    if (!trungDieu && !trungChuong) continue;
    const doanCT = ct.ca_dieu || ct.ca_chuong ? null : (ct.doan ?? []).map(chuanHoa);
    const dung = doanCT == null || cacPhan.some((ph) => doanCT.some((p) => p.includes(ph)));
    if (dung)
      loi.push(`${v.ma} Điều ${so}: phần này có hiệu lực từ ${ct.hieu_luc}, sau ngày thi (chú thích ${ct.so}: "${ct.noi_dung.slice(0, 120)}…"). Không dùng để ra câu hỏi.`);
  }
  return loi;
}
