// Thi thử như đề thật: 40 câu trắc nghiệm, 50 phút (số câu, thời gian trong config/site.yaml).
// Làm xong (hoặc hết giờ) mới chấm; sau khi nộp hiện đáp án, lời giải, điều luật, nguồn.
import { h, xoaVa } from '../ui.js';
import { md, mdDong } from '../md.js';
import { layThiThu } from '../du-lieu.js';
import { ghiThi, layTienDo } from '../tien-do.js';
import { CHU, deCau, danhDau } from '../cau-hoi.js';
import { xepLuot, thayChuGoc } from '../../core/luot-thi.js';
import { moTheTrongHop, moLuatTrongHop, nutBaoLoi, dongNguon } from '../hop-the.js';

const KHOA_DANG_LAM = 'pldc-thi-dang-lam';
// Cách xếp lượt gần nhất của từng đề (vị trí câu, biến thể, chữ cái đáp án đúng), để lượt sau xếp khác đi.
const KHOA_LUOT_TRUOC = 'pldc-thi-luot-truoc';

export async function dsThi(main, { index }) {
  const thi = await layThiThu();
  const deCu = thi.de_cu ?? [];
  const daLam = layTienDo().thi;
  const dangLam = JSON.parse(localStorage.getItem(KHOA_DANG_LAM) || 'null');
  const tt = thi.cau_hinh;
  const soCau = Object.values(tt.theo_chuong).reduce((a, b) => a + b, 0);
  main.append(
    h(
      'div.doc',
      h('h1', 'Thi thử'),
      h('p', `Mỗi đề ${soCau} câu trắc nghiệm, làm trong ${tt.thoi_gian_phut} phút, chấm thang ${tt.thang_diem} điểm. Số câu mỗi chương: ${Object.entries(tt.theo_chuong).map(([m, n]) => `${m.toUpperCase()} ${n}`).join(', ')} (C1 có ${tt.kien_thuc_chung} câu kiến thức chung).`),
      h('ul', h('li', 'Nộp bài (hoặc hết giờ) mới chấm. Sau khi nộp, trang hiện đáp án, lời giải, điều luật của từng câu.'), h('li', 'Mỗi lần làm lại, thứ tự câu, thứ tự phương án và số trong câu tính toán đều đổi: không câu nào đứng lại đúng chỗ cũ với cùng số và cùng chữ cái đáp án.'), h('li', 'Câu trong đề thi thử không xuất hiện ở phần luyện tập, và các đề không trùng câu nhau.')),
      dangLam ? h('p.thong-bao.canh', `Bạn đang làm dở đề ${dangLam.so}. `, h('a', { href: `#/thi/${dangLam.so}` }, 'Làm tiếp')) : null,
      thi.de.length ? null : h('p.thong-bao', 'Chưa đủ câu để ghép đề thi thử. Đề sẽ có khi các chương soạn xong phần câu để riêng.'),
    ),
    h('div.luoi', thi.de.map((d) => oDe(d, `Đề ${d.so}`))),
    deCu.length
      ? h(
          'div.doc',
          h('h2', 'Đề thi các năm trước'),
          h('p', 'Đề thật của môn, cùng bộ câu với đề gốc nhưng mỗi lần làm được xáo thứ tự câu, thứ tự phương án và đổi số như đề thi thử (sau khi nộp, mỗi câu ghi số câu trong đề gốc). Đề gốc không kèm đáp án: đáp án và lời giải theo luật có hiệu lực vào ngày thi của bạn. Câu nào đề gốc ghi sai hoặc thiếu dữ kiện thì đã sửa, lời giải ghi rõ sửa gì.'),
        )
      : null,
    deCu.length ? h('div.luoi', deCu.map((d) => oDe(d, d.ten, d.mo_ta))) : null,
  );
  function oDe(d, ten, moTa) {
    const ls = daLam.filter((x) => x.de === d.so);
    const tot = ls.length ? Math.max(...ls.map((x) => x.diem)) : null;
    return h(
      'a.o',
      { href: `#/thi/${d.so}` },
      h('div.o-so', `${d.cau.length} câu · ${tt.thoi_gian_phut} phút`),
      h('div.o-ten', ten),
      moTa ? h('div.o-dem', moTa) : null,
      h('div.o-dem', tot == null ? 'Chưa làm' : `Đã làm ${ls.length} lần · cao nhất ${tot.toFixed(2)} điểm`),
    );
  }
}

const dinhDangGio = (ms) => {
  const s = Math.max(0, Math.floor(ms / 1000));
  return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};

export async function lamThi(main, { index }, so) {
  const thi = await layThiThu();
  const de = thi.de.find((d) => d.so === so) ?? (thi.de_cu ?? []).find((d) => d.so === so);
  if (!de) throw new Error('Không có đề này.');
  const tenDe = de.ten ?? `Đề thi thử ${so}`;
  const tt = thi.cau_hinh;
  const timCau = (id) => thi.cau.find((c) => c.id === id);

  // Bài đang làm lưu lại: tải lại trang không mất bài.
  let bl = JSON.parse(localStorage.getItem(KHOA_DANG_LAM) || 'null');
  if (!bl || bl.so !== so) {
    if (bl && !confirm(`Bạn đang làm dở đề ${bl.so}. Bỏ bài đó để làm đề ${so}?`)) {
      location.hash = `#/thi/${bl.so}`;
      return;
    }
    // Mỗi lượt xáo thứ tự câu, đổi bộ số (biến thể), xáo phương án; câu nào cũng khác lượt trước ở cả ba chỗ.
    const luotTruoc = JSON.parse(localStorage.getItem(KHOA_LUOT_TRUOC) || '{}');
    const x = xepLuot(de.cau, timCau, luotTruoc[so] ?? {});
    luotTruoc[so] = x.dauVet;
    localStorage.setItem(KHOA_LUOT_TRUOC, JSON.stringify(luotTruoc));
    bl = { so, batDau: Date.now(), thuTu: x.thuTu, bt: x.bt, thuTuPa: x.thuTuPa, tl: {} };
  }
  const luu = () => localStorage.setItem(KHOA_DANG_LAM, JSON.stringify(bl));
  luu();
  const hetGio = bl.batDau + tt.thoi_gian_phut * 60000;
  const dongHo = h('span.dong-ho', { role: 'timer', 'aria-label': 'Thời gian còn lại' });
  const daTraLoi = h('span.phu.nho');
  const nutNop = h('button.nut.nut-chinh', { type: 'button', onclick: () => nop(false) }, 'Nộp bài');
  const nutNopDuoi = h('button.nut.nut-chinh.nut-to', { type: 'button', onclick: () => nop(false) }, 'Nộp bài');
  let daNop = false;
  const capNhatDem = () => (daTraLoi.textContent = `${Object.keys(bl.tl).length}/${de.cau.length} câu`);

  const thuTu = bl.thuTu ?? de.cau; // bài làm dở từ bản trước chưa có thuTu
  const phan = thuTu.map((id, k) => {
    const c = timCau(id);
    const goc = c.bt[bl.bt[id]];
    // Đề các năm trước: [[A]] trong chữ là chữ cái của đề gốc, đổi sang chữ cái đang hiện.
    const doi = (s) => thayChuGoc(s, goc.pa, bl.thuTuPa[id]);
    const bt = { ...goc, de: doi(goc.de), giai_thich: doi(goc.giai_thich) };
    const ds = bl.thuTuPa[id].map((i) => ({ ...goc.pa[i], chon: doi(goc.pa[i].chon), vi_sao: doi(goc.pa[i].vi_sao) }));
    const soGoc = de.cau.indexOf(id) + 1;
    const nut = ds.map((p, i) =>
      h(
        'button.pa',
        {
          type: 'button',
          'aria-pressed': String(bl.tl[id] === i),
          style: bl.tl[id] === i ? { borderColor: 'var(--ink)' } : {},
          onclick: () => {
            if (daNop) return;
            bl.tl[id] = i;
            luu();
            capNhatDem();
            nut.forEach((b, j) => {
              b.setAttribute('aria-pressed', String(j === i));
              b.style.borderColor = j === i ? 'var(--ink)' : '';
              b.querySelector('.dau-kq').textContent = j === i ? '●' : '';
            });
          },
        },
        h('span.phim', CHU[i]),
        h('span.nd', { html: mdDong(p.chon) }),
        h('span.dau-kq', { 'aria-hidden': 'true' }, bl.tl[id] === i ? '●' : ''),
      ),
    );
    return { c, bt, ds, nut, soGoc, el: h('div.cau-thi', { id: 'cau-' + (k + 1) }, h('div.cau-thi-so', `Câu ${k + 1}`), deCau(bt), h('div.phuong-an', nut)) };
  });

  const vungKq = h('div');
  const than = h(
    'div.doc',
    { style: { maxWidth: '820px' } },
    h('div.thanh-thi', h('strong', tenDe), daTraLoi, dongHo, nutNop),
    de.mo_ta ? h('p.phu.nho', de.mo_ta) : null,
    vungKq,
    phan.map((p) => p.el),
    h('div.day-hanh-dong', nutNopDuoi),
  );
  main.append(than);
  capNhatDem();

  const demGio = setInterval(() => {
    const con = hetGio - Date.now();
    dongHo.textContent = dinhDangGio(con);
    dongHo.classList.toggle('gap', con < 5 * 60000);
    if (con <= 0 && !daNop) nop(true);
  }, 1000);
  dongHo.textContent = dinhDangGio(hetGio - Date.now());

  function nop(tuDong) {
    if (daNop) return;
    if (!tuDong) {
      const chua = de.cau.filter((id) => bl.tl[id] == null).length;
      if (!confirm(chua ? `Còn ${chua} câu chưa trả lời. Nộp bài?` : 'Nộp bài?')) return;
    }
    daNop = true;
    clearInterval(demGio);
    nutNop.hidden = nutNopDuoi.hidden = dongHo.hidden = true;
    window.scrollTo(0, 0);
    let soDung = 0;
    const chiTiet = [];
    const theoChuong = {};
    for (const p of phan) {
      const chon = bl.tl[p.c.id];
      const dung = chon != null && !!p.ds[chon]?.dung;
      if (dung) soDung++;
      const ma = p.c.id.split('-')[0];
      theoChuong[ma] ??= [0, 0];
      theoChuong[ma][1]++;
      if (dung) theoChuong[ma][0]++;
      chiTiet.push({ id: p.c.id, dung });
      danhDau(p.nut, p.ds, chon);
      p.el.append(
        h('div.ket-qua', { class: dung ? 'dung' : 'sai' }, h('div.ket-qua-dau', dung ? '✓ Đúng' : chon == null ? '✗ Chưa trả lời' : '✗ Sai'), h('div', { html: md(p.bt.giai_thich) }), p.c.de_cu ? h('p.nho', `Câu ${p.soGoc} trong đề gốc.`) : null, p.c.sua_de ? h('p.nho', h('strong', 'Sửa so với đề gốc: '), p.c.sua_de) : null),
        h(
          'div.hang-nut',
          p.c.luat.length ? h('button.nut', { type: 'button', onclick: () => moLuatTrongHop(p.c.luat) }, 'Xem điều luật') : null,
          h('button.nut', { type: 'button', onclick: () => moTheTrongHop(p.c.the) }, 'Xem lại thẻ'),
          nutBaoLoi(index.bao_loi, p.c, { de: p.bt.de, chon: chon != null ? p.ds[chon].chon : '' }),
        ),
        dongNguon(p.c),
      );
    }
    const diem = (soDung / de.cau.length) * tt.thang_diem;
    ghiThi({ de: so, diem, dung: soDung, tong: de.cau.length, theo_chuong: theoChuong, chi_tiet: chiTiet, thoi_gian_ms: Date.now() - bl.batDau });
    localStorage.removeItem(KHOA_DANG_LAM);
    xoaVa(
      vungKq,
      h(
        'div.thong-bao',
        h('div.diem-lon', `${diem.toFixed(2)} / ${tt.thang_diem}`),
        h('p', tuDong ? 'Hết giờ, đã tự nộp bài. ' : '', `Đúng ${soDung}/${de.cau.length} câu. Theo chương: ${Object.entries(theoChuong).map(([m, [d, t]]) => `${m.toUpperCase()} ${d}/${t}`).join(' · ')}`),
        h('div.hang-nut', h('a.nut', { href: '#/thi' }, 'Về danh sách đề'), h('a.nut', { href: '#/tien-do' }, 'Xem tiến độ')),
      ),
    );
  }
  return () => clearInterval(demGio);
}
