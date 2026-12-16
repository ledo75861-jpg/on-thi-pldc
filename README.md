# Ôn thi Pháp luật Việt Nam đại cương (SP1007)

Trang tĩnh ôn thi cuối kỳ môn Pháp luật Việt Nam đại cương, ĐH Bách Khoa TP.HCM: học theo thẻ, luyện trắc
nghiệm, thi thử 40 câu trong 50 phút, xem điều luật ngay tại câu hỏi. Thi ngày 23/12/2026.

## Chạy trên máy

Cần Node 20+ và Python 3.

```
npm ci
npm run kiem-tra                  # kiểm toàn bộ content/ (chỉ in câu, thẻ bị lỗi)
npm run kiem-tra -- --chuong c2   # chỉ in lỗi của chương c2
npm test                          # test script kiểm tra
```

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `content/cX/` | Nội dung từng chương: thẻ, câu hỏi, hình, script tính số. Xem `docs/data-format.md`. |
| `content/_mau/` | Chương mẫu rỗng để chép. |
| `van-ban/` | Văn bản luật dạng chữ, tách theo chương (xem `van-ban/README.md`). |
| `config/kiem-tra.yaml` | Ngày thi, văn bản chưa có hiệu lực, số câu mỗi chương, nguồn kiến thức chung. |
| `tools/` | Script kiểm tra, script tạo `van-ban/`. |
| `docs/can-hoi-thay-co.md` | Chỗ chưa ra câu hỏi, cần hỏi thầy cô. |

Không đưa slide, giáo trình hay ảnh chụp quiz lên repo.

## Chạy trang trên máy
`npm ci`, rồi `npm run dev` (hoặc `npm run build` tạo `dist/`). Trang gồm học thẻ, luyện tập, thi thử 40 câu/50 phút, xem điều luật tại câu hỏi, tiến độ (xuất/nhập file), nút báo lỗi, giao diện sáng/tối. Chi tiết cấu hình: `docs/data-format.md`.
