#!/usr/bin/env node
// Build trang tĩnh vào dist/.
//   node tools/build.mjs                      dùng content/
//   node tools/build.mjs --noi-dung <thư mục> dùng thư mục nội dung khác (vd dữ liệu thử)
//   node tools/build.mjs --xem-thu            vẫn build khi nội dung còn lỗi (chỉ để xem trên máy)
//
// Danh sách chương được tạo tự động từ các thư mục trong content/.
import { mkdirSync, rmSync, writeFileSync, readFileSync, cpSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import * as esbuild from 'esbuild';
import * as yaml from 'js-yaml';
import { docNoiDung, moRongCau, DAP_AN_KHAC } from './lib/noi-dung.mjs';
import { docVanBan } from './lib/van-ban.mjs';
import { ghepDe } from './lib/ghep-de.mjs';
import { docDeCu, thuTuGoc, laPhuongAnCuoi } from './lib/de-cu.mjs';
import { banSang, banToi, tenBanToi } from './lib/hinh.mjs';

const args = process.argv.slice(2);
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const DIST = 'dist';
const nhanh = args.includes('--khong-nen');

const cfgKiem = yaml.load(readFileSync('config/kiem-tra.yaml', 'utf8'));
const cauHinh = yaml.load(readFileSync(lay('--cau-hinh') ?? 'config/site.yaml', 'utf8'));
const vanBan = docVanBan('van-ban');
const ctx = { cfg: cfgKiem, vanBan };
const thuMucNoiDung = lay('--noi-dung') ?? 'content';
const { chuong, loi } = docNoiDung(thuMucNoiDung, ctx);
const deCu = docDeCu(thuMucNoiDung, chuong, loi, ctx);
if (loi.loi.length) {
  for (const e of loi.loi) console.error(`✗ ${e.noi}: ${e.thongBao}`);
  console.error(`\nNội dung có ${loi.loi.length} lỗi. Chạy "npm run kiem-tra" để xem chi tiết.`);
  if (!args.includes('--xem-thu')) process.exit(1);
  console.error('(--xem-thu: vẫn build để xem trước, KHÔNG dùng để đăng trang)');
}

function xuatHinh(tu, den) {
  mkdirSync(den, { recursive: true });
  for (const ten of readdirSync(tu, { withFileTypes: true })) {
    const a = join(tu, ten.name);
    const b = join(den, ten.name);
    if (ten.isDirectory()) xuatHinh(a, b);
    else if (/\.svg$/i.test(ten.name)) {
      const svg = readFileSync(a, 'utf8');
      writeFileSync(b, banSang(svg));
      writeFileSync(tenBanToi(b), banToi(svg));
    } else if (!/\.py$/.test(ten.name)) cpSync(a, b);
  }
}

rmSync(DIST, { recursive: true, force: true });
mkdirSync(join(DIST, 'data'), { recursive: true });
const bam = (s) => createHash('sha1').update(s).digest('hex');

// Điều luật kèm theo câu và thẻ: cả điều (để "Xem điều luật" ngay tại câu hỏi), đánh dấu đoạn được trích.
function dieuLuat(cc) {
  const v = vanBan.get(String(cc.van_ban));
  const d = v?.dieu.get(String(cc.dieu));
  if (!d) return null;
  return {
    van_ban: v.info.ten,
    so_hieu: v.info.so_hieu,
    dieu: d.so,
    ten: d.ten,
    khoan: cc.khoan ?? null,
    diem: cc.diem ?? null,
    trich: cc.trich,
    doan: d.doan,
  };
}

const NHAN_NGUON = { luat: 'Văn bản luật', slide: 'Slide', 'giao-trinh': 'Giáo trình', 'kien-thuc-chung': 'Tra cứu' };
function xuatNguon(n) {
  const out = { loai: n.loai, mo_ta: [NHAN_NGUON[n.loai], n.chi_tiet].filter(Boolean).join(': ') };
  if (n.url) out.url = n.url;
  if (n.ngay_kiem_tra) out.ngay_kiem_tra = n.ngay_kiem_tra instanceof Date ? n.ngay_kiem_tra.toISOString().slice(0, 10) : String(n.ngay_kiem_tra);
  return out;
}

function xuatCau(c) {
  return {
    id: c.id,
    the: c.the,
    muc: String(c.muc),
    dang: c.dang,
    tinh_huong: !!c.tinh_huong,
    nguon: xuatNguon(c.nguon),
    so_cu: c.so_cu ?? null,
    luat: (c.can_cu ?? []).map(dieuLuat).filter(Boolean),
    bt: moRongCau(c).map((b) => ({
      de: b.de,
      // "Đáp án khác" luôn để cuối; trang xáo các phương án còn lại.
      pa: [{ chon: b.dap_an, dung: true }, ...b.sai.map((s) => ({ chon: s.chon, vi_sao: s.vi_sao }))].map((p) => (p.chon.trim() === DAP_AN_KHAC ? { ...p, cuoi: true } : p)),
      giai_thich: b.giai_thich,
    })),
  };
}

function xuatThe(t, ma) {
  return {
    ...t,
    muc: String(t.muc),
    khoi: t.khoi.map((k) => {
      if (k.hinh) return { ...k, hinh: `data/${ma}/${k.hinh}`, ...(/\.svg$/i.test(k.hinh) ? { hinh_toi: `data/${ma}/${tenBanToi(k.hinh)}` } : {}) };
      if (k.luat) return { luat: dieuLuat(k.luat) };
      return k;
    }),
  };
}

const index = [];
const kho = {};
// "Đọc thêm": chương hoặc mục ngoài trọng tâm thi (chuong.yaml: doc_them). Xếp cuối, có nhãn, không vào thi thử.
const laDocThem = (ch, muc) => ch.doc_them === true || (Array.isArray(ch.doc_them) && ch.doc_them.map(String).includes(String(muc)));
const xepCuoi = (ds, f) => [...ds.filter((x) => !f(x)), ...ds.filter(f)];
for (const ch of chuong) {
  const luyen = (x) => (x.nhom ?? 'luyen-tap') === 'luyen-tap';
  const du = {
    ma: ch.ma,
    so: ch.so,
    ten: ch.ten,
    doc_them: ch.doc_them === true,
    muc_doc_them: Object.keys(ch.muc).map(String).filter((k) => laDocThem(ch, k)),
    muc: Object.fromEntries(xepCuoi(Object.entries(ch.muc), ([k]) => laDocThem(ch, k)).map(([k, v]) => [String(k), v])),
    gioi_thieu: ch.gioi_thieu ?? null,
    doi_chieu_slide: ch.doi_chieu_slide !== false,
    the: xepCuoi(ch.the, (t) => laDocThem(ch, t.muc)).map((t) => ({ ...xuatThe(t, ch.ma), doc_them: laDocThem(ch, t.muc) })),
    cau: xepCuoi(ch.cauHoi.filter(luyen), (c) => laDocThem(ch, c.muc)).map((c) => ({ ...xuatCau(c), doc_them: laDocThem(ch, c.muc) })),
  };
  writeFileSync(join(DIST, 'data', ch.ma + '.json'), JSON.stringify(du));
  if (existsSync(join(ch.dir, 'hinh'))) xuatHinh(join(ch.dir, 'hinh'), join(DIST, 'data', ch.ma, 'hinh'));
  index.push({ ma: ch.ma, so: ch.so, ten: ch.ten, doc_them: du.doc_them, so_the: du.the.length, so_cau: du.cau.length, doi_chieu_slide: du.doi_chieu_slide, phien_ban: bam(JSON.stringify(du)).slice(0, 10) });
  // Câu để riêng chỉ dùng trong đề thi thử, không có trong phần luyện tập.
  kho[ch.ma] = ch.cauHoi.filter((x) => x.nhom === 'thi-thu' && !laDocThem(ch, x.muc)).map(xuatCau);
}
index.sort((a, b) => Number(a.doc_them) - Number(b.doc_them) || a.so - b.so);

const tt = cauHinh.thi_thu;
const ghep = ghepDe(kho, tt);
console.log(`Thi thử: ${ghep.de.length} đề.${ghep.gioiHan.length ? ' Phần giới hạn số đề: ' + ghep.gioiHan.join('; ') + '.' : ''}`);
const dung = new Set(ghep.de.flatMap((d) => d.cau));
// Đề các năm trước: pa theo thứ tự đề gốc, ghi chữ cái gốc (goc) để thay [[A]]…[[D]] sau khi xáo; phương án nhắc
// phương án khác hay "Tất cả đều..." giữ cuối (laPhuongAnCuoi).
const cauDeCu = deCu.flatMap((d) =>
  d.cau.map((c) => {
    const x = xuatCau(c);
    const pa = (b) => thuTuGoc(c, b.pa).map((p, i) => ({ ...p, goc: 'ABCD'[i], ...(laPhuongAnCuoi(p.chon) ? { cuoi: true } : {}) }));
    return { ...x, de_cu: true, sua_de: c.sua_de ?? null, bt: x.bt.map((b) => ({ ...b, pa: pa(b) })) };
  }),
);
writeFileSync(
  join(DIST, 'data', 'thi-thu.json'),
  JSON.stringify({
    cau_hinh: tt,
    de: ghep.de,
    de_cu: deCu.map((d) => ({ so: d.so, ten: d.ten, mo_ta: d.mo_ta, cau: d.cau.map((c) => c.id) })),
    cau: [...Object.values(kho).flat().filter((c) => dung.has(c.id)), ...cauDeCu],
  }),
);
writeFileSync(
  join(DIST, 'data', 'index.json'),
  JSON.stringify({
    chuong: index,
    so_de_thi: ghep.de.length,
    de_cu: deCu.map((d) => ({ so: d.so, ten: d.ten })),
    luyen_tap: cauHinh.luyen_tap,
    bao_loi: cauHinh.bao_loi,
    ngay_thi: String(cfgKiem.ngay_thi instanceof Date ? cfgKiem.ngay_thi.toISOString().slice(0, 10) : cfgKiem.ngay_thi),
    thi_thu: { thoi_gian_phut: tt.thoi_gian_phut, so_cau: Object.values(tt.theo_chuong).reduce((a, b) => a + b, 0), thang_diem: tt.thang_diem, theo_chuong: tt.theo_chuong },
  }),
);

const phienBan = bam(JSON.stringify(index) + Date.now()).slice(0, 10);
await esbuild.build({
  entryPoints: { app: 'src/app/main.js' },
  bundle: true,
  format: 'esm',
  outdir: DIST,
  minify: !nhanh,
  sourcemap: nhanh,
  target: ['es2020'],
  define: { __PHIEN_BAN__: JSON.stringify(phienBan) },
  logLevel: 'warning',
});
await esbuild.build({
  entryPoints: { sw: 'src/sw.js' },
  bundle: true,
  format: 'iife',
  outdir: DIST,
  minify: !nhanh,
  define: { __PHIEN_BAN__: JSON.stringify(phienBan) },
  logLevel: 'warning',
});
cpSync('site', DIST, { recursive: true });
writeFileSync(join(DIST, '.nojekyll'), '');
const tong = index.reduce((s, c) => ({ the: s.the + c.so_the, cau: s.cau + c.so_cau }), { the: 0, cau: 0 });
console.log(`Build xong vào ${DIST}/: ${index.length} chương, ${tong.the} thẻ, ${tong.cau} câu luyện tập, ${ghep.de.length} đề thi thử, ${deCu.length} đề các năm trước.`);
