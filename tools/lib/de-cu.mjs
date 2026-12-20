// Đề thi các năm trước (content/_de-cu/de-<số>.yaml): đề thật, ghi theo thứ tự câu và phương án của đề gốc
// (vi_tri), đáp án và lời giải soạn theo luật có hiệu lực vào ngày thi. Trang hiện ở mục Thi thử, tách khỏi đề thi
// thử ghép; mỗi lượt làm, trang xáo câu, phương án và đổi biến thể như đề thi thử (src/core/luot-thi.js).
//
// Mỗi câu kiểm như câu thường (kiemCau, tuy.deCu): mã cX-dc<số đề>-..., thuộc chương cX, gắn thẻ của chương đó.
import { readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { docYaml, kiemCau } from './noi-dung.mjs';

export const THU_MUC_DE_CU = '_de-cu';
const CHU = ['A', 'B', 'C', 'D'];

/**
 * @param {string} goc thư mục nội dung (content/)
 * @param {Array} chuong kết quả docNoiDung
 * @returns {Array<{so, ten, mo_ta, file, cau: object[]}>}
 */
export function docDeCu(goc, chuong, loi, ctx) {
  const dir = join(goc, THU_MUC_DE_CU);
  if (!existsSync(dir)) return [];
  const theoMa = new Map(chuong.map((c) => [c.ma, c]));
  const idDaCo = new Set(chuong.flatMap((c) => [...c.the, ...c.cauHoi].map((x) => x?.id)));
  const ds = [];
  const soDaCo = new Set();
  for (const ten of readdirSync(dir).filter((f) => /\.ya?ml$/.test(f)).sort()) {
    const file = join(dir, ten);
    const de = docYaml(file, loi);
    if (!de) continue;
    if (typeof de !== 'object' || Array.isArray(de)) {
      loi.them(file, 'phải là một đối tượng { so, ten, mo_ta, cau }');
      continue;
    }
    for (const k of Object.keys(de)) if (!['so', 'ten', 'mo_ta', 'cau'].includes(k)) loi.them(file, `trường lạ "${k}" (các trường hợp lệ: so, ten, mo_ta, cau)`);
    if (!Number.isInteger(de.so) || de.so < 100) loi.them(file, 'so phải là số nguyên từ 100 trở lên (vd 232 cho học kỳ 2 năm học 2023-2024), để không trùng số đề thi thử');
    else if (soDaCo.has(de.so)) loi.them(file, `trùng số đề ${de.so}`);
    soDaCo.add(de.so);
    if (typeof de.ten !== 'string' || !de.ten.trim()) loi.them(file, 'thiếu "ten" (vd "Đề 232")');
    if (typeof de.mo_ta !== 'string' || !de.mo_ta.trim()) loi.them(file, 'thiếu "mo_ta" (học kỳ, ngày thi, đề gốc có đáp án hay không)');
    if (!Array.isArray(de.cau) || !de.cau.length) {
      loi.them(file, '"cau" phải là danh sách câu hỏi, theo thứ tự trong đề gốc');
      continue;
    }
    const reMa = new RegExp(`^c[1-6]-dc${de.so}-[a-z0-9]+(-[a-z0-9]+)*$`);
    de.cau.forEach((c, i) => {
      const noi = `${THU_MUC_DE_CU}/${ten} > câu ${i + 1} ${c?.id ?? '(chưa có id)'}`;
      if (!c || typeof c !== 'object') return loi.them(noi, 'phải là một câu hỏi');
      if (typeof c.id !== 'string' || !reMa.test(c.id)) loi.them(noi, `mã phải có dạng cX-dc${de.so}-chu-thuong-khong-dau (cX là chương của câu)`);
      else if (idDaCo.has(c.id)) loi.them(noi, 'mã trùng với câu hoặc thẻ khác');
      idDaCo.add(c.id);
      const ch = theoMa.get(String(c.id ?? '').split('-')[0]);
      if (!ch) return loi.them(noi, 'mã câu không ứng với chương nào trong content/');
      if (c.muc !== undefined && !(String(c.muc) in (ch.muc ?? {}))) loi.them(noi, `muc "${c.muc}" không có trong ${ch.ma}/chuong.yaml`);
      if (c.the !== undefined && !ch.the.some((t) => t.id === c.the)) loi.them(noi, `thẻ "${c.the}" không có trong ${ch.ma}/the.yaml`);
      kiemCau(c, noi, { ma: ch.ma, dir }, loi, ctx, { deCu: true });
    });
    ds.push({ so: de.so, ten: de.ten, mo_ta: de.mo_ta, file, cau: de.cau });
  }
  return ds.sort((a, b) => a.so - b.so);
}

/** Thứ tự phương án như đề gốc: chèn đáp án đúng vào vị trí vi_tri giữa các phương án sai. */
export function thuTuGoc(c, pa) {
  const [dung, ...sai] = pa;
  const k = Math.max(0, CHU.indexOf(c.vi_tri));
  return [...sai.slice(0, k), dung, ...sai.slice(k)];
}

/** Phương án phải giữ ở cuối khi xáo: "Đáp án khác", phương án nhắc phương án khác ([[A]]), "Tất cả đều đúng/sai". */
export function laPhuongAnCuoi(chon) {
  const s = String(chon ?? '').trim();
  return s === 'Đáp án khác' || /\[\[[A-D]\]\]/.test(s) || /^(tất cả|cả ba|cả bốn)( (các )?(phương án|đáp án)( trên)?)? đều (đúng|sai)\.?$/i.test(s);
}
