// Ghép đề thi thử từ các câu để riêng (nhom: thi-thu). Hàm thuần, kết quả cố định với cùng dữ liệu.
// - Số câu mỗi chương theo config/site.yaml (thi_thu.theo_chuong); C1 có đúng thi_thu.kien_thuc_chung câu c1-kc-.
// - Các đề không trùng câu nào; trong một chương, mỗi đề rải đều các mục.
// - Số đề = số đề tối đa mà mọi chương đều đủ câu, không quá so_de_toi_da.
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
  const sucChua = ro.map((r) => Math.floor(r.ds.length / r.n));
  const soDe = Math.max(0, Math.min(tt.so_de_toi_da ?? Infinity, ...sucChua));
  const gioiHan = ro.filter((r, i) => sucChua[i] === soDe && soDe < (tt.so_de_toi_da ?? Infinity)).map((r) => `${r.ten}: có ${r.ds.length} câu, đề thứ ${soDe + 1} cần thêm ${(soDe + 1) * r.n - r.ds.length}`);
  const de = Array.from({ length: soDe }, () => []);
  for (const r of ro) {
    const ds = [...r.ds].sort((a, b) => bam(a.id).localeCompare(bam(b.id)));
    for (let k = 0; k < r.n; k++)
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
