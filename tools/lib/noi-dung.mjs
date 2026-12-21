// Đọc nội dung các chương trong content/, kiểm định dạng (docs/data-format.md) và mở rộng biến thể.
// Dùng chung cho build (tạo dữ liệu cho trang) và script kiểm tra.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import * as yaml from 'js-yaml';
import { thayMau, timBien } from '../../src/core/mau.js';
import { mauChuaCoBanToi, loiXml } from './hinh.mjs';
import { kiemCanCu, chuanHoa } from './van-ban.mjs';

export const RE_MA_CHUONG = /^c[1-6]$/;
export const RE_ID = /^c[1-6]-[a-z0-9]+(-[a-z0-9]+)*$/;
export const DAP_AN_KHAC = 'Đáp án khác';
const LOAI_THE = ['khai-niem', 'bay', 'tinh-huong', 'tom-tat'];
const NHOM = ['luyen-tap', 'thi-thu'];
const DANG = ['khai-niem', 'tach-qppl', 'xac-dinh-loi', 'giai-doan', 'chia-thua-ke', 'tong-hop-hinh-phat', 'moc-thoi-han', 'kien-thuc-chung', 'khac'];
const LOAI_NGUON = ['luat', 'slide', 'giao-trinh', 'kien-thuc-chung'];
// Phương án phụ thuộc vị trí hoặc phương án khác: sai nghĩa khi xáo thứ tự.
const CAM_PHUONG_AN = [
  /\bcả\s+[A-D]\b/i,
  /\b[A-D]\s*(và|,|hoặc)\s*[A-D]\b/,
  /tất cả (các )?(đáp án|phương án|câu|ý)/i,
  /(đáp án|phương án|câu|ý) (trên|dưới)\b/i,
  /^(cả )?(hai|ba|bốn) (đáp án|phương án|câu|ý)/i,
  /\b(đáp án|phương án) [A-D]\b/i,
  /^cả .* đều (đúng|sai)/i,
];

export class LoiNoiDung {
  constructor() {
    this.loi = [];
    this.canhBao = [];
  }
  them(noi, thongBao) {
    this.loi.push({ noi, thongBao });
  }
  canh(noi, thongBao) {
    this.canhBao.push({ noi, thongBao });
  }
}

export function docYaml(file, loi) {
  try {
    return yaml.load(readFileSync(file, 'utf8'), { filename: file });
  } catch (e) {
    loi.them(file, 'YAML sai cú pháp: ' + e.message.split('\n')[0]);
    return undefined;
  }
}

const laChuoi = (x) => typeof x === 'string' && x.trim() !== '';
const ngayStr = (x) => (x instanceof Date ? x.toISOString().slice(0, 10) : String(x ?? ''));

function kiemTruong(obj, batBuoc, tuyChon, noi, loi) {
  if (!obj || typeof obj !== 'object' || Array.isArray(obj)) {
    loi.them(noi, 'phải là một đối tượng (các cặp khóa: giá trị)');
    return false;
  }
  for (const k of batBuoc) if (obj[k] === undefined || obj[k] === null || obj[k] === '') loi.them(noi, `thiếu trường bắt buộc "${k}"`);
  const hop = new Set([...batBuoc, ...tuyChon]);
  for (const k of Object.keys(obj)) if (!hop.has(k)) loi.them(noi, `trường lạ "${k}" (các trường hợp lệ: ${[...hop].join(', ')})`);
  return true;
}

/** Mọi chuỗi chữ trong một đối tượng (để tìm số hiệu văn bản cấm, chữ "tử hình"...). */
function moiChu(x, out = []) {
  if (typeof x === 'string') out.push(x);
  else if (Array.isArray(x)) x.forEach((y) => moiChu(y, out));
  else if (x && typeof x === 'object') Object.values(x).forEach((y) => moiChu(y, out));
  return out;
}

function kiemVanBanCam(obj, noi, loi, cfg) {
  const chu = moiChu(obj).join('\n');
  for (const c of cfg.van_ban_cam ?? [])
    if (chu.includes(c.so_hieu)) loi.them(noi, `nhắc tới ${c.ten} ${c.so_hieu}: văn bản này chưa có hiệu lực vào ngày thi, không dùng`);
}

function kiemCacCanCu(ds, noi, loi, ctx) {
  if (!Array.isArray(ds)) return loi.them(noi, '"can_cu" phải là danh sách { van_ban, dieu, khoan?, diem?, trich }');
  ds.forEach((cc, i) => {
    const n = `${noi} > can_cu[${i}]`;
    if (!kiemTruong(cc, ['van_ban', 'dieu', 'trich'], ['khoan', 'diem'], n, loi)) return;
    for (const e of kiemCanCu(cc, ctx.vanBan, ctx.cfg.dieu_da_sua ?? [])) loi.them(n, e);
  });
}

/* ------------------------------------------------------------------ */
/* Thẻ học                                                            */
/* ------------------------------------------------------------------ */

// Ước số dòng thẻ chiếm khi hiện: chữ 70 ký tự một dòng, hình khoảng 12 dòng, trích luật như chữ.
// Một màn hình laptop (1440×900) chứa khoảng 30 dòng như vậy.
const DAI_THE_NEN = 32;
const DAI_THE_TOI_DA = 45;
const dongChu = (s) => String(s ?? '').trim().split('\n').reduce((a, l) => a + Math.max(1, Math.ceil(l.length / 70)), 0);
export function uocDoDaiThe(t) {
  let n = 3;
  for (const k of t.khoi ?? []) {
    if (!k) continue;
    if (k.hinh !== undefined) n += 12;
    else if (k.luat !== undefined) n += 2 + dongChu(k.luat?.trich);
    else if (k.bay !== undefined) n += 2 + dongChu(k.md);
    else if (k.md !== undefined) n += dongChu(k.md) + 1;
  }
  return n;
}

function kiemHinh(k, nk, ch, loi, truoc) {
  kiemTruong(k, ['hinh', 'chu_thich'], [], nk, loi);
  if (laChuoi(k.hinh) && !existsSync(join(ch.dir, k.hinh))) return loi.them(nk, `không thấy file hình ${k.hinh} trong thư mục chương`);
  if (laChuoi(k.hinh) && /\.svg$/i.test(k.hinh)) {
    const svg = readFileSync(join(ch.dir, k.hinh), 'utf8');
    for (const e of loiXml(svg)) loi.them(nk, `hình ${k.hinh} ${e}`);
    const thieu = mauChuaCoBanToi(svg);
    if (thieu.length)
      loi.them(nk, `hình ${k.hinh} có màu viết cứng chưa có bản tối: ${thieu.join(', ')}. Dùng currentColor, khối @media (prefers-color-scheme: dark), hoặc màu trong BANG_TOI (tools/lib/hinh.mjs)`);
    // Chữ trong hình phải là chữ có trong đoạn văn đứng trước (đúng tên, đúng số).
    const chuHinh = [...svg.matchAll(/<text\b[^>]*>([\s\S]*?)<\/text>/g)].map((m) => m[1].replace(/<[^>]+>/g, '').trim()).filter(Boolean);
    const vanTruoc = chuanHoa(truoc?.md ?? '').toLowerCase();
    const so = chuHinh.join(' ').match(/\d+([.,]\d+)?/g) ?? [];
    for (const s of so) if (vanTruoc && !vanTruoc.includes(s)) loi.canh(nk, `hình ${k.hinh} có số "${s}" không thấy trong đoạn chữ ngay trước hình`);
  }
  if (laChuoi(k.chu_thich) && !/^Hình\s+\d+(\.\d+)*/.test(k.chu_thich)) loi.them(nk, 'chu_thich phải bắt đầu bằng "Hình <số>"');
  const so = String(k.chu_thich ?? '').match(/^Hình\s+(\d+(?:\.\d+)*)/)?.[1];
  if (so && !(truoc?.md && truoc.md.includes('Hình ' + so))) loi.them(nk, `hình phải đặt ngay sau đoạn md nhắc tới "Hình ${so}"`);
}

function kiemThe(t, noi, ch, loi, ctx) {
  if (!kiemTruong(t, ['id', 'muc', 'tieu_de', 'loai', 'khoi'], ['so_cu'], noi, loi)) return;
  if (!LOAI_THE.includes(t.loai)) loi.them(noi, `loai phải là một trong: ${LOAI_THE.join(', ')}`);
  if (!Array.isArray(t.khoi) || !t.khoi.length) return loi.them(noi, '"khoi" phải là danh sách khối nội dung, không rỗng');
  const soBay = t.khoi.filter((k) => k?.bay !== undefined).length;
  if (soBay > 1) loi.them(noi, `thẻ có ${soBay} bẫy; mỗi bẫy một thẻ riêng`);
  if (t.loai === 'bay' && soBay !== 1) loi.them(noi, 'thẻ loại bay phải có đúng một khối "bay"');
  const dai = uocDoDaiThe(t);
  if (dai > DAI_THE_TOI_DA) loi.them(noi, `thẻ quá dài (khoảng ${dai} dòng, tối đa ${DAI_THE_TOI_DA}); tách thành nhiều thẻ, mỗi thẻ một ý`);
  else if (dai > DAI_THE_NEN) loi.canh(noi, `thẻ hơi dài (khoảng ${dai} dòng, nên dưới ${DAI_THE_NEN})`);
  if (t.loai === 'khai-niem') {
    const dau = t.khoi[0]?.md;
    if (!dau || !/\?/.test(dau.split('\n').filter((x) => x.trim())[0] ?? '')) loi.them(noi, 'thẻ khái niệm mở đầu bằng một câu hỏi đời thường (dòng đầu của khối md đầu tiên có dấu "?")');
  }
  t.khoi.forEach((k, i) => {
    const nk = `${noi} > khoi[${i}]`;
    const loai = ['bay', 'hinh', 'luat', 'md'].filter((x) => k && k[x] !== undefined).slice(0, 1)[0];
    if (!loai) return loi.them(nk, 'mỗi khối phải có một trong các khóa: md, luat, hinh, bay');
    if (loai === 'md') kiemTruong(k, ['md'], [], nk, loi);
    else if (loai === 'bay') kiemTruong(k, ['bay', 'md'], [], nk, loi);
    else if (loai === 'hinh') kiemHinh(k, nk, ch, loi, t.khoi[i - 1]);
    else if (loai === 'luat') {
      kiemTruong(k, ['luat'], [], nk, loi);
      kiemCacCanCu([k.luat], nk, loi, ctx);
    }
  });
  kiemVanBanCam(t, noi, loi, ctx.cfg);
}

/* ------------------------------------------------------------------ */
/* Câu hỏi                                                            */
/* ------------------------------------------------------------------ */

const TRUONG_CAU = {
  batBuoc: ['id', 'dang', 'the', 'muc', 'nguon', 'de', 'dap_an', 'sai', 'giai_thich'],
  tuyChon: ['nhom', 'tinh_huong', 'can_cu', 'tinh', 'bien_the', 'so_cu', 'do_kho'],
};

/** Mở rộng một câu thành danh sách biến thể đã thay số. */
export function moRongCau(c) {
  const ds = Array.isArray(c.bien_the) && c.bien_the.length ? c.bien_the : [{}];
  return ds.map((b) => {
    const t = (s) => (s == null ? s : thayMau(s, b));
    return {
      de: t(c.de),
      dap_an: t(String(c.dap_an)),
      sai: (c.sai ?? []).map((s) => ({ chon: t(String(s.chon)), vi_sao: t(s.vi_sao) })),
      giai_thich: t(c.giai_thich),
    };
  });
}

function kiemNguon(c, noi, loi, ctx) {
  const n = c.nguon;
  if (!n || typeof n !== 'object') return loi.them(noi, `thiếu "nguon" ({ loai: ${LOAI_NGUON.join(' | ')}, ... })`);
  kiemTruong(n, ['loai'], ['chi_tiet', 'url', 'ngay_kiem_tra'], noi + ' > nguon', loi);
  if (!LOAI_NGUON.includes(n.loai)) loi.them(noi, `nguon.loai phải là một trong: ${LOAI_NGUON.join(', ')}`);
  if (n.loai === 'luat' && !(Array.isArray(c.can_cu) && c.can_cu.length)) loi.them(noi, 'câu theo luật phải có "can_cu" (điều, khoản, trích nguyên văn)');
  if ((n.loai === 'slide' || n.loai === 'giao-trinh') && !/(tr\.|trang|slide)\s*\d+/i.test(n.chi_tiet ?? ''))
    loi.them(noi, 'câu lý thuyết lấy từ slide/giáo trình phải ghi nguon.chi_tiet kèm số trang (vd "Slide chương 1, tr. 12")');
  const kc = /^c1-kc-/.test(c.id ?? '');
  if (kc !== (n.loai === 'kien-thuc-chung')) loi.them(noi, 'câu kiến thức chung: mã bắt đầu bằng c1-kc- và nguon.loai là kien-thuc-chung (cả hai cùng có hoặc cùng không)');
  if (n.loai === 'kien-thuc-chung') {
    const cfg = ctx.cfg.nguon_kien_thuc_chung;
    let host = '';
    try {
      const u = new URL(n.url);
      if (u.protocol !== 'https:' && u.protocol !== 'http:') throw new Error();
      host = u.hostname.replace(/^www\./, '');
    } catch {
      loi.them(noi, 'câu kiến thức chung phải có nguon.url (link trang nguồn)');
    }
    if (host && !(cfg.duoi_ten_mien.some((d) => host.endsWith(d)) || cfg.ten_mien.some((d) => host === d || host.endsWith('.' + d))))
      loi.them(noi, `nguồn ${host} không phải trang cơ quan nhà nước hay báo chính thống trong config/kiem-tra.yaml`);
    const nk = ngayStr(n.ngay_kiem_tra);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(nk)) loi.them(noi, 'câu kiến thức chung phải có nguon.ngay_kiem_tra dạng YYYY-MM-DD');
    else {
      const thi = new Date(ngayStr(ctx.cfg.ngay_thi));
      const d = new Date(nk);
      const homNay = new Date(new Date().toISOString().slice(0, 10));
      if (d > homNay) loi.them(noi, `ngay_kiem_tra ${nk} ở tương lai`);
      if ((thi - d) / 86400000 > cfg.toi_da_ngay_truoc_ngay_thi) loi.them(noi, `ngay_kiem_tra ${nk} quá cũ (hơn ${cfg.toi_da_ngay_truoc_ngay_thi} ngày trước ngày thi); kiểm lại nguồn`);
    }
    if (!/hiện nay/i.test(c.de ?? '')) loi.them(noi, 'câu kiến thức chung hỏi theo "hiện nay" (đề phải có chữ "hiện nay")');
  }
}

// tuy.deCu: câu của đề thi các năm trước (content/_de-cu/, xem tools/lib/de-cu.mjs). vi_tri là chữ cái của đáp án đúng
// trong đề gốc. Trang xáo câu và phương án mỗi lượt, nên chỗ nhắc tới phương án khác phải viết chữ cái gốc trong
// [[ ]] ("[[A]] và [[B]] đúng"); phương án như vậy (và "Tất cả đều đúng") giữ ở cuối. Câu tính số cần 3 biến thể như câu
// thường, biến thể đầu là số của đề gốc.
export function kiemCau(c, noi, ch, loi, ctx, tuy = {}) {
  const truong = tuy.deCu ? { batBuoc: [...TRUONG_CAU.batBuoc, 'vi_tri'], tuyChon: [...TRUONG_CAU.tuyChon.filter((k) => !['nhom', 'bien_the'].includes(k)), 'bien_the', 'sua_de'] } : TRUONG_CAU;
  if (!kiemTruong(c, truong.batBuoc, truong.tuyChon, noi, loi)) return;
  if (tuy.deCu) {
    if (!['A', 'B', 'C', 'D'].includes(c.vi_tri)) loi.them(noi, 'vi_tri phải là A, B, C hoặc D (chữ cái của đáp án đúng trong đề gốc)');
    const khac = (c.sai ?? []).findIndex((s) => String(s?.chon ?? '').trim() === DAP_AN_KHAC);
    if (khac >= 0 && (khac !== 2 || c.vi_tri === 'D')) loi.them(noi, `"${DAP_AN_KHAC}" phải là phương án cuối (D): đặt cuối danh sách sai và vi_tri khác D`);
    if (c.sua_de !== undefined && !laChuoi(c.sua_de)) loi.them(noi, 'sua_de phải là một đoạn chữ nói đã sửa gì so với đề gốc');
    const pa = [String(c.dap_an ?? ''), ...(c.sai ?? []).map((s) => String(s?.chon ?? ''))];
    for (const p of pa)
      if (CAM_PHUONG_AN.some((r) => r.test(p.replace(/\[\[[A-D]\]\]/g, '#'))))
        loi.them(noi, `phương án "${p}" nhắc phương án khác bằng chữ cái: viết chữ cái gốc trong [[ ]] (vd "[[A]] và [[B]] đúng") để trang đổi đúng chữ sau khi xáo`);
    for (const s of moiChu([c.sai?.map?.((x) => x?.vi_sao), c.giai_thich]))
      if (/(?<![\p{L}\p{N}])((phương án|đáp án|câu|Phương án|Đáp án|Câu) [A-D])(?![\p{L}\p{N}])|(?<![\p{L}\p{N}])[A-D]((,| và) ?[A-D])+ (đều )?(đúng|sai)/u.test(String(s).replace(/\[\[[A-D]\]\]/g, '#')))
        loi.them(noi, `lời giải nhắc phương án bằng chữ cái trần: viết [[A]]…[[D]] (chữ cái gốc) để trang đổi đúng chữ sau khi xáo`);
    for (const s of moiChu([c.de, c.dap_an, c.sai, c.giai_thich]))
      for (const m of String(s).matchAll(/\[\[([^\]]*)\]\]/g)) if (!/^[A-D]$/.test(m[1])) loi.them(noi, `"[[${m[1]}]]": trong [[ ]] chỉ được ghi một chữ cái A, B, C hoặc D`);
  } else if (moiChu([c.de, c.dap_an, c.sai, c.giai_thich]).some((s) => /\[\[/.test(String(s)))) loi.them(noi, '[[A]]…[[D]] chỉ dùng trong đề các năm trước');
  // Trang xáo thứ tự câu mỗi lượt, nên đề không được dựa vào câu khác ("câu 14", "câu trên"): chép tóm tắt tình huống vào đề.
  for (const s of moiChu([c.de, c.dap_an, c.sai?.map?.((x) => x?.chon)]))
    if (/(?<![\p{L}\p{N}])câu\s+(số\s+)?(\d+|trên|trước|sau|kế|tiếp|vừa rồi)(?![\p{L}\p{N}])/iu.test(String(s)))
      loi.them(noi, 'đề nhắc tới câu khác ("câu 14", "câu trên"); trang xáo thứ tự câu nên phải tóm tắt tình huống ngay trong đề');
  if (c.nhom !== undefined && !NHOM.includes(c.nhom)) loi.them(noi, `nhom phải là ${NHOM.join(' hoặc ')}`);
  if (!DANG.includes(c.dang)) loi.them(noi, `dang phải là một trong: ${DANG.join(', ')}`);
  if (c.do_kho !== undefined && ![1, 2, 3].includes(c.do_kho)) loi.them(noi, 'do_kho phải là 1, 2 hoặc 3');
  kiemNguon(c, noi, loi, ctx);
  if (c.can_cu !== undefined) kiemCacCanCu(c.can_cu, noi, loi, ctx);

  // 4 phương án: đáp án + 3 phương án sai. "Đáp án khác" luôn để cuối (trang không xáo nó).
  if (!Array.isArray(c.sai) || c.sai.length !== 3) loi.them(noi, 'cần đúng 3 phương án sai trong "sai" (cộng đáp án là 4 phương án)');
  else c.sai.forEach((s, i) => kiemTruong(s, ['chon', 'vi_sao'], [], `${noi} > sai[${i}]`, loi));
  const pa = [String(c.dap_an ?? ''), ...(c.sai ?? []).map((s) => String(s?.chon ?? ''))];
  for (const p of pa) {
    if (!tuy.deCu && CAM_PHUONG_AN.some((r) => r.test(p))) loi.them(noi, `phương án "${p}" phụ thuộc phương án khác (vd "Cả A và B đều đúng"); không dùng`);
    if (/đáp án khác/i.test(p) && p.trim() !== DAP_AN_KHAC) loi.them(noi, `viết đúng "${DAP_AN_KHAC}" để trang giữ phương án này ở cuối`);
  }
  if (new Set(pa.map((x) => chuanHoa(x).toLowerCase())).size !== pa.length) loi.them(noi, 'có hai phương án giống nhau');

  if (c.tinh_huong) {
    const hoi = (String(c.giai_thich ?? '').match(/\?/g) ?? []).length;
    if (hoi < 2) loi.them(noi, 'lời giải câu tình huống viết thành các câu hỏi đặt vào nhân vật (ít nhất 2 câu có dấu "?") rồi mới kết luận');
  }
  if (c.dang === 'tong-hop-hinh-phat' && !/hình phạt chung|còn phải chấp hành/i.test(c.de ?? ''))
    loi.them(noi, 'câu tổng hợp hình phạt phải hỏi rõ "hình phạt chung" hay "(phần) còn phải chấp hành"');
  for (const s of moiChu([c.de, c.dap_an, c.sai]))
    if (/tử hình/i.test(s)) {
      loi.them(noi, 'không ra câu hỏi có hình phạt tử hình (phần này đang chuyển tiếp; xem docs/can-hoi-thay-co.md)');
      break;
    }

  // Biến thể và script tính số.
  const bien = new Set();
  for (const s of moiChu([c.de, c.dap_an, c.sai, c.giai_thich])) for (const b of timBien(s)) bien.add(b);
  if (c.tinh !== undefined) {
    if (!laChuoi(c.tinh) || !existsSync(join(ch.dir, c.tinh))) loi.them(noi, `không thấy script tính "${c.tinh}" trong thư mục chương`);
    const itNhat = 3;
    if (!Array.isArray(c.bien_the) || c.bien_the.length < itNhat) loi.them(noi, `câu tính số cần ít nhất ${itNhat} biến thể trong "bien_the"`);
    else ctx.viecTinh.push({ noi, script: join(ch.dir, c.tinh), bien_the: c.bien_the });
  } else if (['chia-thua-ke', 'tong-hop-hinh-phat'].includes(c.dang)) loi.them(noi, `câu dạng ${c.dang} là câu tính số: cần "tinh" (script Python) và "bien_the"`);
  if (bien.size && !Array.isArray(c.bien_the)) loi.them(noi, `dùng {{${[...bien][0]}}} nhưng không có bien_the`);
  if (Array.isArray(c.bien_the)) {
    c.bien_the.forEach((b, i) => {
      if (!b || typeof b !== 'object' || Array.isArray(b)) return loi.them(noi, `bien_the[${i}] phải là các cặp tên: giá trị`);
      for (const x of bien) if (!(x in b)) loi.them(noi, `bien_the[${i}] thiếu giá trị cho {{${x}}}`);
    });
    try {
      for (const [i, v] of moRongCau(c).entries()) {
        const p = [v.dap_an, ...v.sai.map((s) => s.chon)].map((x) => chuanHoa(x).toLowerCase());
        if (new Set(p).size !== p.length) loi.them(noi, `bien_the[${i}]: có hai phương án trùng nhau sau khi thay số`);
      }
    } catch (e) {
      loi.them(noi, e.message);
    }
  }
  kiemVanBanCam(c, noi, loi, ctx.cfg);
}

/* ------------------------------------------------------------------ */
/* Chương                                                             */
/* ------------------------------------------------------------------ */

export function docNoiDung(goc, ctx) {
  const loi = new LoiNoiDung();
  ctx.viecTinh = [];
  const chuong = [];
  if (!existsSync(goc)) return { chuong, loi };
  const thuMuc = readdirSync(goc, { withFileTypes: true })
    .filter((d) => d.isDirectory() && !d.name.startsWith('_'))
    .map((d) => d.name)
    .sort();
  const idDaCo = new Map();
  for (const ma of thuMuc) {
    const dir = join(goc, ma);
    if (!RE_MA_CHUONG.test(ma)) {
      loi.them(dir, 'tên thư mục chương phải là c1 … c6');
      continue;
    }
    const ch = { ma, dir };
    const info = existsSync(join(dir, 'chuong.yaml')) ? docYaml(join(dir, 'chuong.yaml'), loi) : loi.them(dir, 'thiếu chuong.yaml');
    if (!info) continue;
    kiemTruong(info, ['ma', 'so', 'ten', 'muc'], ['gioi_thieu', 'doi_chieu_slide', 'doc_them'], join(dir, 'chuong.yaml'), loi);
    if (info.ma !== ma) loi.them(join(dir, 'chuong.yaml'), `ma phải là "${ma}" (trùng tên thư mục)`);
    const muc = info.muc && typeof info.muc === 'object' ? info.muc : {};
    // doc_them: true (cả chương) hoặc danh sách mục "Đọc thêm" (ngoài trọng tâm thi, xếp cuối, không vào thi thử).
    if (info.doc_them !== undefined && info.doc_them !== true && !(Array.isArray(info.doc_them) && info.doc_them.every((m) => String(m) in muc)))
      loi.them(join(dir, 'chuong.yaml'), 'doc_them phải là true hoặc danh sách mục có trong "muc"');
    const mucDocThem = (m) => info.doc_them === true || (Array.isArray(info.doc_them) && info.doc_them.map(String).includes(String(m)));
    const the = existsSync(join(dir, 'the.yaml')) ? docYaml(join(dir, 'the.yaml'), loi) ?? [] : [];
    const cauHoi = existsSync(join(dir, 'cau-hoi.yaml')) ? docYaml(join(dir, 'cau-hoi.yaml'), loi) ?? [] : [];
    if (!Array.isArray(the)) loi.them(join(dir, 'the.yaml'), 'phải là danh sách thẻ');
    if (!Array.isArray(cauHoi)) loi.them(join(dir, 'cau-hoi.yaml'), 'phải là danh sách câu hỏi');
    const ds = [...(Array.isArray(the) ? the.map((x) => ['the', x]) : []), ...(Array.isArray(cauHoi) ? cauHoi.map((x) => ['cau', x]) : [])];
    const idThe = new Set((Array.isArray(the) ? the : []).map((t) => t?.id));
    for (const [kieu, x] of ds) {
      const noi = `${ma}/${kieu === 'the' ? 'the' : 'cau-hoi'}.yaml > ${x?.id ?? '(chưa có id)'}`;
      if (x?.id !== undefined) {
        if (!RE_ID.test(x.id) || !x.id.startsWith(ma + '-')) loi.them(noi, `mã phải có dạng ${ma}-chu-thuong-khong-dau`);
        if (idDaCo.has(x.id)) loi.them(noi, `mã trùng với ${idDaCo.get(x.id)}`);
        idDaCo.set(x.id, noi);
      }
      if (kieu === 'cau' && x?.nhom === 'thi-thu' && mucDocThem(x.muc)) loi.them(noi, `câu để riêng cho thi thử nằm trong mục Đọc thêm (${x.muc}); không đưa phần Đọc thêm vào thi thử`);
      if (x?.muc !== undefined && !(String(x.muc) in muc)) loi.them(noi, `muc "${x.muc}" không có trong chuong.yaml`);
      if (kieu === 'the') kiemThe(x, noi, ch, loi, ctx);
      else {
        kiemCau(x, noi, ch, loi, ctx);
        if (x?.the !== undefined && !idThe.has(x.the)) loi.them(noi, `thẻ "${x.the}" không có trong ${ma}/the.yaml`);
      }
    }
    chuong.push({ ...info, dir, the: Array.isArray(the) ? the : [], cauHoi: Array.isArray(cauHoi) ? cauHoi : [] });
  }
  return { chuong, loi };
}
