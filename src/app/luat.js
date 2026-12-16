// Hiện điều luật: đoạn trích, và "Xem cả điều" mở toàn văn điều đó (đoạn được trích tô sáng).
import { h } from './ui.js';

const chuan = (s) => String(s ?? '').normalize('NFC').replace(/\s+/g, ' ').trim();

function viTri(l) {
  return [`Điều ${l.dieu}`, l.khoan != null ? `khoản ${l.khoan}` : null, l.diem != null ? `điểm ${l.diem}` : null].filter(Boolean).join(' ');
}

/** Đoạn nào của điều chứa phần được trích (để tô sáng). */
function doanDuocTrich(l) {
  const phan = String(l.trich ?? '')
    .split(/\s*(?:\[\s*(?:\.\.\.|…)\s*\]|…|\.\.\.)\s*/)
    .map(chuan)
    .filter(Boolean);
  return new Set(l.doan.map((d, i) => (phan.some((p) => chuan(d).includes(p.slice(0, 40))) ? i : -1)).filter((i) => i >= 0));
}

export function veLuat(l, { moSan = false } = {}) {
  if (!l) return null;
  const sang = doanDuocTrich(l);
  return h(
    'div.luat',
    h('div.luat-dau', h('span.luat-nguon', `${l.van_ban} (${l.so_hieu}) · `), h('strong', viTri(l))),
    h('blockquote.luat-trich', l.trich),
    h(
      'details.luat-ca-dieu',
      { open: moSan || null },
      h('summary', `Xem cả Điều ${l.dieu}${l.ten ? '. ' + l.ten : ''}`),
      h('div.luat-than', l.doan.map((d, i) => h('p', { class: sang.has(i) ? 'duoc-trich' : null }, d))),
    ),
  );
}
