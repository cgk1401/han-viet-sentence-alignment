# Ghi chú Đánh giá & Đề xuất Điều chỉnh Pipeline cho Bộ Sách *Bảo Vương Tam Muội Niệm Phật Trực Chỉ*

Tài liệu này tổng hợp kết quả khảo sát trực tiếp 2 file PDF mới trong `01_raw_pdf/`:

- **Bản Việt:** `01_raw_pdf/Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` (`127` trang)
- **Bản Hán:** `01_raw_pdf/Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` (`50` trang)

đối chiếu với kiến trúc đa sách (`--book {bachtruong,bangcusi}`) hiện có trong codebase và các tài liệu quy định đồ án (`00_docs/Guideline.pdf`, `00_docs/HUONG_DAN.docx`, `00_docs/QuyDinhDoAn_Han_QuocNgu.docx`).

---

## 1. Tổng quan 2 file PDF & Khả năng Tái sử dụng Pipeline

### 1.1. Đặc điểm dữ liệu nguồn

| Tiêu chí | File Vi (`Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf`) | File Zh (`Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf`) |
|---|---|---|
| **Số trang & Ảnh** | `127` trang (`127/127` có text, `0` ảnh) | `50` trang (`49/50` có text, `9` ảnh: bìa tr. 1, đồ hình tr. 45, 7 icon CBETA tr. 49–50) |
| **Tổng ký tự** | `203,008` ký tự (`0` chữ Hán — thuần bản dịch tiếng Việt) | `46,635` ký tự (`38,787` chữ Hán) |
| **Bảng mã & Font** | Unicode NFC chuẩn 100% (`Times New Roman`, `Arial`), `0` ký tự lệch NFC, **không lỗi VNI**, **không lỗi CMap** | Unicode CJK chuẩn (`MingLiU`), kết xuất bởi Calibre từ **CBETA 2026.R2 (`T47n1974`)** |
| **Tình trạng cụt dòng** | Nguyên vẹn (`0` lỗi mất chữ lề phải; mỗi trang có số trang `1`–`127` ở dòng cuối) | Nguyên vẹn **`0` lỗi cụt dòng / rụng chữ** (quét `bbox` trên `1,582` dòng nội dung có trung vị độ rộng `430.2 pt`, mọi dòng ngắn `< 250 pt` đều là tiêu đề/kết câu hợp lệ; đầu mỗi trang có số trang `1`–`49`) |
| **Cấu trúc nội dung** | - Tr. 1–5: Bìa, Lời giới thiệu HT. Thích Đức Niệm, Kệ Khuyên Tu, Mục lục<br>- Tr. 6–115 (`175,086` ký tự): **25 mục dịch trực tiếp từ `T1974`** (Tựa Ngẫu Ích + Tựa Diệu Hiệp + 22 thiên chính văn + Phụ lục 1)<br>- Tr. 116–127: Phụ lục 2 (*Kệ Tứ liệu giản*), Phụ lục 3 (*Văn khuyến phát tâm Bồ-đề*), Chú thích `1.`–`24.`, Hồi hướng | - Tr. 1–4: Bìa, Mục lục điện tử, Tán trợ & Biên tập thuyết minh CBETA<br>- Tr. 5–6: Bài tựa 1 của Ngẫu Ích (`重刻...序` — không có ở bản Vi)<br>- Tr. 6–7: Bài tựa 2 (`刻...序`) + Tổng mục (`寶王三昧念佛直指總目`)<br>- Tr. 7–44: Tựa Diệu Hiệp (`并序`) + **22 thiên chính văn** (`卷上` thiên 1–9; `卷下` thiên 10–22)<br>- Tr. 45–48: `附真妄心境圖說` (tr. 45–46, không có ở bản Vi) + `附破妄念佛說` (tr. 46–48, khớp Phụ lục 1 Vi) + `跋語` (tr. 48)<br>- Tr. 49–50: Thông tin liên hệ & quyên góp CBETA |

### 1.2. Đánh giá mức độ tái sử dụng pipeline hiện tại

So với *Bàng Cư Sĩ Ngữ Lục*, cặp sách *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* **thuận lợi và đồng nhất hơn đáng kể**: không bị cụt chữ PDF gốc, không bị đảo lộn thứ tự chương mục, và codebase hiện tại đã được tham số hóa sẵn `BOOK_*_PROFILES` ở tất cả các bước:

- **Tái sử dụng trực tiếp (chỉ thêm cấu hình profile `baovuong`):**
  - **Bước 1 (`src/01_extract_raw.py`):** Thêm `baovuong` vào `BOOK_PROFILES` để trích xuất `vi_raw.txt`, `zh_raw.txt` kèm quét kiểm chứng `zh_truncation_warnings.json`.
  - **Bước 5 (`src/aligners/common.py`, `src/aligners/bertalign_runner.py`):** `load_alignment_blocks` đã đọc động toàn bộ `*_sections.json` khi `book != "bachtruong"`. Toàn bộ `25` mục (hoặc các sub-block chia mịn) đều chạy chung **1 luồng BertAlign (LaBSE)** duy nhất với chế độ **tắt `--merge-empty`** để xuất `unmatched_audit.json`.
  - **Bước 6 (`src/06_export_deliverables.py`):** Tái sử dụng hoàn toàn bộ xuất `.tsv`, `.xlsx` (`DONG_HANG`), `03_text_sach/` và `validate_deliverables` cho `DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.{tsv,xlsx}`.
- **Cần bổ sung logic riêng cho `baovuong`:**
  - **Bước 2 (`src/02_decode_and_clean.py`):** Viết hàm làm sạch cắt bỏ phần đơn phương đầu/cuối ở cả 2 bản, xóa số trang chạy (`1`–`127` ở Vi, `1`–`49` ở Zh), xóa đúng `25` ký hiệu chú thích nội dòng `(1)`..`(24)` + `(8a)` ở bản Vi, chuẩn hóa khoảng trắng trước dấu câu (`? ! : ;`) và bảo toàn tổ tự thức CBETA `[...]`.
  - **Bước 3 (`src/03_parse_sections.py`):** Khai báo bảng ánh xạ `BAOVUONG_SECTION_ANCHORS` (`25` mục chính + các sub-anchor nội bộ ở các mục dài/đặc thù) để khóa cứng 1–1 và xuất kiểm toán tỷ lệ độ dài (`section_coverage_audit.json`).
  - **Bước 4 (`src/04_segment_sentences.py`) & Hậu xử lý (`src/aligners/postprocess_baovuong.py`):** Bổ sung xử lý bảo toàn tổ tự thức `[土*此]`, gom/tách hợp lý đoạn Thần chú Vãng Sanh (`S14`) và bài kệ Hồi hướng 16 câu (`S24`), cùng bước hậu xử lý tự động lọc bỏ đoạn Hán khuyết dịch ở `S09`.

---

## 2. Đối chiếu Toàn bộ Cấu trúc 25 Mục Song ngữ & Các Phần Đơn phương

### 2.1. Bảng kiểm toán 25 mục khớp tuyến tính 1–1 (`S01` – `S25`)

Sau khi cắt bỏ khối mục lục `寶王三昧念佛直指總目` (tr. 6–7 Zh) để tránh trùng tên tiêu đề với thân bài, toàn bộ `25` mục song ngữ khớp tuần tự tuyệt đối với **`36,198` chữ Hán** (`~1,560` câu thô) và **`174,206` ký tự Việt** (`~1,176` câu thô), dự kiến thu được **`1,150 – 1,300` cặp câu** sạch (nâng tổng sản lượng toàn repo từ `3,087` lên **`~4,250 – 4,400` cặp**):

| Mã | Tiêu đề Hán (`ZH_Text_T1974.pdf`) | Tr. Zh | Chữ Hán | Câu Zh | Tiêu đề Việt (`VI_Text_MinhChanh.pdf`) | Tr. Vi | Ký tự Vi | Câu Vi | Tỷ lệ `V/H` |
|:---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| `S01` | `刻寶王三昧念佛直指序` | 6 | 381 | 15 | `1. Lời giới thiệu của Đại sư Ngẫu Ích` | 6–7 | 1,756 | 12 | `4.61` |
| `S02` | `寶王三昧念佛直指卷上(并序)` | 7 | 183 | 6 | `2. Lời tựa` | 8 | 752 | 6 | `4.11` |
| `S03` | `極樂依正第一` | 7–9 | 1,711 | 58 | `3. Y, Chánh cõi Cực-Lạc` | 9–12 | 7,973 | 54 | `4.66` |
| `S04` | `斥妄顯真第二` | 9–12 | 2,357 | 113 | `4. Phá vọng hiển chơn` | 13–18 | 10,655 | 70 | `4.52` |
| `S05` | `呵謬解第三` | 12–13 | 1,649 | 73 | `5. Trách cứ nhận thức sai lầm` | 19–22 | 7,904 | 54 | `4.79` |
| `S06` | `正明心佛觀慧第四` | 13–17 | 2,837 | 133 | `6. Phân tích tâm Phật, quán huệ` | 23–30 | 13,406 | 94 | `4.73` |
| `S07` | `道場尊像念佛正觀第五` | 17–18 | 1,624 | 60 | `7. Tôn tượng Phật tại Đạo tràng` | 31–35 | 7,650 | 44 | `4.71` |
| `S08` | `闢斷空邪說第六` | 18–20 | 1,665 | 73 | `8. Phá thuyết chấp không` | 36–40 | 8,161 | 50 | `4.90` |
| `S09` | `開示禪佛不二法門第七` | 20–22 | 1,459 | 69 | `9. Khai thị thiền tịnh không hai` | 41–44 | 5,828 | 45 | **`3.99`** *(xem 3.2)* |
| `S10` | `示諸佛二土折攝法門第八` | 22–23 | 1,181 | 48 | `10. Giải thích tâm chán Ta bà vui về Cực-Lạc` | 45–48 | 5,626 | 39 | `4.76` |
| `S11` | `勸修第九` | 23–24 | 1,063 | 42 | `11. Khuyến tu.` | 49–51 | 5,177 | 25 | `4.87` |
| `S12` | `勸戒殺第十` | 25–27 | 2,247 | 98 | `12. Khuyên giữ giới sát sanh` | 52–58 | 11,216 | 72 | `4.99` |
| `S13` | `勸持眾戒第十一` | 27–28 | 428 | 20 | `13. Khuyên giữ các giới` | 59–60 | 2,143 | 15 | `5.01` |
| `S14` | `勉起精進力第十二` | 28 | 761 | 33 | `14. Khuyên nỗ lực tinh tấn` | 61–63 | 3,560 | 28 | `4.68` |
| `S15` | `正行第十三` | 28–30 | 1,020 | 44 | `15. Chánh hạnh` | 64–67 | 5,241 | 27 | `5.14` |
| `S16` | `別明客途所修三昧第十四` | 30–32 | 2,712 | 126 | `16. Biện minh phương cách tu tam muội` | 68–75 | 12,846 | 89 | `4.74` |
| `S17` | `三昧儀式第十五` | 32–34 | 1,336 | 70 | `17. Nghi thức tu Tam muội` | 76–79 | 6,728 | 46 | `5.04` |
| `S18` | `揚佛下化之力第十六` | 34–36 | 1,613 | 59 | `18. Tán thán đức hóa độ của Phật` | 80–84 | 7,858 | 41 | `4.87` |
| `S19` | `十大礙行第十七` | 36–37 | 1,252 | 44 | `19. Mười điều chướng ngại` | 85–88 | 6,196 | 76 | `4.95` |
| `S20` | `羅顯眾義第十八` | 37–40 | 2,603 | 100 | `20. Nghĩa nhứt hạnh Tam muội.` | 89–95 | 12,753 | 79 | `4.90` |
| `S21` | `獨示一願四義之門第十九` | 40–41 | 1,387 | 84 | `21. Hiển thị một nguyện gồm đủ bốn nghĩa` | 96–100 | 6,957 | 64 | `5.02` |
| `S22` | `示念佛滅罪義門第二十` | 41–43 | 1,377 | 59 | `22. Giải thích nghĩa niệm Phật tiêu tội` | 101–104 | 6,872 | 36 | `4.99` |
| `S23` | `略示列祖行門第二十一` | 43–44 | 880 | 41 | `23. Lược thuật chư Tổ vãng sanh` | 105–107 | 5,390 | 36 | `6.12` |
| `S24` | `正示迴向普勸往生第二十二` | 44 | 588 | 18 | `22. Hồi hướng, khuyên cầu vãng sanh` *(in nhầm số)* | 108–110 | 2,904 | 20 | `4.94` |
| `S25` | `附破妄念佛說(一名直指心要)` | 46–48 | 1,884 | 74 | `Phụ Lục 1: Niệm Phật phá vọng` | 111–115 | 8,654 | 54 | `4.59` |
| **Tổng** | **25 mục song ngữ** | **6–48** | **36,198** | **1,560** | **25 mục song ngữ** | **6–115** | **174,206** | **1,176** | **`4.81`** |

*(Ghi chú: `S23` có tỷ lệ `V/H = 6.12` cao hơn trung bình hoàn toàn tự nhiên do mật độ dày đặc danh hiệu chư Tổ & địa danh phiên âm Hán-Việt như `Đông Tấn Viễn Tổ`, `Vĩnh Minh Trí Giác thiền sư`, `Trường Lô Trách thiền sư`...)*

### 2.2. Danh mục các phần đơn phương cần loại bỏ trước khi gióng hàng

- **Chỉ tồn tại ở bản Hán (`ZH_Text_T1974.pdf`):**
  1. **Trang 1–4:** Ảnh bìa ebook, `目次`, `贊助資訊`, `編輯說明` của CBETA.
  2. **Trang 5–6 (`No. 1974` → trước `刻寶王三昧念佛直指序`):** Bài tựa khắc in lại lần hai của Đại sư Ngẫu Ích (`重刻寶王三昧念佛直指序`, viết cho cư sĩ Xa Tịnh Trực — bản Việt không dịch bài này mà chỉ dịch bài tựa khắc lần đầu `刻...序`).
  3. **Trang 6–7 (`寶王三昧念佛直指總目` → trước `寶王三昧念佛直指卷上(并序)`):** Mục lục Hán văn nguyên tác và các dòng colophon/wrapper đầu cuối quyển (`蕅益道人智旭著`, `四明鄞江沙門妙叶集`, `寶王三昧念佛直指卷上(終)`, `寶王三昧念佛直指卷下`, `寶王三昧念佛直指下`).
  4. **Trang 45–46 (`附真妄心境圖說` → trước `附破妄念佛說`):** Đồ hình `真妄心境勝劣之圖` (ảnh `X80` kích thước `659x661`) và bài thuyết minh đồ hình (kiểm tra từ khóa toàn văn bản Việt xác nhận dịch giả Minh Chánh lược bỏ hoàn toàn mục này).
  5. **Trang 48–50 (`跋語` → hết trang 50):** Bài bạt của cư sĩ Xa Tịnh Trực (`車淨直`) cùng trang `聯絡我們`, `贊助資訊`, `贊助捐款` của CBETA.

- **Chỉ tồn tại ở bản Việt (`VI_Text_MinhChanh.pdf`):**
  1. **Trang 1–5:** Trang bìa, `Lời Giới Thiệu của HT. Thích Đức Niệm` (tr. 2–3), bài thơ `KHUYÊN TU` của Nhất Nguyên Đại Sư (tr. 4), `MỤC LỤC` (tr. 5), và cụm tiêu đề mở đầu trang 6 (`Bảo Vương Tam Muội / Niệm Phật Trực Chỉ / (Tứ Minh Ngân Giang Sa-môn Diệu-Hiệp soạn) / *********************`).
  2. **Trang 116 (`Phụ Lục 2: Kệ Tứ liệu giản`):** Bốn bài kệ Tứ Liệu Giản của Vĩnh Minh Diên Thọ do người biên tập Việt ngữ phụ đính thêm (không có trong `T1974`).
  3. **Trang 117–124 (`Phụ lục 3: Văn khuyến phát tâm Bồ-đề`):** Bản dịch tác phẩm của Tổ Tỉnh Am trích từ tập *Mấy Điệu Sen Thanh* (HT. Thích Thiền Tâm dịch) ghép thêm vào cuối sách.
  4. **Trang 125–127 (`Chú thích` & Hồi hướng):** `24` mục chú thích thuật ngữ của dịch giả (tr. 125–126) và 4 câu kệ hồi hướng + dòng ghi ngày dịch xong `8 tháng 4 năm 2001` (tr. 127).

---

## 3. Chi tiết 5 Nhóm Bất thường & Bẫy Kỹ thuật kèm Dẫn chứng Thực tế

### 3.1. Nhầm số thứ tự đề mục trong thân sách Việt & Dị tự tiêu đề trong sách Hán

- **Ở bản Việt (trang 108):** Mục lục trang 5 ghi đúng thứ tự `23/ Lược thuật chư Tổ vãng sanh ... 105` và `24/ Hồi hướng khuyên cầu vãng sanh ... 108`. Tuy nhiên, trong thân sách trang 108 tiêu đề lại in nhầm thành **`22. Hồi hướng, khuyên cầu vãng sanh`** (trùng số `22.` với mục ở trang 101 `22. Giải thích nghĩa niệm Phật tiêu tội`, nhiều khả năng do người đánh máy nhìn theo chữ `第二十二` của nguyên bản Hán).
- **Ở bản Hán (trang 6–7 vs thân bài):** Giữa khối `寶王三昧念佛直指總目` và tiêu đề thực tế trong thân bài có sự khác biệt chữ dị thể (`訶謬解第三` ở Tổng mục vs `呵謬解第三` ở tr. 12; `正示廻向...` ở Tổng mục vs `正示迴向...` ở tr. 44; `附真妄心勝劣圖說` ở Tổng mục vs `附真妄心境圖說` ở tr. 45).
- **Hệ quả kỹ thuật:** Nếu Bước 3 không cắt bỏ khối `總目` trước khi tìm mốc, hàm tìm chuỗi sẽ bắt nhầm vào dòng mục lục làm rỗng `20/25` chương; đồng thời bên bản Việt bắt buộc phải bắt mốc theo **chuỗi tiêu đề đầy đủ** thay vì regex số thứ tự tăng dần.

---

### 3.2. Bản Việt lược dịch 1 đoạn công án Thiền (~`250` chữ Hán / `11` câu) tại Mục `S09`

Nhờ kiểm toán tỷ lệ độ dài `V/H` ở Bảng 2.1, phát hiện `S09` (`開示禪佛不二法門第七` ↔ `9. Khai thị thiền tịnh không hai`) có tỷ lệ `3.99` thấp bất thường so với dải `4.52 – 5.14` của toàn sách. Đối chiếu trực tiếp chỉ ra chính xác vị trí dịch giả Minh Chánh lược dịch:

- **Bản Hán (trang 21):**
  ```text
  咦到這裏，切忌錯會。不得動著，動著則喫我手中痛棒有
  分。若謂此說是曹溪門下搕[打-丁+(天/韭)]堆頭觸著得底，且未
  曾夢見在，我早打折爾驢腰間，恐不容汝如此計較。答：亦不外此
  計較。又汝莫謂計較有心、計較無心。我幾曾計較來？問：只此早
  是計較了。答：我適來說什麼底？問者不會，良久又問：若一切是
  佛，則糞箕苕箒皆可酬彼所問，何特以極劣乾屎橛而作答耶？答：
  既一切是佛，則門窓戶闥目前諸境皆可為問，何特取是勝之佛而為
  問耶？故知問者心地本純、太取其高，而答者欲破彼執，反取其劣
  耳。若知屎橛非劣，則佛亦且非優，豈可謂彼語有不同，而妄認禪
  佛為異行哉？問：此念佛法門若如此奇特，與少室指心成佛之說...
  ```
- **Bản Việt (trang 43):**
  ```text
  Phải suy nghĩ kỷ tránh xa lầm lẫn, không được dao động, dao
  động thì tự đã có phần sai quấy.

  Hỏi: Pháp môn niệm Phật đặc biệt như vậy cũng như thuyết chỉ
  tâm thành Phật...
  ```
  → Toàn bộ `11` câu đối đáp công án khẩu ngữ Thiền tông từ `若謂此說是曹溪門下...` đến `...而妄認禪佛為異行哉？` hoàn toàn không được dịch sang tiếng Việt.

- **Hệ quả kỹ thuật:**
  1. Tuyệt đối **không bật `--merge-empty`** khi chạy BertAlign để tránh ép gộp 11 câu Hán này vào câu Việt trước/sau gây lỗi `OMISSION` / trượt dây chuyền.
  2. Khóa thêm **sub-anchor nội bộ** ngay tại `問：此念佛法門若如此奇特` ↔ `Hỏi: Pháp môn niệm Phật đặc biệt như vậy` trong `S09` để cô lập gọn phần nửa đầu và nửa sau của `S09`; các cặp `1-0` rơi vào đoạn công án bị lược dịch sẽ tự động xuất ra `unmatched_audit.json` và được loại sạch ở bước hậu xử lý (kèm ghi nhận minh bạch vào `REPORT.md`).

---

### 3.3. Ký hiệu chú thích nội dòng `(1)`..`(24)` và nhiễu dấu câu trong bản Việt

Quét toàn bộ `110` trang chính văn bản Việt (tr. 6–115) ghi nhận:

- `0` ký tự superscript cỡ nhỏ, nhưng có đúng **`25` ký hiệu chú thích đặt trong ngoặc đơn** nằm trực tiếp giữa dòng văn bản: `(1)` đến `(8)`, `(8a)`, và `(9)` đến `(24)` (ví dụ tr. 11: `nhị giác (1)`, tr. 28: `tam hoặc (4) lập tam pháp (5)`, tr. 47: `mười tám pháp bất cọng (8a)`, tr. 51: `hãy nên suy nghĩ đó ! . (11).`).
- Song song đó, bản Việt còn có các cụm ngoặc đơn **thuộc nội dung dịch thuật hợp lệ** không được xóa nhầm:
  - Trang 62 (`S14`): `mười vạn (100.000) lần`, `hai mươi vạn (200.000) biến`, `ba mươi vạn (300.000) lần`.
  - Trang 78 (`S17`): `hữu nhiễu (chiều kim đồng hồ)`.
  - Các chú giải từ vựng ngắn của dịch giả như `(giới)`, `(trí tuệ)`...
- Có **`163` vị trí thừa khoảng trắng trước dấu câu** (` ?`, ` !`, ` :`, ` ;`), lỗi dấu câu kép `! .` (tr. 51), và một vài lỗi chính tả đánh máy nhẹ trong bản gốc (như `thinê ma` thay vì `thiên ma` ở tr. 61 — theo quy tắc đồ án giữ nguyên từ ngữ của bản dịch hoặc chỉ chuẩn hóa dấu câu/khoảng trắng).

---

### 3.4. Chữ Hán tổ tự thức CBETA (`組字式`) & Chú thích xen dòng trong bản Hán

Quét toàn bộ bản Hán `ZH_Text_T1974.pdf` phát hiện đúng **`3` biểu thức tổ tự thức CBETA** (`[...]`):

1. Trang 5: `車[卄/((寮-一)-(日/小)+山)]蕃居士` → nằm trong bài tựa 1 (`重刻...序`), tự động bị loại khi cắt bỏ phần đơn phương.
2. Trang 21 (`S09`): `搕[打-丁+(天/韭)]堆頭` → nằm đúng trong đoạn công án 11 câu bị bản Việt lược dịch.
3. Trang 30 (`S16` — `別明客途所修三昧第十四`): `初當先立不欺心，藏德露[土*此]、慎毋矜耀` → **nằm trong phần có dịch tiếng Việt** (tương ứng câu *"trước phải lập tâm không dối trá, ẩn đức lộ lỗi, cẩn thận đừng khoe khoang"*).

Đồng thời trong vùng `S01`–`S25` có `2` chú thích ngoặc đơn Hán văn cần lưu ý:
- Trang 28 (`S14`): `舍　吉哩也　葛哩　莎喝(與奈同音)` — chú thích cách đọc âm Phạn `(與奈同音)` ở cuối bài thần chú (bản Việt không dịch cụm chú âm này).
- Trang 46 (`S25`): `附破妄念佛說(一名直指心要)` — nằm trên dòng tiêu đề mục `S25`.

---

### 3.5. Đặc thù phân đoạn ở Thần chú (`S14`), Kệ Hồi hướng (`S24`) & Các mục liệt kê (`S06`, `S19`)

1. **Đoạn Thần chú Vãng Sanh trong `S14` (tr. 28 Zh ↔ tr. 63 Vi):**
   - Bản Hán trình bày bài chú trên `7` dòng, phân cách các cụm âm tiết bằng khoảng trắng fullwidth `\u3000`, **không có dấu chấm câu `。`** ở cuối bài chú (`奈麻辣怛納　特囉耶也 ... 莎喝(與奈同音)`), ngay dòng dưới vào thẳng câu văn xuôi `亦名無量壽如來根本真言。`. Nếu chạy thẳng `segment_han_text` hiện tại (vốn xóa sạch `\s+` và đợi dấu `。`), toàn bộ bài chú sẽ bị dính liền vào câu văn xuôi kế tiếp!
   - Trong khi đó, bản Việt (tr. 63) phiên âm thành `2` câu kết thúc bằng dấu chấm (`Nại ma lạt đát nạp... đát đích dã thát.` và `Án ! A di rị đế... tóa hắc.`), rồi mới đến câu `Cũng có tên là “Vô-Lượng-Thọ Như-Lai căn bổn” chơn ngôn...`.
   - **Cách xử lý:** Tự động chèn dấu ngắt câu sau bài chú Hán (trước `亦名無量壽如來根本真言`) và xóa chú âm `(與奈同音)` hoặc khóa riêng bài chú thành 1 sub-block để BertAlign dễ dàng ghép `1-2` / `1-1` chuẩn xác mà không lem sang câu văn xuôi sau đó.

2. **Bài kệ Hồi hướng cuối thiên 22 trong `S24` (tr. 44 Zh ↔ tr. 109–110 Vi):**
   - Bản Hán gồm `8` dòng đôi cách nhau bởi `\u3000` (`極樂世界最清淨，　莊嚴微妙超世間， / 彌陀願力同虛空，　相好光明亦如是。` — tổng `4` dấu `。` cho `8` cặp câu 7 chữ = `16` vế thơ).
   - Bản Việt gồm `16` dòng thơ rời, có dấu chấm ở các dòng thứ `2, 8, 12, 16` (khớp đúng `4` khổ 4 câu với `4` dấu `。` của bản Hán!). Như vậy tách theo dấu chấm câu tự nhiên ở cả hai bên đã tự động đồng bộ theo từng khổ kệ!

3. **Các mục dài có cấu trúc Hỏi–Đáp (`問：/答：`) hoặc đánh số (`1..10`):**
   - Toàn văn có ~`28` lượt `問` / `34` lượt `答` bên Hán tương ứng `22` lượt `Hỏi:` / `30` lượt `Đáp:` bên Việt; riêng `S19` (`十大礙行第十七` ↔ `19. Mười điều chướng ngại`) có cấu trúc `10` điều chướng ngại rất rõ ràng nhưng cách ngắt dấu chấm câu ở Việt (`76` câu) vụn hơn Hán (`44` câu). BertAlign với `--max_align 8` xử lý hoàn toàn tốt các quan hệ `1-2` / `1-3` này trong phạm vi từng section `S01`–`S25` (mỗi section chỉ dài trung bình `40–130` câu, rất vừa tầm cửa sổ tối ưu của BertAlign).

---

## 4. Tổng hợp Cách sửa Kỹ thuật cho từng Nhóm Vấn đề

| Nhóm vấn đề | Cách xử lý | Rule & Kỹ thuật cụ thể | Kết quả kỳ vọng |
|---|---|---|---|
| **1. Phần thừa đơn phương ở 2 file PDF** *(tr. 1–6 & 45–46 & 48–50 Zh; tr. 1–5 & 116–127 Vi)* | **Tự động 100% ở Bước 2–3** | - **File Zh:** Chỉ giữ vùng từ `刻寶王三昧念佛直指序` (tr. 6) đến trước `跋語` (tr. 48); cắt bỏ khối `寶王三昧念佛直指總目` (tr. 6–7), khối `附真妄心境圖說` (tr. 45–46), số trang đầu trang `^\d+$` và các dòng wrapper tên quyển/tác giả.<br>- **File Vi:** Chỉ giữ vùng từ `1. Lời giới thiệu của Đại sư Ngẫu Ích` (tr. 6) đến trước `Phụ Lục 2: Kệ Tứ liệu giản` (tr. 116); xóa số trang cuối trang `^\d+$`. | Loại sạch 100% các bài tựa thừa, mục lục, đồ hình không dịch, phụ lục ghép thêm và phần chú thích cuối sách. |
| **2. Trùng số mục `22.` (tr. 108 Vi) & dị tự tiêu đề Zh** | **Tự động bằng bảng Anchor tường minh** | Định nghĩa `BAOVUONG_SECTION_ANCHORS` (`25` cặp mốc tiêu đề đầy đủ trong thân bài sau khi đã bỏ Mục lục), kèm mốc phụ trong `S09` (`問：此念佛法門若如此奇特` ↔ `Hỏi: Pháp môn niệm Phật đặc biệt như vậy`). Xuất `section_coverage_audit.json` kiểm tra `Ratio V/H` từng block. | Khóa cứng 1–1 toàn bộ `25` mục không phụ thuộc số thứ tự in nhầm; cô lập sai lệch trong phạm vi từng mục. |
| **3. Đoạn công án `11` câu bị lược dịch ở `S09`** *(tr. 21 Zh / tr. 43 Vi)* | **Cô lập bằng BertAlign + Hậu xử lý tự động** | Chạy BertAlign **không bật `--merge-empty`** để các câu Hán không có bản dịch tự rơi vào `unmatched_audit.json` dưới dạng `1-0`; script hậu xử lý `postprocess_baovuong.py` lọc bỏ cặp `1-0`/`0-1` khuyết nguồn và ghi log vào `postprocess_audit.json` + `REPORT.md`. | `0` câu bị ghép ép sai nghĩa; thành phẩm cuối đạt `MISSING = 0` và truy vết minh bạch. |
| **4. Chú thích `(1)`..`(24)` & dấu câu bản Việt** | **Tự động bằng Regex chọn lọc** | - Xóa chỉ mục chú thích bằng regex chính xác `\s*\((?:[1-9]|1\d|2[0-4]|8a)\)` (bảo toàn `(100.000)`, `(200.000)`, `(300.000)`, `(giới)`...).<br>- Xóa khoảng trắng thừa trước `[,.;:?!]` và khử dấu câu kép `! .` → `!`, `? .` → `?`. | Câu tiếng Việt sạch tự nhiên, không mất thông tin số lượng trong bản dịch, không sinh câu rỗng `.` do dấu câu kép. |
| **5. Tổ tự thức `[土*此]` (`S16`) & Thần chú không dấu chấm (`S14`)** | **Chuẩn hóa trước khi tách câu Bước 4** | - Bảo toàn cụm tổ tự thức `\[[^\]]+\]` như chữ Hán liền mạch trong `segment_han_text`.<br>- Tại `S14`, ngắt riêng khối thần chú trước `亦名無量壽如來根本真言` (tách thành 2 vế tại `唵` để đồng bộ với 2 câu `Nại ma...` / `Án !...` bên bản Việt) và bỏ chú âm nhỏ `(與奈同音)`. | Không đứt gãy câu chứa chữ dị thể CBETA; bài Thần chú Vãng Sanh khớp sạch với bản phiên âm tiếng Việt mà không dính vào câu văn xuôi kế tiếp. |

---

## 5. Kế hoạch Chỉnh sửa trên Codebase Hiện tại (Tương thích `bachtruong` & `bangcusi`)

Toàn bộ mã nguồn hiện đã hỗ trợ `--book {bachtruong,bangcusi}`. Việc tích hợp cuốn thứ ba chỉ cần mở rộng thêm lựa chọn `--book baovuong` xuất ra thư mục độc lập `data_processed_baovuong/` và `DELIVERABLES_BAOVUONG/`:

| Bước | File trong codebase | Mức độ chỉnh sửa | Nội dung thay đổi cụ thể |
|---|---|---|---|
| **Bước 1** | `src/01_extract_raw.py` | **Sửa rất nhẹ** | Thêm profile `"baovuong"` vào `BOOK_PROFILES` (`Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` → `vi_raw.txt`, `Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` → `zh_raw.txt`), xuất `data_processed_baovuong/01_raw_txt/` và kiểm chứng `zh_truncation_warnings.json`. |
| **Bước 2** | `src/02_decode_and_clean.py` | **Bổ sung nhánh `baovuong`** | Thêm `"baovuong"` vào `BOOK_DECODE_PROFILES`; viết hàm `process_baovuong_vi` và `process_baovuong_zh` thực hiện lọc trang/khối đơn phương, xóa số trang chạy, xóa `25` chú thích `(1)`..`(24)`/`(8a)`, chuẩn hóa dấu câu Việt & bảo toàn tổ tự thức Zh; xuất `vi_decoded.txt`, `zh_decoded.txt` và `clean_stats.json`. |
| **Bước 3** | `src/03_parse_sections.py` | **Bổ sung parser `baovuong`** | Thêm `"baovuong"` vào `BOOK_SECTION_PROFILES`; cài đặt `BAOVUONG_SECTION_ANCHORS` (`25` mục + sub-anchor cho `S09`, `S14`), xuất `baovuong_sections.json` và `section_coverage_audit.json` tại `data_processed_baovuong/03_sections/`. |
| **Bước 4** | `src/04_segment_sentences.py` | **Sửa nhẹ** | Thêm `"baovuong"` vào `BOOK_SEGMENT_PROFILES`; đảm bảo bảo vệ dấu câu/ký hiệu bên trong tổ tự thức `[...]` và xử lý tách sạch khối thần chú ở `S14` cùng dòng dẫn `:` (`thưa rằng:`, `nói rằng:`); xuất `sentences_han.json`, `sentences_viet.json`. |
| **Bước 5** | `src/aligners/common.py`, `src/aligners/bertalign_runner.py`, `src/aligners/postprocess_baovuong.py` *(mới)* | **Sửa nhẹ + thêm hậu xử lý** | Thêm `"baovuong"` vào `BOOK_ALIGN_PROFILES`; chạy `bertalign_runner.py --book baovuong --max_align 8` (tắt `--merge-empty`) trên GPU Colab để lấy `bertalign_raw.json` + `unmatched_audit.json`; viết `postprocess_baovuong.py` tự động xử lý các bead lệch nhẹ và loại đoạn khuyết dịch `S09` → xuất `baovuong_aligned_final.json`. |
| **Bước 6** | `src/06_export_deliverables.py`, `README_BERTALIGN_REMOTE.md` | **Sửa nhẹ** | Thêm `"baovuong"` vào `BOOK_EXPORT_PROFILES` xuất `DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.{tsv,xlsx}`, `REPORT.md` (cập nhật tổng số cặp cả 3 bộ sách) và bổ sung lệnh chạy Colab mục 5 trong `README_BERTALIGN_REMOTE.md`. |
