// Tiến độ học lưu trong trình duyệt (localStorage). Khóa theo mã câu cố định.
const KHOA = 'pldc-tien-do-v1';
const PHIEN_BAN = 1;

function moi() {
  return { phien_ban: PHIEN_BAN, cau: {}, the: {}, vi_tri: {}, thi: [], luot: 0 };
}

let td = doc();

function doc() {
  try {
    const raw = localStorage.getItem(KHOA);
    return raw ? { ...moi(), ...JSON.parse(raw) } : moi();
  } catch {
    return moi();
  }
}

function luu() {
  try {
    localStorage.setItem(KHOA, JSON.stringify(td));
  } catch {
    /* bộ nhớ đầy hoặc chế độ riêng tư */
  }
}

export const layTienDo = () => td;
export const trangThaiCau = (id) => td.cau[id] ?? null;

/** Đúng canDeThuoc lần liên tiếp thì coi là đã thuộc; sai thì hết thuộc và quay lại ở lượt sau. */
export function ghiCau(id, dung, { bienThe, canDeThuoc = 2 } = {}) {
  const c = (td.cau[id] ??= { lam: 0, dung: 0, chuoi: 0, thuoc: false, sai_gan: false, lan_cuoi: 0, bt: null });
  c.lam++;
  if (dung) {
    c.dung++;
    c.chuoi++;
    if (c.chuoi >= canDeThuoc) c.thuoc = true;
    c.sai_gan = false;
  } else {
    c.chuoi = 0;
    c.thuoc = false;
    c.sai_gan = true;
  }
  c.lan_cuoi = Date.now();
  if (bienThe != null) c.bt = bienThe;
  luu();
  return c;
}

export function batDauLuot() {
  td.luot++;
  luu();
}
export function daXemThe(id) {
  td.the[id] = true;
  luu();
}
export const viTriHoc = (ma) => td.vi_tri[ma] ?? 0;
export function ghiViTriHoc(ma, i) {
  td.vi_tri[ma] = i;
  luu();
}
export function ghiThi(kq) {
  td.thi.push({ ...kq, ngay: Date.now() });
  luu();
}

export function thongKeChuong(ma) {
  let lam = 0;
  let dung = 0;
  let thuoc = 0;
  let sai = 0;
  for (const [id, c] of Object.entries(td.cau)) {
    if (!id.startsWith(ma + '-')) continue;
    lam += c.lam;
    dung += c.dung;
    if (c.thuoc) thuoc++;
    if (c.sai_gan) sai++;
  }
  const theXem = Object.keys(td.the).filter((id) => id.startsWith(ma + '-')).length;
  return { lam, dung, thuoc, sai, tiLe: lam ? dung / lam : null, theXem };
}

export function xuatFile() {
  const blob = new Blob([JSON.stringify({ ...td, xuat_luc: new Date().toISOString() }, null, 1)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `tien-do-pldc-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/** Nhập file tiến độ, gộp với tiến độ đang có: mỗi câu giữ kết quả làm gần nhất. */
export async function nhapFile(file) {
  const d = JSON.parse(await file.text());
  if (!d || typeof d !== 'object' || !d.cau || d.phien_ban !== PHIEN_BAN) throw new Error('File không phải file tiến độ của trang này.');
  for (const [id, c] of Object.entries(d.cau)) {
    const cu = td.cau[id];
    if (!cu || (c.lan_cuoi ?? 0) > (cu.lan_cuoi ?? 0)) td.cau[id] = c;
  }
  Object.assign(td.the, d.the);
  td.thi = [...td.thi, ...(d.thi ?? []).filter((t) => !td.thi.some((x) => x.ngay === t.ngay))];
  td.vi_tri = { ...d.vi_tri, ...td.vi_tri };
  luu();
}

export function xoaHet() {
  td = moi();
  luu();
}
