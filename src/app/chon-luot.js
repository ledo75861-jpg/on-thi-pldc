// Chọn câu cho một lượt luyện tập (hàm thuần, có test trong tests/chon-luot.test.mjs).
// Thứ tự ưu tiên: câu sai ở lượt trước -> câu chưa làm -> câu chưa thuộc (làm lâu nhất trước) -> câu đã thuộc.
import { xao, thuTuPhuongAn } from '../core/luot-thi.js';

export { xao, thuTuPhuongAn };

export function chonLuot(ds, trangThai, n) {
  const nhom = { sai: [], moi: [], chua: [], thuoc: [] };
  for (const c of ds) {
    const t = trangThai(c.id);
    if (!t) nhom.moi.push(c);
    else if (t.sai_gan) nhom.sai.push(c);
    else if (!t.thuoc) nhom.chua.push(c);
    else nhom.thuoc.push(c);
  }
  const cuNhat = (a, b) => (trangThai(a.id)?.lan_cuoi ?? 0) - (trangThai(b.id)?.lan_cuoi ?? 0);
  const thuTu = [...xao(nhom.sai), ...xao(nhom.moi), ...nhom.chua.sort(cuNhat), ...nhom.thuoc.sort(cuNhat)];
  return xao(thuTu.slice(0, n));
}
