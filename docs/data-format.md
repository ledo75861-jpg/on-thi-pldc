# Định dạng dữ liệu

`npm run kiem-tra` kiểm mọi điều dưới đây; CI chạy lại trên mỗi PR, không qua thì không gộp được.

## 1. Thư mục

```
content/cX/          một chương (c1 … c6); danh sách chương do build tự tạo từ các thư mục này
  chuong.yaml        tên chương, các mục theo đề cương
  the.yaml           thẻ học, theo thứ tự học
  cau-hoi.yaml       câu hỏi (luyện tập và để riêng cho thi thử)
  hinh/              hình SVG
  tinh/              script Python tính số
content/_mau/        chương mẫu rỗng: cp -r content/_mau content/c2
van-ban/<mã>/        văn bản luật đã tách chương (do tools/van-ban/tao.py tạo, không sửa tay)
```

Thread nội dung chỉ thêm, sửa file trong `content/cX/` của mình. Mã thẻ, mã câu: `cX-chu-thuong-khong-dau`,
cố định sau khi gộp (tiến độ lưu theo mã). Câu kiến thức chung: `c1-kc-...`.

## 2. `chuong.yaml`

```yaml
ma: c2
so: 2
ten: Hình sự, tố tụng hình sự, phòng chống tham nhũng
doi_chieu_slide: true      # false: trang ghi "chưa đối chiếu slide"
muc: { "2.1": Tội phạm, "2.2": Hình phạt, "2.3": Phòng chống tham nhũng }
doc_them: ["2.3"]          # tùy chọn: true (cả chương) hoặc danh sách mục "Đọc thêm"
```

**Đọc thêm** (phần ngoài trọng tâm thi, theo thầy cô 19/12): khai báo `doc_them` trong `chuong.yaml`; không cần đánh dấu từng thẻ, từng câu.
Thẻ và câu thuộc mục đó tự có nhãn "Đọc thêm", xếp cuối chương, vẫn học và luyện được. Không vào thi thử: câu `nhom: thi-thu` trong mục
Đọc thêm là lỗi (chuyển thành câu luyện tập). Chương C5, C6 đặt `doc_them: true` và xếp cuối danh sách chương.

## 3. Thẻ (`the.yaml`)

```yaml
- id: c2-loi-co-y-gian-tiep
  muc: "2.1"
  tieu_de: Cố ý gián tiếp
  loai: khai-niem            # khai-niem | bay | tinh-huong | tom-tat
  so_cu: "Giáo trình ghi ..., nay là ..."   # khi giáo trình, slide dùng số cũ
  khoi:
    - md: |                  # Markdown
        Bắn vào đám đông mà không muốn ai chết thì có phải vô ý không?
        **Cố ý gián tiếp** là ... Hình 2.1 ...
    - hinh: hinh/ban-nham.svg
      chu_thich: Hình 2.1. ...
    - luat: { van_ban: blhs, dieu: 10, khoan: 2, trich: "..." }
    - bay: Tên bẫy
      md: Giải thích chỗ dễ nhầm.
```

- Thẻ khái niệm: dòng đầu là câu hỏi đời thường (có dấu "?"). Mỗi thẻ tối đa một bẫy; thẻ `bay` có đúng một.
- Dài khoảng một màn hình: trên 32 dòng ước tính thì cảnh báo, trên 45 dòng là lỗi.
- Hình đặt ngay sau khối `md` nhắc "Hình <số>"; `chu_thich` bắt đầu bằng "Hình <số>". SVG dùng `currentColor`,
  hoặc khối `@media (prefers-color-scheme: dark)`, hoặc màu trong `BANG_TOI` (`tools/lib/hinh.mjs`).
  Số trong hình phải có trong đoạn chữ ngay trước (cảnh báo).

## 4. Câu hỏi (`cau-hoi.yaml`)

```yaml
- id: c2-ban-vao-dam-dong
  nhom: luyen-tap            # luyen-tap (mặc định) | thi-thu (để riêng, chỉ dùng trong đề thi thử)
  dang: xac-dinh-loi         # khai-niem | tach-qppl | xac-dinh-loi | giai-doan | chia-thua-ke
                             # | tong-hop-hinh-phat | moc-thoi-han | kien-thuc-chung | khac
  tinh_huong: true
  the: c2-loi-co-y-gian-tiep # làm sai thì nút "Xem lại thẻ" mở thẻ này
  muc: "2.1"
  nguon: { loai: luat }      # luat | slide | giao-trinh | kien-thuc-chung
  can_cu:
    - { van_ban: blhs, dieu: 10, khoan: 2, trich: "thấy trước hậu quả … để mặc cho hậu quả xảy ra" }
  de: A bắn vào đám đông, biết có thể trúng người nhưng mặc kệ. Lỗi của A là gì?
  dap_an: Cố ý gián tiếp
  sai:                       # đúng 3; mỗi cái ứng với một lỗi cụ thể
    - { chon: Cố ý trực tiếp, vi_sao: A không mong muốn hậu quả. }
    - { chon: Vô ý vì quá tự tin, vi_sao: ... }
    - { chon: Đáp án khác, vi_sao: ... }   # nếu dùng thì viết đúng chữ này; trang luôn để cuối
  giai_thich: |
    A có thấy trước hậu quả không? ... A có mong muốn hay mặc kệ? ... Vậy ...
```

- `can_cu`: `van_ban` là tên thư mục trong `van-ban/` (hien-phap, blhs, bltths, pctn, blds, bltds, blld, shtt);
  `khoan`, `diem` không bắt buộc. `trich` phải khớp từng chữ (chỉ gộp khoảng trắng); lược bằng `…` hoặc `[...]`.
  Phần có hiệu lực sau ngày thi (`chu-thich.yaml`, `sau_ngay_thi: true`) không được trích.
- `nguon.loai: luat` bắt buộc có `can_cu`. `slide`, `giao-trinh`: `chi_tiet` có số trang ("Slide chương 1, tr. 12").
- Kiến thức chung (`c1-kc-...`): `nguon: { loai: kien-thuc-chung, url, ngay_kiem_tra: YYYY-MM-DD }`, url của
  cơ quan nhà nước hoặc báo trong `config/kiem-tra.yaml`, ngày kiểm tra không quá 60 ngày trước ngày thi,
  đề có chữ "hiện nay". Trang hiện nguồn, ngày kiểm tra sau khi trả lời.
- Cấm: phương án "Cả A và B…", số hiệu 36/2026/QH16, 50/2026/QH16, 52/2026/QH16, chữ "tử hình" trong đề và phương án.
- Độ cân phương án (C1–C4, chỉ cảnh báo, xem bằng `--canh-bao`): (a) số từ đáp án đúng lệch không quá 25% so với
  trung bình 3 phương án sai (lệch dưới 3 từ thì bỏ qua); (b) mỗi chương, cách "luôn chọn phương án dài nhất" trúng
  không quá 35%; (c) cả 4 phương án mở đầu bằng Có/Không, Được/Không được, Đúng/Sai thì chia 2-2. Ngưỡng ở
  `config/kiem-tra.yaml` (`can_phuong_an`).
- Tình huống: `giai_thich` có ít nhất 2 câu hỏi đặt vào nhân vật. Tổng hợp hình phạt: đề hỏi rõ "hình phạt chung"
  hay "còn phải chấp hành".

### Câu tính số (`chia-thua-ke`, `tong-hop-hinh-phat`, các câu có số)

```yaml
  tinh: tinh/tong-hop.py
  de: B bị xử {{a}} năm tù và {{b}} năm tù. Hình phạt chung là bao nhiêu?
  dap_an: "{{chung}} năm tù"
  bien_the:                  # ít nhất 3, tạo lúc soạn
    - { a: 5, b: 3, chung: 8 }
```

`tinh/tong-hop.py` có `def tinh(bt): return {"chung": ...}`. Script kiểm tra chạy hàm này cho mọi biến thể và so
từng giá trị trả về với biến thể. Lời giải và phương án dùng `{{tên}}` để luôn đúng số của biến thể.

## 5. Văn bản luật

Mã văn bản bổ sung 19/12: `vbqppl` (Luật 64/2025/QH15), `vbqppl-sua` (Luật 87/2025/QH15, sửa 25 chỗ; trích Điều 4 mới ở đây với `dieu: 1`), `hngd` (Luật HN&GĐ 2014, Chương I, III, IV).
Điều của `vbqppl` đã bị 87/2025 sửa liệt kê ở `dieu_da_sua` trong `config/kiem-tra.yaml`: trích bản cũ là lỗi.

`van-ban/<mã>/thong-tin.yaml`: số hiệu, link nguồn, mã băm file gốc, các chương đã tách.
`van-ban/<mã>/chu-thich.yaml`: chú thích cuối trang của bản hợp nhất, kèm ngày hiệu lực.
Tạo lại: `python3 tools/van-ban/tao.py` (cần curl, libreoffice, pdftotext, python3-pdfplumber, pyyaml).

## 6. Đề thi các năm trước (`content/_de-cu/de-<so>.yaml`)

Đề thật sinh viên chép lại. File ghi theo thứ tự câu và phương án của đề gốc; trang xáo câu, phương án và đổi biến thể mỗi lượt như đề thi thử (sau khi nộp ghi số câu trong đề gốc).

```yaml
so: 232                      # số nguyên ≥ 100, không trùng
ten: Đề 232
mo_ta: Học kỳ 2 năm học 2023-2024 ...
cau:
  - id: c1-dc232-05-...      # c<chương>-dc<so>-...
    # các trường như câu luyện (dang, the, muc, de, dap_an, sai, giai_thich, can_cu/nguon, tinh, bien_the)
    vi_tri: B                # chữ cái của đáp án đúng trong đề gốc; sai[] giữ thứ tự gốc
    sua_de: ...              # tùy chọn: chỗ đã sửa so với đề gốc (số luật mới, chỗ mơ hồ)
```

- "Đáp án khác" nếu có phải là phương án sai cuối cùng và `vi_tri` khác D.
- Phương án nhắc phương án khác viết chữ cái gốc trong `[[ ]]`: `"[[A]] và [[B]] đúng."` (cả trong `vi_sao`, `giai_thich`). Trang đổi sang chữ cái đang hiện và giữ phương án đó ở cuối, cũng như "Tất cả đều đúng/sai" và "Đáp án khác". Viết chữ cái trần ("A và B đúng") thì `kiem-tra` báo lỗi.
- Script tính đặt trong `content/_de-cu/tinh/`, đường dẫn `tinh` tính từ `content/_de-cu/`; cần ít nhất 3 biến thể, biến thể đầu là số của đề gốc, script trả về cả giá trị của các phương án sai.
- Kiểm bằng `npm run kiem-tra`; build ghi vào `thi-thu.json` (khóa `de_cu`).

## Trang web
- `npm run build` tạo `dist/` (danh sách chương tự lấy từ `content/`); `npm run dev` build rồi mở trang thử trên máy.
- Cấu hình trang và đề thi thử (40 câu, 50 phút, số câu mỗi chương) ở `config/site.yaml`; sửa số ở đó, không sửa code. Từ 19/12: 2 đề, C1 12 (1 câu kiến thức chung), C2 9, C3 11, C4 8; C5, C6 và phần Đọc thêm không vào thi thử. Câu `nhom: thi-thu` được ghép thành tối đa 2 đề không trùng nhau.
- Nút "Báo lỗi câu này": điền `bao_loi.form_url` (và `truong_ma_cau`) trong `config/site.yaml` để dùng Google Form; để trống thì mở issue GitHub có sẵn mã câu.
- GitHub Pages: Settings → Pages → Source = GitHub Actions.

## Thi thử: mỗi lượt một cách xếp
`src/core/luot-thi.js` (`xepLuot`): mỗi lần bắt đầu một đề (thi thử và đề các năm trước), trang xáo thứ tự câu, chọn biến thể, xáo phương án. So với lượt trước của cùng đề (lưu ở `localStorage` khóa `pldc-thi-luot-truoc`), mỗi câu không đứng lại số câu cũ, không dùng lại biến thể cũ (nếu có từ 2 biến thể), đáp án đúng không nằm lại chữ cái cũ (trừ khi đáp án đúng là phương án giữ cuối).
