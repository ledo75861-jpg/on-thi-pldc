import { h } from '../ui.js';
import { thongKeChuong, viTriHoc } from '../tien-do.js';

/** Chương soạn trước khi có slide: ghi rõ trên trang. */
export const ghiChuSlide = (ch) => (ch.doi_chieu_slide === false ? h('p.thong-bao.canh', 'Chương này soạn theo đề cương và văn bản luật, chưa đối chiếu slide của môn.') : null);

export async function trangChu(main, { index, maChuong }) {
  const dangHoc = index.chuong.find((c) => c.ma === maChuong);
  const conNgay = Math.ceil((new Date(index.ngay_thi + 'T07:00:00+07:00') - Date.now()) / 86400000);
  main.append(
    h(
      'div.doc',
      h('h1', 'Ôn thi Pháp luật Việt Nam đại cương'),
      h(
        'p.phu',
        `Môn SP1007. Thi trắc nghiệm ${index.thi_thu.so_cau} câu trong ${index.thi_thu.thoi_gian_phut} phút, ngày ${index.ngay_thi.split('-').reverse().join('/')}${conNgay > 0 ? ` (còn ${conNgay} ngày)` : ''}. Học từng thẻ theo thứ tự, luyện mỗi lượt ${index.luyen_tap.so_cau_moi_luot} câu, xem điều luật ngay tại câu hỏi, rồi làm đề thi thử.`,
      ),
      dangHoc
        ? h('div.hang-nut', h('a.nut.nut-chinh.nut-to', { href: `#/${dangHoc.ma}/hoc/${viTriHoc(dangHoc.ma)}` }, `Học tiếp chương ${dangHoc.so}`), h('a.nut.nut-to', { href: `#/${dangHoc.ma}/luyen` }, 'Luyện 1 lượt'))
        : h('div.thong-bao', 'Chưa có chương nào. Nội dung đang được soạn.'),
    ),
    ...(index.chuong.length ? [h('h2', 'Các chương')] : []),
    h(
      'div.luoi',
      index.chuong.map((c) => {
        const tk = thongKeChuong(c.ma);
        const daThuoc = c.so_cau ? tk.thuoc / c.so_cau : 0;
        return h(
          'a.o',
          { href: `#/${c.ma}/hoc` },
          h('div.o-so', `Chương ${c.so}${c.doc_them ? ' · Đọc thêm' : ''}`),
          h('div.o-ten', c.ten),
          h('div.o-dem', `${c.so_the} thẻ · ${c.so_cau} câu luyện${c.doi_chieu_slide ? '' : ' · chưa đối chiếu slide'}`),
          h('div.tien-do', { style: { margin: '10px 0 0' } }, h('div.thanh', h('span', { style: { width: Math.round(daThuoc * 100) + '%' } })), h('span', `thuộc ${tk.thuoc}/${c.so_cau}`)),
        );
      }),
    ),
    h('h2', 'Thi thử'),
    h('p', index.so_de_thi ? `${index.so_de_thi} đề, mỗi đề ${index.thi_thu.so_cau} câu trong ${index.thi_thu.thoi_gian_phut} phút. Câu trong đề thi thử không xuất hiện ở phần luyện tập. ` : 'Đề thi thử sẽ có khi các chương soạn đủ câu để riêng. ', index.de_cu?.length ? `Có thêm đề thi các năm trước: ${index.de_cu.map((d) => d.ten).join(', ')}. ` : '', h('a', { href: '#/thi' }, 'Xem đề thi thử')),
  );
}
