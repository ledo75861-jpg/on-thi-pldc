// Ghép đề thi thử từ các câu để riêng (nhom: thi-thu). Hàm thuần, kết quả cố định với cùng dữ liệu.
// - Số câu mỗi chương theo config/site.yaml (thi_thu.theo_chuong); C1 có đúng thi_thu.kien_thuc_chung câu c1-kc-.
// - Các đề không trùng câu nào; trong một chương, mỗi đề rải đều các mục.
// - Số đề = số đề tối đa mà mọi chương đều đủ câu, không quá so_de_toi_da.
// - thi_thu.toi_thieu: mỗi đề có ít nhất `so` câu khớp { chuong, dang?, muc? } (theo tỷ lệ dạng của đề thật).
//   Không đủ câu cho luật này thì đề ít hơn và gioiHan nói rõ.
import { createHash } from 'node:crypto';

const bam = (s) => createHash('sha1').update(s).digest('hex');
const laKC = (id) => /^c1-kc-/.test(id);

/**
 * @param {Record<string, Array<{id, muc}>>} kho câu để riêng theo chương
 * @param {object} tt cấu hình thi_thu
 * @returns {{ de: Array<{so, cau: string[]}>, gioiHan: string[] }}
 */
export function ghepDe(kho, tt) {
  // Các "rổ": mỗi chương một rổ; C1 tách rổ kiến thức chung riêng.
  const ro = [];
  for (const [ma, n] of Object.entries(tt.theo_chuong)) {
    const ds = kho[ma] ?? [];
    if (ma === 'c1' && tt.kien_thuc_chung) {
      ro.push({ ten: 'c1 kiến thức chung', n: tt.kien_thuc_chung, ds: ds.filter((c) => laKC(c.id)) });
      ro.push({ ten: 'c1', n: n - tt.kien_thuc_chung, ds: ds.filter((c) => !laKC(c.id)) });
    } else ro.push({ ten: ma, n, ds });
  }
  const khop = (q, c) => (q.dang == null || c.dang === q.dang) && (q.muc == null || c.muc === String(q.muc));
  for (const q of tt.toi_thieu ?? []) {
    const r = ro.find((x) => x.ten === q.chuong);
    if (r) (r.luat ??= []).push(q);
  }
  // Mỗi luật tối thiểu cũng giới hạn số đề: số câu khớp chia số câu mỗi đề cần.
  const sucChua = ro.map((r) => Math.min(Math.floor(r.ds.length / r.n), ...(r.luat ?? []).map((q) => Math.floor(r.ds.filter((c) => khop(q, c)).length / q.so))));
  const soDe = Math.max(0, Math.min(tt.so_de_toi_da ?? Infinity, ...sucChua));
  const gioiHan = [];
  ro.forEach((r, i) => {
    if (!(sucChua[i] === soDe && soDe < (tt.so_de_toi_da ?? Infinity))) return;
    if (r.ds.length < (soDe + 1) * r.n) gioiHan.push(`${r.ten}: có ${r.ds.length} câu, đề thứ ${soDe + 1} cần thêm ${(soDe + 1) * r.n - r.ds.length}`);
    for (const q of r.luat ?? []) {
      const co = r.ds.filter((c) => khop(q, c)).length;
      if (co < (soDe + 1) * q.so) gioiHan.push(`${r.ten} ${q.dang ?? 'mục ' + q.muc}: có ${co} câu, đề thứ ${soDe + 1} cần thêm ${(soDe + 1) * q.so - co}`);
    }
  });
  const de = Array.from({ length: soDe }, () => []);
  for (const r of ro) {
    const ds = [...r.ds].sort((a, b) => bam(a.id).localeCompare(bam(b.id)));
    // Trước hết lấy đủ câu theo từng luật tối thiểu, chia lượt cho các đề.
    let daLay = 0;
    for (const q of r.luat ?? []) {
      for (let k = 0; k < q.so; k++)
        for (let e = 0; e < soDe; e++) {
          const i = ds.findIndex((c) => khop(q, c));
          de[e].push(ds.splice(i, 1)[0]);
        }
      daLay += q.so;
    }
    for (let k = daLay; k < r.n; k++)
      for (let e = 0; e < soDe; e++) {
        // ưu tiên câu thuộc mục mà đề e chưa có
        let tot = 0;
        let it = Infinity;
        ds.forEach((c, i) => {
          const d = de[e].filter((x) => x.muc === c.muc).length;
          if (d < it) [tot, it] = [i, d];
        });
        de[e].push(ds.splice(tot, 1)[0]);
      }
  }
  const thuTu = Object.keys(tt.theo_chuong);
  return {
    de: de.map((ds, e) => ({ so: e + 1, cau: ds.sort((a, b) => thuTu.indexOf(a.id.split('-')[0]) - thuTu.indexOf(b.id.split('-')[0])).map((c) => c.id) })),
    gioiHan,
  };
}
