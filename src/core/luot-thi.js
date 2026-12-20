// Xếp một lượt làm đề (hàm thuần, có test trong tests/web.test.mjs): xáo thứ tự câu, chọn biến thể (số), xáo phương án.
// So với lượt trước của cùng đề, mỗi câu phải khác ở cả ba chỗ (khi làm được):
//   - không đứng lại đúng số câu cũ,
//   - không dùng lại bộ số cũ (nếu câu có từ 2 biến thể),
//   - đáp án đúng không nằm lại ở chữ cái cũ (nếu đáp án đúng không phải phương án giữ cuối).
// Phương án "cuoi" ("Đáp án khác", hay phương án nhắc tới phương án khác trong đề các năm trước) luôn ở cuối.

const LAN_THU = 200;

export function xao(ds, rnd = Math.random) {
  const a = [...ds];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Thứ tự phương án (mảng chỉ số): xáo các phương án thường, phương án "cuoi" giữ thứ tự và đứng cuối. */
export function thuTuPhuongAn(pa, rnd = Math.random) {
  const chiSo = pa.map((_, i) => i);
  return [...xao(chiSo.filter((i) => !pa[i].cuoi), rnd), ...chiSo.filter((i) => pa[i].cuoi)];
}

/** Xáo danh sách sao cho không phần tử nào đứng lại ở vị trí cũ (viTriCu: id -> vị trí), khi làm được. */
export function xaoKhacViTri(ids, viTriCu = {}, rnd = Math.random) {
  const trung = (a) => a.some((id, i) => viTriCu[id] === i);
  let a = xao(ids, rnd);
  for (let k = 0; k < LAN_THU && trung(a); k++) a = xao(ids, rnd);
  if (!trung(a) || a.length < 2) return a;
  // Dự phòng: đổi chỗ từng câu bị trùng với một câu khác mà sau khi đổi cả hai đều không trùng.
  for (let i = 0; i < a.length; i++) {
    if (viTriCu[a[i]] !== i) continue;
    const j = a.findIndex((id, k) => k !== i && viTriCu[id] !== i && viTriCu[a[i]] !== k);
    if (j >= 0) [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Chọn biến thể khác biến thể lần trước (nếu có từ 2 biến thể). */
export function chonBienThe(soBienThe, cu, rnd = Math.random) {
  const ung = [...Array(soBienThe).keys()].filter((i) => soBienThe < 2 || i !== cu);
  return ung[Math.floor(rnd() * ung.length)];
}

/** Thứ tự phương án mà đáp án đúng không nằm lại ở vị trí dungCu (nếu làm được). */
export function thuTuKhacDapAn(pa, dungCu, rnd = Math.random) {
  const viTriDung = (t) => t.findIndex((i) => pa[i].dung);
  let t = thuTuPhuongAn(pa, rnd);
  const coTheDoi = pa.filter((p) => !p.cuoi).length >= 2 && !pa.find((p) => p.dung)?.cuoi;
  if (dungCu == null || !coTheDoi) return t;
  for (let k = 0; k < LAN_THU && viTriDung(t) === dungCu; k++) t = thuTuPhuongAn(pa, rnd);
  return t;
}

/**
 * Xếp một lượt mới.
 * @param {string[]} ids mã câu của đề (thứ tự gốc)
 * @param {(id: string) => {bt: {pa: object[]}[]}} timCau
 * @param {object} truoc lượt trước: { id: { vt, bt, dung } } (vt: vị trí câu, bt: biến thể, dung: chữ cái đáp án đúng, đếm từ 0)
 * @returns {{ thuTu: string[], bt: object, thuTuPa: object, dauVet: object }} dauVet dùng làm `truoc` của lượt sau
 */
export function xepLuot(ids, timCau, truoc = {}, rnd = Math.random) {
  const viTriCu = Object.fromEntries(Object.entries(truoc).map(([id, x]) => [id, x?.vt]));
  const thuTu = xaoKhacViTri(ids, viTriCu, rnd);
  const bt = {};
  const thuTuPa = {};
  const dauVet = {};
  thuTu.forEach((id, vt) => {
    const c = timCau(id);
    const cu = truoc[id] ?? {};
    bt[id] = chonBienThe(c.bt.length, cu.bt, rnd);
    const pa = c.bt[bt[id]].pa;
    thuTuPa[id] = thuTuKhacDapAn(pa, cu.dung, rnd);
    dauVet[id] = { vt, bt: bt[id], dung: thuTuPa[id].findIndex((i) => pa[i].dung) };
  });
  return { thuTu, bt, thuTuPa, dauVet };
}

/**
 * Đề các năm trước: phương án có thể nhắc phương án khác bằng chữ cái của đề gốc, viết [[A]]…[[D]].
 * Sau khi xáo, thay bằng chữ cái đang hiện. goc: chữ cái gốc của từng phương án (theo thứ tự pa).
 */
export function thayChuGoc(s, pa, thuTu, chu = ['A', 'B', 'C', 'D']) {
  if (s == null || !String(s).includes('[[')) return s;
  const moi = {};
  thuTu.forEach((i, k) => {
    if (pa[i].goc) moi[pa[i].goc] = chu[k];
  });
  // Một chuỗi chữ cái liền nhau ("[[A]], [[B]] và [[C]]") đổi xong thì xếp lại theo A-Z.
  return String(s).replace(/\[\[[A-D]\]\](?:(?:, | và )\[\[[A-D]\]\])*/g, (cum) => {
    const chuMoi = [...cum.matchAll(/\[\[([A-D])\]\]/g)].map((m) => moi[m[1]] ?? m[1]).sort();
    let k = 0;
    return cum.replace(/\[\[[A-D]\]\]/g, () => chuMoi[k++]);
  });
}
