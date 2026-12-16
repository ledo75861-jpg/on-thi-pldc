// Vẽ một câu trắc nghiệm và chấm (luyện tập).
import { h } from './ui.js';
import { md, mdDong } from './md.js';
import { thuTuPhuongAn } from './chon-luot.js';

export const CHU = ['A', 'B', 'C', 'D'];

export const deCau = (bt) => h('div.cau-de', { html: md(bt.de) });

/** Phương án đã xáo ("Đáp án khác" luôn cuối). onTraLoi(dung, phuongAn) gọi một lần khi chọn. */
export function phuongAnTracNghiem(bt, onTraLoi) {
  const ds = thuTuPhuongAn(bt.pa).map((i) => bt.pa[i]);
  let xong = false;
  const nut = ds.map((p, i) =>
    h(
      'button.pa',
      { type: 'button', 'aria-keyshortcuts': `${CHU[i]} ${i + 1}`, onclick: () => chon(i) },
      h('span.phim', { 'aria-hidden': 'true' }, CHU[i]),
      h('span.nd', { html: mdDong(p.chon) }),
      h('span.dau-kq', { 'aria-hidden': 'true' }),
    ),
  );
  function chon(i) {
    if (xong || !nut[i]) return;
    xong = true;
    danhDau(nut, ds, i);
    onTraLoi(!!ds[i].dung, ds[i]);
  }
  return { el: h('div.phuong-an', { role: 'group', 'aria-label': 'Các phương án' }, nut), chon, soPhuongAn: ds.length };
}

/** Tô đúng/sai và hiện lý do sai cho mọi phương án sai. */
export function danhDau(nut, ds, chon) {
  ds.forEach((p, j) => {
    const b = nut[j];
    b.disabled = true;
    b.style.borderColor = '';
    const dau = b.querySelector('.dau-kq');
    if (p.dung) {
      b.classList.add('dung');
      dau.textContent = '✓';
    } else {
      if (j === chon) {
        b.classList.add('sai');
        dau.textContent = '✗';
      }
      b.append(h('span.vi-sao', { html: mdDong('Sai vì: ' + p.vi_sao) }));
    }
  });
}

export function hopKetQua(dung, bt, chuaTraLoi = false) {
  return h(
    'div.ket-qua',
    { class: dung ? 'dung' : 'sai', role: 'status' },
    h('div.ket-qua-dau', h('span', { 'aria-hidden': 'true' }, dung ? '✓' : '✗'), dung ? 'Đúng' : chuaTraLoi ? 'Chưa trả lời' : 'Chưa đúng'),
    h('div', { html: md(bt.giai_thich) }),
  );
}
