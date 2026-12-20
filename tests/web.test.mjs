import { test } from 'node:test';
import assert from 'node:assert/strict';
import { ghepDe } from '../tools/lib/ghep-de.mjs';
import { chonLuot, thuTuPhuongAn } from '../src/app/chon-luot.js';

const tt = { theo_chuong: { c1: 3, c2: 2 }, kien_thuc_chung: 1, so_de_toi_da: 3 };
const kho = {
  c1: [...Array.from({ length: 6 }, (_, i) => ({ id: `c1-kc-${i}`, muc: '1.1' })), ...Array.from({ length: 12 }, (_, i) => ({ id: `c1-x${i}`, muc: String(1 + (i % 3)) }))],
  c2: Array.from({ length: 6 }, (_, i) => ({ id: `c2-${i}`, muc: '2.1' })),
};

test('ghepDe: đủ câu, không trùng, đúng số câu và đúng 1 câu kiến thức chung', () => {
  const { de } = ghepDe(kho, tt);
  assert.equal(de.length, 3);
  const tat = de.flatMap((d) => d.cau);
  assert.equal(new Set(tat).size, tat.length);
  for (const d of de) {
    assert.equal(d.cau.length, 5);
    assert.equal(d.cau.filter((i) => i.startsWith('c1-kc-')).length, 1);
    assert.equal(d.cau.filter((i) => i.startsWith('c2-')).length, 2);
  }
  assert.deepEqual(ghepDe(kho, tt), ghepDe(kho, tt));
});

test('ghepDe: thiếu câu thì bớt đề và nói rõ thiếu ở đâu', () => {
  const { de, gioiHan } = ghepDe({ ...kho, c2: kho.c2.slice(0, 3) }, tt);
  assert.equal(de.length, 1);
  assert.ok(gioiHan.some((s) => s.startsWith('c2')));
});

test('ghepDe: toi_thieu đặt đủ câu mỗi dạng vào từng đề, thiếu thì bớt đề', () => {
  const k2 = { ...kho, c2: kho.c2.map((c, i) => ({ ...c, dang: i < 3 ? 'tong-hop' : 'khac' })) };
  const t2 = { ...tt, toi_thieu: [{ chuong: 'c2', dang: 'tong-hop', so: 1 }] };
  const { de } = ghepDe(k2, t2);
  assert.equal(de.length, 3);
  for (const d of de) assert.equal(d.cau.filter((i) => Number(i.split('-')[1]) < 3).length, 1);
  const r = ghepDe(k2, { ...t2, toi_thieu: [{ chuong: 'c2', dang: 'tong-hop', so: 2 }] });
  assert.equal(r.de.length, 1);
  assert.ok(r.gioiHan.some((s) => s.includes('tong-hop')));
});

test('thuTuPhuongAn: "Đáp án khác" luôn ở cuối', () => {
  const pa = [{ chon: 'a' }, { chon: 'b' }, { chon: 'c' }, { chon: 'Đáp án khác', cuoi: true }];
  for (let i = 0; i < 30; i++) assert.equal(thuTuPhuongAn(pa).at(-1), 3);
});

test('chonLuot: câu sai quay lại trước', () => {
  const ds = Array.from({ length: 10 }, (_, i) => ({ id: 'c2-' + i }));
  const r = chonLuot(ds, (id) => (id === 'c2-7' ? { sai_gan: true } : null), 3);
  assert.ok(r.some((c) => c.id === 'c2-7'));
});

import { xepLuot, thayChuGoc, xaoKhacViTri } from '../src/core/luot-thi.js';
import { laPhuongAnCuoi } from '../tools/lib/de-cu.mjs';

// Đề giả: 40 câu, câu chẵn có 3 biến thể, mỗi biến thể 4 phương án (câu chia hết cho 5 có "Đáp án khác" sai ở cuối).
const deGia = Array.from({ length: 40 }, (_, i) => ({
  id: `c${i}`,
  bt: Array.from({ length: i % 2 ? 1 : 3 }, () => ({
    pa: [{ chon: 'đúng', dung: true }, { chon: 's1' }, { chon: 's2' }, i % 5 ? { chon: 's3' } : { chon: 'Đáp án khác', cuoi: true }],
  })),
}));
const tim = (id) => deGia.find((c) => c.id === id);

test('xepLuot: lượt sau không câu nào trùng vị trí, trùng biến thể hay trùng chữ cái đáp án với lượt trước', () => {
  let truoc = {};
  for (let lan = 0; lan < 30; lan++) {
    const x = xepLuot(deGia.map((c) => c.id), tim, truoc);
    assert.equal(new Set(x.thuTu).size, 40);
    for (const [id, v] of Object.entries(x.dauVet)) {
      const cu = truoc[id];
      const pa = tim(id).bt[x.bt[id]].pa;
      assert.equal(pa[x.thuTuPa[id].at(-1)].cuoi ?? false, pa.some((p) => p.cuoi), 'phương án cuối vẫn ở cuối');
      if (!cu) continue;
      assert.notEqual(v.vt, cu.vt, `${id} đứng lại chỗ cũ`);
      if (tim(id).bt.length > 1) assert.notEqual(v.bt, cu.bt, `${id} dùng lại số cũ`);
      assert.notEqual(v.dung, cu.dung, `${id} đáp án lại ở chữ cũ`);
    }
    truoc = x.dauVet;
  }
});

test('xaoKhacViTri: 2 câu thì đổi chỗ nhau', () => {
  assert.deepEqual(xaoKhacViTri(['a', 'b'], { a: 0, b: 1 }), ['b', 'a']);
});

test('thayChuGoc: [[A]] đổi theo chữ cái đang hiện', () => {
  const pa = [{ goc: 'A' }, { goc: 'B' }, { goc: 'C' }, { goc: 'D', cuoi: true }];
  assert.equal(thayChuGoc('[[A]] và [[C]] đều đúng.', pa, [2, 0, 1, 3]), 'A và B đều đúng.');
  assert.equal(thayChuGoc('Phương án [[C]] đúng, [[A]], [[B]] sai.', pa, [2, 0, 1, 3]), 'Phương án A đúng, B, C sai.');
  assert.equal(thayChuGoc('Anh A gặp B', pa, [2, 0, 1, 3]), 'Anh A gặp B');
});

test('laPhuongAnCuoi: phương án nhắc phương án khác, "Tất cả đều đúng", "Đáp án khác"', () => {
  for (const s of ['Đáp án khác', '[[A]], [[B]] đúng.', 'Tất cả đều đúng.', 'Tất cả đều sai']) assert.ok(laPhuongAnCuoi(s), s);
  for (const s of ['Bình được 400 triệu.', 'Tất cả giao dịch đều vô hiệu vì A chưa đủ tuổi.']) assert.ok(!laPhuongAnCuoi(s), s);
});
