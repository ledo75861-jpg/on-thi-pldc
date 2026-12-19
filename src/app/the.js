// Vẽ một thẻ học (dùng ở phần Học và hộp "Xem lại thẻ").
import { h } from './ui.js';
import { md, mdDong } from './md.js';
import { veLuat } from './luat.js';

export const TEN_LOAI = { 'khai-niem': 'Khái niệm', bay: 'Bẫy hay gặp', 'tinh-huong': 'Tình huống', 'tom-tat': 'Tóm tắt' };

export function veThe(t, { tenMuc } = {}) {
  return h(
    'article.the',
    h('div.the-nhan', h('b', TEN_LOAI[t.loai] ?? t.loai), t.doc_them ? h('span.chip', 'Đọc thêm') : null, h('span', `Mục ${t.muc}${tenMuc ? '. ' + tenMuc : ''}`)),
    h('h2', { style: { marginTop: '8px' }, html: mdDong(t.tieu_de) }),
    t.khoi.map((k) => {
      if (k.bay !== undefined)
        return h('div.bay', h('div.bay-tieu-de', h('span', { 'aria-hidden': 'true' }, '⚠'), h('span', { html: mdDong(k.bay) })), h('div', { html: md(k.md) }));
      if (k.hinh !== undefined)
        return h(
          'figure',
          // Hai bản hình (sáng/tối); CSS chỉ hiện bản khớp giao diện đang chọn.
          k.hinh_toi
            ? [h('img.hinh-sang', { src: k.hinh, alt: k.chu_thich, loading: 'lazy' }), h('img.hinh-toi', { src: k.hinh_toi, alt: k.chu_thich, loading: 'lazy' })]
            : h('img', { src: k.hinh, alt: k.chu_thich, loading: 'lazy' }),
          h('figcaption', k.chu_thich),
        );
      if (k.luat !== undefined) return veLuat(k.luat);
      return h('div.khoi', { html: md(k.md) });
    }),
    t.so_cu ? h('p.so-cu', '📘 ', t.so_cu) : null,
  );
}
