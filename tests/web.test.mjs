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

test('thuTuPhuongAn: "Đáp án khác" luôn ở cuối', () => {
  const pa = [{ chon: 'a' }, { chon: 'b' }, { chon: 'c' }, { chon: 'Đáp án khác', cuoi: true }];
  for (let i = 0; i < 30; i++) assert.equal(thuTuPhuongAn(pa).at(-1), 3);
});

test('chonLuot: câu sai quay lại trước', () => {
  const ds = Array.from({ length: 10 }, (_, i) => ({ id: 'c2-' + i }));
  const r = chonLuot(ds, (id) => (id === 'c2-7' ? { sai_gan: true } : null), 3);
  assert.ok(r.some((c) => c.id === 'c2-7'));
});
