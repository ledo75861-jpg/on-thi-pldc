// Test phép đo độ cân phương án (tools/lib/can-phuong-an.mjs).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { doCau, doChuong, phe } from '../tools/lib/can-phuong-an.mjs';

const cau = (id, dap_an, ...sai) => ({ id, dap_an, sai: sai.map((chon) => ({ chon })) });

test('(a) đáp án đúng dài hơn nhiều thì cảnh báo, lệch dưới 3 từ thì bỏ qua', () => {
  const dai = cau('q1', 'một hai ba bốn năm sáu bảy tám chín mười', 'một hai ba bốn', 'một hai ba bốn', 'một hai ba bốn');
  assert.ok(doCau(dai).canh.some((x) => x.startsWith('(a)')));
  const ngan = cau('q2', 'một hai ba', 'một', 'một', 'một'); // lệch 200% nhưng chỉ 2 từ
  assert.ok(!doCau(ngan).canh.some((x) => x.startsWith('(a)')));
  const can = cau('q3', 'một hai ba bốn năm', 'một hai ba bốn', 'một hai ba bốn năm sáu', 'một hai ba bốn năm');
  assert.equal(doCau(can).canh.length, 0);
});

test('(b) dài nhất bằng nhau thì chia đều, chương vượt 35% thì cảnh báo', () => {
  assert.equal(doCau(cau('q', 'a b', 'a b', 'a', 'a')).trungDaiNhat, 0.5);
  const ds = [cau('q1', 'a b c', 'a', 'a', 'a'), cau('q2', 'a', 'a b c', 'a', 'a')];
  const r = doChuong('c9', ds);
  assert.equal(r.tiLeDaiNhat, 0.5);
  assert.equal(r.canhChuong.length, 1);
});

test('(c) cả 4 phương án Có/Không thì phải chia 2-2', () => {
  assert.equal(phe('Có, vì'), '+');
  assert.equal(phe('Không được, vì'), '-');
  assert.equal(phe('Chỉ được nếu'), null);
  const lech = cau('q', 'Không được, vì x', 'Được, vì y', 'Được, nếu z', 'Được, vì t');
  assert.match(doCau(lech).canh.join(), /\(c\).*3-1.*chỉ riêng đáp án đúng khác phe/);
  const du = cau('q', 'Không, vì x', 'Có, vì y', 'Có, nếu z', 'Sai, vì t');
  assert.equal(doCau(du).chiaPhe, '2-2');
  assert.equal(doCau(du).canh.length, 0);
  const coTrungTinh = cau('q', 'Không, vì x', 'Có, vì y', 'Có, nếu z', 'Chỉ khi t');
  assert.equal(doCau(coTrungTinh).chiaPhe, undefined);
});
