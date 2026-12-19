#!/usr/bin/env node
// Script kiểm tra dùng chung cho mọi thread nội dung. Chạy trên máy và trong CI (mỗi pull request).
//
//   npm run kiem-tra                         kiểm toàn bộ content/
//   npm run kiem-tra -- --chuong c2          chỉ in lỗi của chương c2
//   npm run kiem-tra -- --canh-bao           in cả cảnh báo (không chặn PR)
//   npm run kiem-tra -- --noi-dung <thư mục> kiểm thư mục khác (dùng cho test)
//
// Kiểm:
//  1. Định dạng dữ liệu và hình (docs/data-format.md).
//  2. Đoạn trích luật khớp từng chữ với van-ban/, không trích phần có hiệu lực sau ngày thi,
//     không nhắc tới văn bản chưa có hiệu lực (config/kiem-tra.yaml).
//  3. Câu kiến thức chung có nguồn chính thống, ngày kiểm tra.
//  4. Chạy lại script tính số (Python) cho mọi biến thể.
//  5. Cấu trúc van-ban/ (danh sách điều khớp tiêu đề).
//  6. Độ cân phương án (tools/lib/can-phuong-an.mjs, chỉ cảnh báo): độ dài đáp án đúng so với phương án sai,
//     tỉ lệ trúng khi luôn chọn phương án dài nhất, chia phe Có/Không 2-2. Chương áp dụng: config/kiem-tra.yaml.
//  7. Đề thi các năm trước (content/_de-cu/, tools/lib/de-cu.mjs).
// Chỉ in câu, thẻ bị lỗi và một dòng tổng kết.
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import * as yaml from 'js-yaml';
import { docNoiDung } from './lib/noi-dung.mjs';
import { docVanBan } from './lib/van-ban.mjs';
import { doChuong } from './lib/can-phuong-an.mjs';
import { docDeCu } from './lib/de-cu.mjs';

const args = process.argv.slice(2);
const lay = (ten) => {
  const i = args.indexOf(ten);
  return i >= 0 ? args[i + 1] : undefined;
};
const thuMuc = lay('--noi-dung') ?? 'content';
const chiChuong = lay('--chuong')?.split(',');
const inCanhBao = args.includes('--canh-bao');

const cfg = yaml.load(readFileSync(lay('--cau-hinh') ?? 'config/kiem-tra.yaml', 'utf8'));
const vanBan = docVanBan(lay('--van-ban') ?? 'van-ban');
const ctx = { cfg, vanBan };
const { chuong, loi } = docNoiDung(thuMuc, ctx);
for (const v of vanBan.values()) for (const e of v.loiCauTruc) loi.them('van-ban', e);
// Đề thi các năm trước (content/_de-cu/): kiểm như câu thường, giữ thứ tự phương án của đề gốc.
const deCu = docDeCu(thuMuc, chuong, loi, ctx);

// Script tính số: chạy một lần cho cả lô bằng Python.
if (ctx.viecTinh.length) {
  const r = spawnSync('python3', ['-I', 'tools/tinh/chay.py'], { input: JSON.stringify(ctx.viecTinh), encoding: 'utf8' });
  if (r.status !== 0) loi.them('tools/tinh/chay.py', 'không chạy được python3: ' + (r.stderr || r.error?.message));
  else for (const e of JSON.parse(r.stdout)) loi.them(e.noi, e.loi);
}

// Đếm số câu so với hướng dẫn (chỉ nhắc).
const dem = [];
for (const c of chuong) {
  const yc = cfg.so_cau?.[c.ma];
  const luyen = c.cauHoi.filter((q) => (q.nhom ?? 'luyen-tap') === 'luyen-tap');
  const rieng = c.cauHoi.filter((q) => q.nhom === 'thi-thu');
  const th = luyen.filter((q) => q.tinh_huong).length;
  dem.push(`${c.ma}: ${c.the.length} thẻ, ${luyen.length} câu luyện (${th} tình huống), ${rieng.length} câu để riêng`);
  if (yc) {
    if (luyen.length < yc.luyen_tap) loi.canh(c.ma, `mới có ${luyen.length}/${yc.luyen_tap} câu luyện tập`);
    if (rieng.length < yc.thi_thu) loi.canh(c.ma, `mới có ${rieng.length}/${yc.thi_thu} câu để riêng cho thi thử`);
  }
  const cpa = cfg.can_phuong_an;
  if (cpa?.chuong?.includes(c.ma)) {
    const r = doChuong(c.ma, c.cauHoi, cpa);
    for (const e of r.canhCau) loi.canh(e.noi, e.thongBao);
    for (const t of r.canhChuong) loi.canh(c.ma, t);
    dem.push(
      `  độ cân phương án: (a) ${r.lechQua}/${r.coSo} câu lệch độ dài, ` +
        `(b) chọn dài nhất trúng ${Math.round(r.tiLeDaiNhat * 100)}%, (c) ${r.chiaPheLech} câu Có/Không chưa chia 2-2`,
    );
  }
  const tl = cfg.ti_le_tinh_huong_toi_thieu?.[c.ma];
  if (tl && luyen.length && th / luyen.length < tl) loi.canh(c.ma, `câu tình huống ${th}/${luyen.length}, cần ít nhất ${Math.round(tl * 100)}%`);
}

if (deCu.length) dem.push(`Đề các năm trước: ${deCu.map((d) => `${d.ten} (${d.cau.length} câu)`).join(', ')}`);

const hop = (x) => !chiChuong || chiChuong.some((m) => x.noi.startsWith(m + '/') || x.noi === m || x.noi.includes(`/${m}/`));
const loiIn = loi.loi.filter(hop);
const canhIn = loi.canhBao.filter(hop);
// Gom theo nơi (câu, thẻ) để mỗi câu lỗi in một khối.
const theoNoi = new Map();
for (const e of loiIn) {
  const k = e.noi.split(' > ').slice(0, 2).join(' > ');
  if (!theoNoi.has(k)) theoNoi.set(k, []);
  theoNoi.get(k).push(e.noi === k ? e.thongBao : `${e.noi.slice(k.length + 3)}: ${e.thongBao}`);
}
for (const [k, ds] of theoNoi) {
  console.log(`✗ ${k}`);
  for (const d of ds) console.log(`    ${d}`);
}
if (inCanhBao) for (const e of canhIn) console.log(`⚠ ${e.noi}: ${e.thongBao}`);
const tongThe = chuong.reduce((s, c) => s + c.the.length, 0);
const tongCau = chuong.reduce((s, c) => s + c.cauHoi.length, 0);
const tongDieu = [...vanBan.values()].reduce((s, v) => s + v.dieu.size, 0);
console.log(
  `\n${dem.join('\n')}${dem.length ? '\n' : ''}` +
    `Đã kiểm ${chuong.length} chương (${tongThe} thẻ, ${tongCau} câu, ${ctx.viecTinh.length} câu tính số), ${vanBan.size} văn bản luật (${tongDieu} điều).\n` +
    `${theoNoi.size} thẻ/câu lỗi (${loiIn.length} lỗi), ${canhIn.length} cảnh báo${inCanhBao ? '' : ' (xem bằng --canh-bao)'}.`,
);
process.exit(loiIn.length ? 1 : 0);
