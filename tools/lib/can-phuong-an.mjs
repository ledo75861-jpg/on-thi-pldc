// Đo độ cân giữa đáp án đúng và 3 phương án sai (chỉ cảnh báo, không chặn PR).
// Mục tiêu: người chưa hiểu bài không đoán được đáp án nhờ độ dài hay phe Có/Không.
//
//  a) Số từ của đáp án đúng lệch không quá `lech_toi_da` (25%) so với trung bình 3 phương án sai.
//     Lệch dưới `lech_bo_qua_duoi` (3) từ thì bỏ qua.
//  b) Mỗi chương: cách "luôn chọn phương án dài nhất" (đếm từ) trúng không quá `dai_nhat_toi_da` (35%).
//     Phương án dài nhất bằng nhau thì chia đều (k phương án cùng dài nhất, trúng 1/k câu).
//  c) Cả 4 phương án mở đầu bằng Có/Không, Được/Không được, Đúng/Sai thì phải chia 2-2.
//
// Câu tính số đo trên mẫu ({{biến}} tính là một từ).

export const soTu = (s) => String(s ?? '').trim().split(/\s+/).filter(Boolean).length;

// Phe của phương án: '+' (Có, Được, Đúng), '-' (Không, Không được, Sai), null nếu không mở đầu bằng các chữ đó.
export function phe(s) {
  const dau = String(s ?? '').trim().normalize('NFC').split(/[\s,.;:]+/)[0];
  if (dau === 'Có' || dau === 'Được' || dau === 'Đúng') return '+';
  if (dau === 'Không' || dau === 'Sai') return '-';
  return null;
}

const MAC_DINH = { lech_toi_da: 0.25, lech_bo_qua_duoi: 3, dai_nhat_toi_da: 0.35 };

// Đo một câu. Trả về { lech, trungDaiNhat, chiaPhe } và danh sách cảnh báo.
export function doCau(q, cfg = {}) {
  const c = { ...MAC_DINH, ...cfg };
  const sai = (q.sai ?? []).map((x) => x?.chon);
  const d = soTu(q.dap_an);
  const s = sai.map(soTu);
  const canh = [];
  const kq = {};
  if (s.length) {
    const tb = s.reduce((a, b) => a + b, 0) / s.length;
    const lech = d - tb;
    kq.lech = tb ? lech / tb : 0;
    if (Math.abs(lech) >= c.lech_bo_qua_duoi && Math.abs(kq.lech) > c.lech_toi_da) {
      const pt = Math.round(kq.lech * 100);
      canh.push(
        `(a) đáp án đúng ${d} từ, trung bình 3 phương án sai ${tb.toFixed(1)} từ (${pt > 0 ? 'dài hơn' : 'ngắn hơn'} ${Math.abs(pt)}%, ngưỡng ${Math.round(c.lech_toi_da * 100)}%)`,
      );
    }
    const max = Math.max(d, ...s);
    kq.trungDaiNhat = d === max ? 1 / (1 + s.filter((x) => x === max).length) : 0;
  }
  const p = [q.dap_an, ...sai].map(phe);
  if (p.length === 4 && p.every(Boolean)) {
    const cong = p.filter((x) => x === '+').length;
    kq.chiaPhe = `${cong}-${4 - cong}`;
    if (cong !== 2) {
      const mot = p.filter((x) => x === p[0]).length === 1;
      canh.push(
        `(c) cả 4 phương án mở đầu bằng Có/Không, Được/Không được, Đúng/Sai nhưng chia ${cong}-${4 - cong}` +
          (mot ? ', chỉ riêng đáp án đúng khác phe' : '') +
          ', cần 2-2',
      );
    }
  }
  return { ...kq, canh };
}

// Đo cả chương. Trả về số đo tổng hợp và cảnh báo theo câu, theo chương.
export function doChuong(ma, cauHoi, cfg = {}) {
  const c = { ...MAC_DINH, ...cfg };
  let trung = 0;
  let lechQua = 0;
  let pheLech = 0;
  let coSo = 0;
  const canhCau = [];
  for (const q of cauHoi) {
    if (!q?.dap_an || !Array.isArray(q.sai)) continue;
    const r = doCau(q, c);
    coSo++;
    trung += r.trungDaiNhat ?? 0;
    if (r.canh.some((x) => x.startsWith('(a)'))) lechQua++;
    if (r.canh.some((x) => x.startsWith('(c)'))) pheLech++;
    for (const t of r.canh) canhCau.push({ noi: `${ma}/cau-hoi.yaml > ${q.id}`, thongBao: t });
  }
  const tiLe = coSo ? trung / coSo : 0;
  const canhChuong = [];
  if (tiLe > c.dai_nhat_toi_da) {
    canhChuong.push(
      `(b) luôn chọn phương án dài nhất trúng ${Math.round(tiLe * 100)}% (${coSo} câu), cần không quá ${Math.round(c.dai_nhat_toi_da * 100)}%`,
    );
  }
  return { coSo, tiLeDaiNhat: tiLe, lechQua, chiaPheLech: pheLech, canhCau, canhChuong };
}
