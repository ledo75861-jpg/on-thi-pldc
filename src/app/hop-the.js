// Hộp thoại "Xem lại thẻ", nút "Báo lỗi câu này", phần nguồn hiện sau khi trả lời.
import { h } from './ui.js';
import { timThe, layChuong } from './du-lieu.js';
import { veThe } from './the.js';
import { veLuat } from './luat.js';

function moHop(tieuDe, noiDung) {
  const dong = h('button.nut-icon', { type: 'button', 'aria-label': 'Đóng' }, '✕');
  const hop = h('dialog', { 'aria-label': tieuDe }, h('div.hop-dau', h('strong', tieuDe), dong), h('div.hop-than', noiDung));
  dong.onclick = () => hop.close();
  hop.addEventListener('close', () => hop.remove());
  hop.addEventListener('click', (e) => {
    if (e.target === hop) hop.close();
  });
  document.body.append(hop);
  hop.showModal();
}

export async function moTheTrongHop(idThe) {
  const t = await timThe(idThe);
  if (!t) return;
  const ch = await layChuong(idThe.split('-')[0]);
  moHop('Xem lại thẻ', veThe(t, { tenMuc: ch.muc[t.muc] }));
}

export function moLuatTrongHop(luat) {
  moHop('Điều luật', luat.map((l) => veLuat(l, { moSan: true })));
}

export function nutBaoLoi(baoLoi, c, traLoi) {
  let href = null;
  try {
    if (baoLoi?.form_url) {
      const url = new URL(baoLoi.form_url);
      if (baoLoi.truong_ma_cau) url.searchParams.set(baoLoi.truong_ma_cau, c.id);
      href = url.href;
    } else if (baoLoi?.github_repo) {
      const url = new URL(`https://github.com/${baoLoi.github_repo}/issues/new`);
      url.searchParams.set('title', `Báo lỗi câu ${c.id}`);
      url.searchParams.set('body', `Mã câu: ${c.id}\nĐề: ${traLoi?.de ?? ''}\nMình chọn: ${traLoi?.chon ?? ''}\n\nLỗi là gì:\n`);
      href = url.href;
    }
  } catch {
    return null;
  }
  return href ? h('a.nut.nut-nhat', { href, target: '_blank', rel: 'noopener' }, 'Báo lỗi câu này') : null;
}

/** Nguồn, mã câu, ngày kiểm tra: chỉ hiện sau khi trả lời (tên mã có thể lộ đáp án). */
export function dongNguon(c) {
  const n = c.nguon;
  return h(
    'div.nguon',
    'Nguồn: ',
    n.url ? h('a', { href: n.url, target: '_blank', rel: 'noopener' }, n.mo_ta || n.url) : n.mo_ta,
    n.ngay_kiem_tra ? ` · kiểm tra ngày ${n.ngay_kiem_tra.split('-').reverse().join('/')}` : '',
    c.luat?.length ? ` · ${c.luat.map((l) => `${l.van_ban} Điều ${l.dieu}`).join('; ')}` : '',
    ` · Mã câu: ${c.id}`,
  );
}
