# BẢNG TỔNG HỢP KẾT QUẢ KIỂM ĐỊNH THỦ CÔNG (3 BỘ SÁCH — THÀNH VIÊN 1)

Tài liệu này tổng hợp đầy đủ kết quả **chấm mẫu cặp dóng hàng** (2 lượt ngẫu nhiên phân tầng: `seed=42` trước/sau sửa và `seed=2026` mẫu mới độc lập sau sửa, tổng **`300` lượt cặp chấm**) và **đối chiếu trang PDF gốc vs văn bản sạch** (`6` tệp PDF $\times$ `5` trang/lượt).

---

## 1. Bảng tổng hợp tỷ lệ lỗi chấm mẫu (`Guideline.pdf` Mục 7–8)

- **Công thức:** $\text{Tỷ lệ lỗi} = \frac{\text{OMISSION} + \text{ADDITION} + \text{MISSING}}{\text{Số cặp kiểm tra hợp lệ}}$
- **Ngưỡng đánh giá:** Đạt nghiệm thu $\le 30\%$; mục tiêu an toàn nội bộ $\le 20\%$.

| Bộ sách | Sản lượng cuối (`parallel`) | Lượt 1 trước sửa (`seed=42`, n=50) | Tỷ lệ Lượt 1 | Lượt 1 sau sửa (`seed=42`) | Lượt 2 độc lập sau sửa (`seed=2026`, n=50) | Tỷ lệ lỗi thực tế sau sửa (Lượt 2) | Kết luận |
|---|---:|---|---:|---:|---|---:|:---:|
| *Sắc Tứ Bách Trượng Thanh Quy* (Q5–Q6) | `957` | `43 OK / 4 OM / 3 AD / 0 MS` (`7` lỗi) | `14.0%` | `0/50` (`0.0%`) | `44 OK / 0 OM / 6 AD / 0 MS` (`6` lỗi) | **`12.0%`** | **ĐẠT** |
| *Bàng Cư Sĩ Ngữ Lục* (`X69n1336`) | `2,123` | `49 OK / 1 OM / 0 AD / 0 MS` (`1` lỗi) | `2.0%` | `0/50` (`0.0%`) | `47 OK / 2 OM / 1 AD / 0 MS` (`3` lỗi) | **`6.0%`** | **ĐẠT** |
| *Bảo Vương Tam Muội* (`T47n1974`) | `1,029` | `47 OK / 3 OM / 0 AD / 0 MS` (`3` lỗi) | `6.0%` | `0/50` (`0.0%`) | `47 OK / 1 OM / 2 AD / 0 MS` (`3` lỗi) | **`6.0%`** | **ĐẠT** |
| **Tổng cộng (3 bộ sách)** | **`4,109`** | **`139 OK / 8 OM / 3 AD / 0 MS` (`11` lỗi)** | **`7.3%`** | **`0/150` (`0.0%`)** | **`138 OK / 3 OM / 9 AD / 0 MS` (`12` lỗi)** | **`8.0%`** | **ĐẠT** |

---

## 2. Bảng đối chiếu tối thiểu 5 trang PDF gốc vs Văn bản sạch (`HUONG_DAN.docx`)

| Tác phẩm & Tệp PDF nguồn (`01_raw_pdf/`) | 5 trang đối chiếu Lượt 1 (`pdf_5page_spotcheck.md`) | Kết quả Lượt 1 | 5 trang đối chiếu Lượt 2 (`independent_after_fix/`) | Kết quả Lượt 2 | Ghi chú kỹ thuật |
|---|---|---:|---|---:|---|
| *Bách Trượng* — `SacTuBachTruongThanhQuy-q5.pdf` | `[23, 52, 70, 104, 118]` | **5/5 Khớp** | `[18, 32, 72, 102, 137]` | **5/5 Khớp** | Giải mã VNI-Windows → NFC chính xác, sạch `LỜI BÀN` |
| *Bách Trượng* — `SacTuBachTruongThanhQuy-q6.pdf` | `[5, 23, 48, 70, 82]` | **5/5 Khớp** | `[18, 34, 57, 69, 93]` | **5/5 Khớp** | Sửa lỗi CMap Q6 chính xác, bảo toàn chữ Hán |
| *Bàng Cư Sĩ* — `Vi - Dương Đình Hỷ.pdf` | `[21, 81, 120, 142, 203]` | **5/5 Khớp** | `[37, 69, 98, 142, 197]` | **5/5 Khớp** | Chuẩn Unicode, sạch số trang & khoảng trắng chữ Hán |
| *Bàng Cư Sĩ* — `Zh - X1336.pdf` | `[4, 10, 15, 20, 25]` | **5/5 Khớp** | `[4, 10, 15, 21, 28]` | **5/5 Khớp** | Tr. 15 gốc có 1 dòng thơ cụt lề phải (không ảnh hưởng Luồng A) |
| *Bảo Vương* — `VI_Text_MinhChanh.pdf` | `[6, 31, 61, 81, 101]` | **5/5 Khớp** | `[10, 47, 66, 81, 96]` | **5/5 Khớp** | Sạch số trang & chú thích nội dòng `(1)`..`(24)`/`(8a)` |
| *Bảo Vương* — `ZH_Text_T1974.pdf` | `[6, 17, 23, 32, 47]` | **5/5 Khớp** | `[12, 16, 24, 35, 48]` | **5/5 Khớp** | Đủ chữ, đúng thứ tự, `0` dòng cụt |

---

## 3. Danh sách chi tiết `11` cặp lỗi Lượt 1 (`seed=42`) & Trạng thái khắc phục

| STT | Bộ sách | Mẫu / Dòng TSV cũ | Block | Nhãn | Nguyên nhân & Cách đã sửa bằng `postprocess` |
|:---:|---|---|---|---|---|
| 1 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `01` (dòng `4`) | `q5_01_1136c18` | `ADDITION` | Vế Việt dính thêm vế cuối 'phải bày trí tòa vị và ghế ngồi của giới sư.' thuộc câu Hán kế tiếp (dòng 5). → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 2 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `19` (dòng `358`) | `q5_24_1141b15` | `OMISSION` | Cụm mở đầu '同至寮' (cùng đến liêu) bị đẩy sang cuối câu Việt dòng 357. → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 3 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `23` (dòng `424`) | `q5_28_1142b05` | `OMISSION` | Vế cuối '鳴照堂板。' (đánh bản chiếu đường) bị đẩy sang đầu câu Việt dòng 425. → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 4 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `36` (dòng `672`) | `q6_07_1144b06` | `ADDITION` | Vế Việt dính thêm cụm 'Khi đi chơi núi, phải mang theo' thuộc câu Hán kế tiếp (dòng 673). → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 5 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `44` (dòng `841`) | `q6_09_1147b19` | `ADDITION` | Vế Việt dính cụm niệm Phật từ dòng 840 và bị ngắt mất nửa sau bài hồi hướng sang dòng 842 (vừa ADDITION vừa OMISSION). → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 6 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `46` (dòng `869`) | `q6_10_1147c08` | `OMISSION` | Phần đầu bài hồi hướng Hán bị ghép vào cuối dòng 868 nên dòng 869 chỉ còn 'Nam mô thập phương tam thế Phật...'. → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 7 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `49` (dòng `942`) | `q6_16_1148c18` | `OMISSION` | Lệch ranh giới: '拈度牒。' (cầm độ điệp) bị ghép với 'Kính cẩn thông bạch.' (của dòng 941), nghĩa đúng rơi sang dòng 943. → **Đã sửa bằng `postprocess_bachtruong.py`** |
| 8 | Bàng Cư Sĩ Ngữ Lục (X69n1336) | Mẫu `19` (dòng `364`) | `bcs_d15b_ke3bai` | `OMISSION` | Mất vế dẫn '士有偈曰：' (đã gắn ở dòng 363) và câu kệ thứ 6 '了事凡夫' không có trong phần Việt. → **Đã sửa bằng `postprocess_bangcusi.py`** |
| 9 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `01` (dòng `5`) | `bv_s01` | `OMISSION` | Vế cuối '蓮大師尚欲見而未能。' bị đẩy sang đầu dòng 6 ('Liên-Trì đại sư muốn tìm xem mà không thể được'). → **Đã sửa bằng `postprocess_baovuong.py`** |
| 10 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `24` (dòng `495`) | `bv_s14a` | `OMISSION` | Cụm cuối '欲入三昧。' bị tách sang đầu dòng 496 ('Muốn chứng nhập tam muội...'). → **Đã sửa bằng `postprocess_baovuong.py`** |
| 11 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `30` (dòng `613`) | `bv_s16` | `OMISSION` | Vế cuối '謂師但隨自意以垂其言。' bị đẩy sang đầu dòng 614 ('Đại sư đã tùy theo tâm mong cầu chỉ dạy'). → **Đã sửa bằng `postprocess_baovuong.py`** |

---

## 4. Danh sách chi tiết `12` cặp lỗi Lượt 2 độc lập (`seed=2026` — sau hậu xử lý)

| STT | Bộ sách | Mẫu / Dòng TSV cuối | Block | Nhãn | Mô tả lỗi ranh giới |
|:---:|---|---|---|---|---|
| 1 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `03` (dòng `54`) | `q5_01_1136c18` | `ADDITION` | Vế Việt dính thêm đầu bài kệ 'rồi lại đọc một bài kệ như sau...' thuộc dòng 55. |
| 2 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `04` (dòng `73`) | `q5_01_1136c18` | `ADDITION` | Vế Việt dính thêm cụm 'đại chúng cùng cất tiếng hòa theo.' thuộc dòng 74. |
| 3 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `15` (dòng `264`) | `q5_19_1140a14` | `ADDITION` | Vế Việt dính đầu câu trước 'Trụ trì đưa tiễn...' (dòng 263) và sót vế cuối sang dòng 265. |
| 4 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `21` (dòng `377`) | `q5_27_1141c11` | `ADDITION` | Vế Việt dính đuôi câu trước 'Hành giả mỗ của đường ty kính cẩn thông báo”.' (dòng 376). |
| 5 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `49` (dòng `937`) | `q6_16_1148c18` | `ADDITION` | Vế Việt dính 'Lại đánh một tiếng khánh' từ dòng 936 và lược vế cuối '却換掛絡'. |
| 6 | Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6) | Mẫu `50` (dòng `955`) | `q6_17_1149a20` | `ADDITION` | Vế Việt dính cụm 'Sau khi di cốt đã đặt vào bảo tháp, Tri sự phong tỏa tháp' thuộc dòng 954. |
| 7 | Bàng Cư Sĩ Ngữ Lục (X69n1336) | Mẫu `04` (dòng `76`) | `bcs_d04_donha` | `ADDITION` | Vế Việt dính thêm 'Đơn Hà hỏi: -Chỉ là cái này hay' thuộc câu trước (dòng 75). |
| 8 | Bàng Cư Sĩ Ngữ Lục (X69n1336) | Mẫu `11` (dòng `201`) | `bcs_d06_tungson` | `OMISSION` | Vế Hán gồm cả câu hỏi của Cư sĩ '士曰：「不及箇什麼？」' nhưng không có trong vế Việt dòng 201. |
| 9 | Bàng Cư Sĩ Ngữ Lục (X69n1336) | Mẫu `19` (dòng `370`) | `bcs_d16b_cusi_congai` | `OMISSION` | Cụm cuối '隨處而居。' (tùy chỗ mà ở) bị bản dịch gốc lược bỏ ở dòng 370. |
| 10 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `05` (dòng `86`) | `bv_s04` | `ADDITION` | Vế Việt dính thêm cụm cuối 'dụng thì thật có thể rời khỏi Ta-bà...' thuộc dòng 87. |
| 11 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `13` (dòng `249`) | `bv_s07` | `OMISSION` | Vế cuối '皆能使人發乎妙解悟心證聖。' bị đẩy sang đầu dòng 250. |
| 12 | Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974) | Mẫu `28` (dòng `573`) | `bv_s16` | `ADDITION` | Vế Việt dính thêm cụm cuối 'dù trời nóng bức hay giá lạnh, đều phải cẩn thận.' thuộc dòng 574. |

---

## 5. Danh mục file phiếu chấm chi tiết
- **Lượt 1 (`seed=42` — trước sửa):** `bachtruong_50_pairs.{md,tsv}`, `bangcusi_50_pairs.{md,tsv}`, `baovuong_50_pairs.{md,tsv}`, `before_fix/*_50_pairs.tsv`, `pdf_5page_spotcheck.md`.
- **Lượt 2 (`seed=2026` — mẫu độc lập sau sửa):** `independent_after_fix/bachtruong_50_pairs.{md,tsv}`, `independent_after_fix/bangcusi_50_pairs.{md,tsv}`, `independent_after_fix/baovuong_50_pairs.{md,tsv}`, `independent_after_fix/pdf_5page_spotcheck.md`.
- **Dữ liệu JSON tổng hợp tự động chèn vào `DELIVERABLES_*/REPORT.md`:** `manual_audit_summary.json`.
