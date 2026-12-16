// Test script kiểm tra: bộ "dung" không có lỗi, bộ "loi" báo đúng từng lỗi đã cài.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

const chay = (thuMuc) => spawnSync('node', ['tools/kiem-tra.mjs', '--noi-dung', thuMuc], { encoding: 'utf8' });

test('bộ dữ liệu đúng: không lỗi', () => {
  const r = chay('tests/fixtures/dung');
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /0 thẻ\/câu lỗi/);
});

test('bộ dữ liệu lỗi: báo từng lỗi', () => {
  const r = chay('tests/fixtures/loi');
  assert.equal(r.status, 1);
  const o = r.stdout;
  const can = [
    [/c2-trich-sai[\s\S]*?không khớp từng chữ/, 'trích sai chữ'],
    [/c2-sau-ngay-thi[\s\S]*?sau ngày thi/, 'trích phần có hiệu lực sau ngày thi'],
    [/c2-luat-cam[\s\S]*?36\/2026\/QH16/, 'nhắc văn bản chưa có hiệu lực'],
    [/c2-tinh-sai[\s\S]*?bien_the\[1\]: biến thể ghi chung = 10, script tính ra 9/, 'script tính số'],
    [/c2-tinh-sai[\s\S]*?hình phạt chung/, 'câu tổng hợp hình phạt không hỏi rõ'],
    [/c2-ca-a-va-b[\s\S]*?phụ thuộc phương án khác/, 'phương án "Cả A và B"'],
    [/c2-tinh-huong-thieu-hoi[\s\S]*?câu hỏi đặt vào nhân vật/, 'lời giải tình huống'],
    [/c2-the-loi-hinh[\s\S]*?màu viết cứng/, 'màu hình'],
    [/c1-kc-so-tinh[\s\S]*?vi\.wikipedia\.org/, 'nguồn kiến thức chung không chính thống'],
    [/c1-kc-so-tinh[\s\S]*?quá cũ/, 'ngày kiểm tra cũ'],
    [/c1-kc-so-tinh[\s\S]*?hiện nay/, 'đề kiến thức chung không có "hiện nay"'],
  ];
  for (const [re, ten] of can) assert.match(o, re, 'thiếu lỗi: ' + ten + '\n' + o);
  // Chỉ in câu bị lỗi: không có dòng nào cho câu đúng
  assert.doesNotMatch(o, /c2-loi-ban-nham/);
});
