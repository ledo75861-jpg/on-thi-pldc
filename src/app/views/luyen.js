// Phần Luyện tập: mỗi lượt N câu. Câu sai ở lượt trước quay lại trước tiên; đúng 2 lần liên tiếp thì đã thuộc.
import { h, thanhTienDo, dangGo, xoaVa } from '../ui.js';
import { chonLuot } from '../chon-luot.js';
import { layChuong } from '../du-lieu.js';
import { trangThaiCau, ghiCau, batDauLuot } from '../tien-do.js';
import { CHU, deCau, phuongAnTracNghiem, hopKetQua } from '../cau-hoi.js';
import { moTheTrongHop, moLuatTrongHop, nutBaoLoi, dongNguon } from '../hop-the.js';
import { ghiChuSlide } from './trang-chu.js';

function chonBienThe(c) {
  const cu = trangThaiCau(c.id)?.bt;
  const ung = c.bt.map((_, i) => i).filter((i) => c.bt.length === 1 || i !== cu);
  return ung[Math.floor(Math.random() * ung.length)];
}

export async function luyen(main, { index, maChuong }) {
  const ch = await layChuong(maChuong);
  const cauHinh = index.luyen_tap;
  if (!ch.cau.length) {
    main.append(h('div.doc', h('h1', 'Luyện tập'), h('p.thong-bao', 'Chương này chưa có câu luyện tập.')));
    return;
  }
  const vung = h('div.doc');
  main.append(vung);
  let phim = null;
  const datPhim = (f) => {
    if (phim) document.removeEventListener('keydown', phim);
    phim = f;
    if (f) document.addEventListener('keydown', f);
  };

  function batDau() {
    batDauLuot();
    const luot = chonLuot(ch.cau, trangThaiCau, cauHinh.so_cau_moi_luot).map((c) => ({ c, bt: chonBienThe(c) }));
    const kq = [];
    let i = 0;

    function veCau() {
      const { c, bt: iBt } = luot[i];
      const bt = c.bt[iBt];
      let daTraLoi = false;
      const vungKq = h('div');
      const nutTiep = h('button.nut.nut-chinh.nut-to', { type: 'button', hidden: true, onclick: () => tiep() }, i === luot.length - 1 ? 'Xem kết quả lượt' : 'Câu tiếp', h('kbd.an-tren-dt', { 'aria-hidden': 'true', style: { marginLeft: '4px' } }, 'Enter'));
      const xong = (dung, p) => {
        daTraLoi = true;
        const t = ghiCau(c.id, dung, { bienThe: iBt, canDeThuoc: cauHinh.dung_lien_tiep_de_thuoc });
        kq.push({ c, dung });
        xoaVa(
          vungKq,
          hopKetQua(dung, bt),
          c.so_cu ? h('p.so-cu', '📘 ', c.so_cu) : null,
          h(
            'div.hang-nut',
            c.luat.length ? h('button.nut', { type: 'button', onclick: () => moLuatTrongHop(c.luat) }, 'Xem điều luật') : null,
            h('button.nut', { type: 'button', onclick: () => moTheTrongHop(c.the) }, 'Xem lại thẻ'),
            dung && t.thuoc ? h('span.chip', '✓ Đã thuộc câu này') : null,
            nutBaoLoi(index.bao_loi, c, { de: bt.de, chon: p.chon }),
          ),
          dongNguon(c),
        );
        nutTiep.hidden = false;
        nutTiep.focus({ preventScroll: true });
      };
      const tl = phuongAnTracNghiem(bt, xong);
      xoaVa(
        vung,
        h('div.hang-nut', { style: { justifyContent: 'space-between' } }, h('span.phu.nho', `Chương ${ch.so} · Luyện tập`), h('span', c.doc_them ? h('span.chip', 'Đọc thêm') : null, c.tinh_huong ? h('span.chip', 'Tình huống') : null)),
        ghiChuSlide(ch),
        thanhTienDo(i, luot.length, `Câu ${i + 1}/${luot.length}`),
        deCau(bt),
        tl.el,
        h('p.phu.nho.an-tren-dt', 'Phím tắt: ', h('kbd', 'A'), '–', h('kbd', 'D'), ' (hoặc ', h('kbd', '1'), '–', h('kbd', '4'), ') để chọn, ', h('kbd', 'Enter'), ' để sang câu.'),
        vungKq,
        h('div.day-hanh-dong', nutTiep),
      );
      datPhim((e) => {
        if (e.altKey || e.ctrlKey || e.metaKey || document.querySelector('dialog[open]')) return;
        const viTri = /^[1-4]$/.test(e.key) ? Number(e.key) - 1 : CHU.indexOf(e.key.toUpperCase());
        if (!daTraLoi && e.key.length === 1 && viTri >= 0 && !dangGo(e)) {
          e.preventDefault();
          tl.chon(viTri);
        } else if (daTraLoi && e.key === 'Enter') {
          if (['A', 'BUTTON', 'SUMMARY'].includes(document.activeElement?.tagName) && document.activeElement !== nutTiep) return;
          e.preventDefault();
          tiep();
        }
      });
    }

    function tiep() {
      i++;
      window.scrollTo(0, 0);
      if (i < luot.length) veCau();
      else ketThuc();
    }

    function ketThuc() {
      datPhim(null);
      const soDung = kq.filter((x) => x.dung).length;
      const sai = kq.filter((x) => !x.dung);
      const nutMoi = h('button.nut.nut-chinh.nut-to', { type: 'button', onclick: batDau }, 'Lượt mới');
      xoaVa(
        vung,
        h('h1', `Đúng ${soDung}/${kq.length} câu`),
        sai.length ? h('p', `${sai.length} câu sai sẽ quay lại ở lượt sau. Bấm vào câu để xem lại thẻ liên quan.`) : h('p', 'Không sai câu nào.'),
        sai.length ? h('ul', sai.map(({ c }) => h('li', h('button.nut.nut-nhat', { type: 'button', style: { minHeight: '44px', textAlign: 'left' }, onclick: () => moTheTrongHop(c.the) }, `✗ ${c.id}: xem lại thẻ`)))) : null,
        h('div.day-hanh-dong', h('a.nut.nut-to', { href: `#/${maChuong}/hoc` }, 'Về thẻ học'), nutMoi),
      );
      nutMoi.focus({ preventScroll: true });
    }
    veCau();
  }

  batDau();
  return () => datPhim(null);
}
