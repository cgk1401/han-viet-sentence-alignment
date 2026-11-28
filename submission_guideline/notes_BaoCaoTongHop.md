# Ghi chú & Khung Thông tin Viết Báo cáo Tổng hợp Đồ án Dóng hàng Hán – Việt

Tài liệu này tổng hợp toàn bộ số liệu đã xác thực trong repo, đối chiếu theo `00_docs/Guideline.pdf`, `00_docs/HUONG_DAN.docx` và `00_docs/QuyDinhDoAn_Han_QuocNgu.docx` để làm từng bước cho đến khi xuất file báo cáo PDF hoàn chỉnh.

---

## 1. Checklist Việc Cần Làm (Làm từ từ trước khi nộp)

### 1.1. Hoàn thiện thông tin & kiểm tra thủ công
- [ ] Điền thông tin thành viên vào báo cáo: **Họ tên, MSSV, Email sinh viên**, mã đề tài / tên lớp (nếu giảng viên yêu cầu).
- [ ] **Soi tối thiểu 5 trang ngẫu nhiên** giữa PDF gốc (`01_raw_pdf/`) và text sạch (`03_text_sach/`) cho từng bộ sách, điền số trang đã đối chiếu vào mục `4.2` của `DELIVERABLES_SUBMISSION/REPORT.md` (hiện đang để placeholder `_[Điền...]_`) và đưa vào báo cáo tổng hợp.
- [ ] **Chấm mẫu ngẫu nhiên các cặp gióng hàng** theo 3 nhãn lỗi `OMISSION` / `ADDITION` / `MISSING` (`Guideline.pdf` Mục 7–8), tính `Tỷ lệ lỗi = Số cặp lỗi / Số cặp được kiểm tra hợp lệ` (ngưỡng đạt `<= 30%`, mục tiêu an toàn `<= 20%`). Nếu phát hiện lỗi trong mẫu, sửa và rà soát các lỗi tương tự trên toàn file trước khi chốt số liệu.
- [ ] **Chụp ảnh minh chứng phụ lục** (`QuyDinhDoAn_Han_QuocNgu.docx`):
  - [ ] Ảnh chụp mở file `.xlsx` (sheet `DONG_HANG`) cho thấy hiển thị đúng font Hán–Việt, không lỗi ô, không công thức.
  - [ ] Ảnh chụp mở file `.tsv` cho thấy đúng 2 cột phân cách bằng `\t`, không lệch cột.

### 1.2. Tài liệu mã nguồn & đóng gói nộp bài
- [ ] Hoàn thiện `README.md` (hiện mới có 1 dòng `# han-viet-sentence-alignment`): bổ sung mô tả dự án, phiên bản Python (`3.14.7`), OS, môi trường GPU Kaggle/Colab cho Bước 5, hướng dẫn chạy cho cả 3 `--book {bachtruong,bangcusi,baovuong}`.
- [ ] Chốt danh sách thư viện phụ thuộc (pinned dependencies trong `requirements.txt` / `README.md`, gồm `pymupdf`, `openpyxl`, và bộ thư viện BertAlign trên remote GPU).
- [ ] Kiểm tra lại `run_pipeline.py` (hoặc ghi chú rõ trong `USER_GUIDE.md` / `README.md` rằng `run_pipeline.py` hiện chạy mặc định cho `bachtruong`, còn chạy đa sách dùng tham số `--book` ở từng script `src/01`–`src/06`).
- [ ] Đóng gói file nộp theo đúng tên file zip / báo cáo PDF mà giảng viên quy định (ví dụ `<MSSV1_...>_report.pdf`, `source.zip`, thư mục sản phẩm `DELIVERABLES_SUBMISSION/`, `DELIVERABLES_BANGCUSI/`, `DELIVERABLES_BAOVUONG/`).

---

## 2. Bảng Kiểm kê Nguồn Dữ liệu (`Guideline.pdf` Mục 4 – Bước 2)

Cả 3 bộ sách đều là **PDF Text Layer** (trích xuất trực tiếp, không phải ảnh scan cần OCR), tổng cộng `6` file PDF nguồn trong `01_raw_pdf/`:

| Tác phẩm | Ngôn ngữ | Tên tệp PDF | Số trang | Định dạng & Bảng mã | Phạm vi & Ghi chú kỹ thuật |
|---|---|---|---:|---|---|
| **Sắc Tứ Bách Trượng Thanh Quy** (勅修百丈清規) | Song ngữ (Hán – Phiên âm – Việt chung file) | `SacTuBachTruongThanhQuy-q5.pdf` | 139 | PDF Text (**VNI-Windows** cho Việt; CJK chuẩn cho Hán) | Quyển 5 (`176,627` ký tự raw). Có các khối `LỜI BÀN` vắt trang cần loại bỏ; tách chữ khoảng trắng nếu đọc bằng `pypdf`. |
| **Sắc Tứ Bách Trượng Thanh Quy** (勅修百丈清規) | Song ngữ (Hán – Phiên âm – Việt chung file) | `SacTuBachTruongThanhQuy-q6.pdf` | 100 | PDF Text (**lỗi CMap** hoán đổi ở Việt; CJK chuẩn ở Hán) | Quyển 6 (`117,606` ký tự raw). Phải ánh xạ sửa CMap (`đĩ→đó`, `vơ→vô`...) và loại `LỜI BÀN`. |
| **Bàng Cư Sĩ Ngữ Lục** (龐居士語錄 — `X69n1336`) | Việt (kèm chữ Hán trong phần thơ kệ) | `Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf` | 205 | PDF Text (Unicode chuẩn) | Bản dịch Dương Đình Hỷ (`146,751` ký tự raw). Bỏ `5` trang bìa/mục lục; gồm văn xuôi đối thoại (`卷上`), Mục 17 và `172` bài kệ (đảo thứ tự Mục 17 so với bản Zh). |
| **Bàng Cư Sĩ Ngữ Lục** (龐居士語錄 — `X69n1336`) | Hán | `Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf` | 29 | PDF Text (Unicode CJK) | Nguyên tác CBETA (`19,678` ký tự raw). Có `4` byte `\x00`, `6` tiêu đề lặp đôi, và **`3` dòng bị cụt chữ cuối dòng** ở `卷上` trang 1 & trang 5 (phát hiện qua quét `bbox` Tukey IQR). |
| **Bảo Vương Tam Muội Niệm Phật Trực Chỉ** (寶王三昧念佛直指 — `T47n1974`) | Việt | `Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` | 127 | PDF Text (Unicode NFC 100%) | Bản dịch Minh Chánh (`205,439` ký tự raw). Giữ tr. 6–115 (`25` mục); bỏ tr. 1–5 & tr. 116–127 (Phụ lục 2–3, Chú thích, Hồi hướng); xóa `25` chú thích `(1)`..`(24)`/`(8a)`; tr. 108 in nhầm số mục `22.`. |
| **Bảo Vương Tam Muội Niệm Phật Trực Chỉ** (寶王三昧念佛直指 — `T47n1974`) | Hán | `Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` | 50 | PDF Text (Unicode CJK CBETA 2026.R2) | Nguyên tác CBETA (`47,575` ký tự raw; `0` dòng cụt). Giữ tr. 6–48 (bỏ tr. 1–5 bìa/mục lục/tựa 1, tr. 45 đồ hình `附真妄心境圖說`, tr. 48 `跋語` & tr. 49–50 CBETA); có tổ tự thức `[土*此]`, thần chú `S14` không dấu chấm, công án `S09` khuyết dịch. |

*(Ghi chú: Nhớ bổ sung link URL nguồn tải CBETA / bản dịch PDF nếu giảng viên yêu cầu trường `Link nguồn` trong bảng kiểm kê.)*

---

## 3. Quy trình Xử lý 6 Bước & Công cụ (`src/01` → `src/06`)

1. **Bước 1 — Trích xuất Raw Text (`src/01_extract_raw.py`):**
   - Dùng `PyMuPDF (fitz)` đọc trực tiếp text layer theo từng trang, gắn banner `=== TRANG X ===` để truy vết.
   - Bổ sung hàm `scan_zh_truncation_warnings` dùng ngưỡng **Tukey IQR** trên độ rộng `bbox` để phát hiện sớm trang PDF Hán bị mất chữ lề phải (phát hiện `3` dòng cụt ở *Bàng Cư Sĩ*, `0` dòng cụt ở *Bảo Vương*).
2. **Bước 2 — Giải mã & Làm sạch (`src/02_decode_and_clean.py`):**
   - Chuẩn hóa toàn bộ sang **Unicode NFC**, xóa ký tự điều khiển (`\x00`), cắt phần đơn phương (bìa, mục lục, `LỜI BÀN`, phụ lục ngoài phạm vi, đồ hình không dịch, trang cuối CBETA).
   - Xử lý đặc thù theo sách: giải mã **VNI-Windows** (*Bách Trượng* Q5), sửa **CMap** (*Bách Trượng* Q6), sửa nhãn `Dịch : <số>` và khử tiêu đề lặp (*Bàng Cư Sĩ*), xóa đúng `25` chú thích `(1)`..`(24)`/`(8a)` mà giữ nguyên `(100.000)` / `(200.000)` / `(300.000)` (*Bảo Vương*).
3. **Bước 3 — Bóc tách & Khóa Anchor (`src/03_parse_sections.py`):**
   - Khóa cứng `1–1` theo danh sách Section Anchor cho từng bộ sách (*Bách Trượng*: `47` blocks; *Bàng Cư Sĩ*: `205` blocks gồm `178` thơ + `27` đối thoại; *Bảo Vương*: `30` blocks tách tinh tại `bv_s09a/b`, `bv_s14a/b_mantra/c`, `bv_s24a/b_gatha/c`).
   - Tự động kiểm toán **độ phủ chữ Hán thân bài** (`98.87%` đối thoại *Bàng Cư Sĩ*; `100.0%` thân bài *Bảo Vương*) và **kiểm định tỷ lệ từ Việt / chữ Hán bằng Tukey IQR** để khoanh vùng đúng các đoạn lược dịch / bất đối xứng.
4. **Bước 4 — Tách câu Chuẩn hóa (`src/04_segment_sentences.py`):**
   - Tách câu Hán/Việt bảo toàn ngoặc trích dẫn (`「」』”’`), ngoặc chú thích nội dòng `(...)`, dấu lửng `v.v...`, tổ tự thức CBETA `[...]`, dòng dẫn kết thúc bằng `:`/`：`.
   - Xử lý riêng theo thể loại: tách thơ theo dòng (`poem`), tách thần chú `bv_s14b_mantra` (`2-2` tại `唵`/`Án!`), tách kệ `bv_s24b_gatha` (`16-16`), mở rộng các vế liệt kê dài ở `bv_s19` để không vượt cửa sổ `--max_align 8`.
5. **Bước 5 — Dóng hàng & Hậu xử lý (`src/aligners/`):**
   - **Văn xuôi / Đối thoại:** Chạy **BertAlign (LaBSE)** trên GPU (Colab/Kaggle) với `max_align=8`, `is_split=True`. Với *Bàng Cư Sĩ* (Luồng B) và *Bảo Vương*, **tắt `--merge-empty`** để các câu khuyết dịch/cụt nguồn rơi ra `unmatched_audit.json` thay vì bị gộp ép sai nghĩa; sau đó chạy `postprocess_bangcusi.py` / `postprocess_baovuong.py` để tinh chỉnh ranh giới và xuất log `postprocess_audit.json`.
   - **Thơ kệ (*Bàng Cư Sĩ* Luồng A):** Kết hợp ghép thẳng `1-1` (`173` bài khớp dòng) và **DP-LexBridge** cầu Phiên âm (`5` bài lệch dòng) → `1,728` cặp sạch.
6. **Bước 6 — Đóng gói & Tự kiểm tra (`src/06_export_deliverables.py`):**
   - Xuất đúng cấu trúc `01_nguon/`, `02_ocr_tho/`, `03_text_sach/`, `04_dong_hang/<MA_TAC_PHAM>_parallel.{tsv,xlsx}` (sheet `DONG_HANG`, 2 cột `Hán` và `Việt`), kèm `REPORT.md`.
   - Chạy kiểm định tự động `validate_deliverables`: đối khớp 100% từng dòng giữa `.tsv` và `.xlsx`, kiểm tra không ô trống, không `\t`/`\n`, không gộp ô, không công thức Excel.

---

## 4. Đề xuất Phương pháp & Kết quả Benchmark (`Guideline.pdf` Mục 9)

Phần này trả lời đầy đủ **5 ý bắt buộc** khi đề xuất thuật toán dóng hàng tự động/lai:

1. **Lý do lựa chọn:**
   - Bản dịch Hán–Việt cổ văn có độ chênh tỷ lệ gộp câu rất lớn (`1-1`, `2-1`, `3-1` đến `7-1`) và thường diễn giải ý chứ không dịch từng chữ.
   - Thực nghiệm đối chứng định lượng trên tập chuẩn `benchmark/gold_set.json` (`6` block phân tầng của *Bách Trượng*: `2` block Dev = `13` cặp, `4` block Blind Test = `61` cặp, Tổng = `74` cặp; xem `benchmark/results.md`) cho thấy **BertAlign (LaBSE)** vượt trội hoàn toàn cả 2 baseline DP:

   | Phương pháp | Dev F1 | Blind Test P | Blind Test R | Blind Test F1 | All F1 | Đúng/Tổng (All) | Thiếu vế | Thời gian |
   |---|---:|---:|---:|---:|---:|---:|---:|---:|
   | **BertAlign (LaBSE)** | `100.0%` | `72.7%` | `78.7%` | **`75.6%`** | `79.7%` | `61/74` (pred `79`) | `0` | `1.843s` |
   | **DP-LexBridge** | `61.5%` | `30.1%` | `36.1%` | `32.8%` | `37.5%` | `30/74` (pred `86`) | `0` | `0.845s` |
   | **DP-Length** | `30.8%` | `13.7%` | `16.4%` | `14.9%` | `17.5%` | `14/74` (pred `86`) | `0` | `0.028s` |

   - Với **thơ kệ cân dòng** ở *Bàng Cư Sĩ*, dùng **DP-LexBridge** (dựa trên từ điển cầu Phiên âm – Việt) tận dụng triệt để cấu trúc đối xứng câu thơ, đạt độ chính xác cao mà không cần GPU.

2. **Dữ liệu đầu vào và đầu ra:**
   - **Đầu vào:** Danh sách câu sạch theo từng block (`03_sections/*.json` và `04_sentences/sentences_{han,viet}.json`).
   - **Đầu ra:** JSON trung gian (`05_aligned/*.json`), log audit (`unmatched_audit.json`, `postprocess_audit.json`), và cặp song ngữ sạch dạng `.tsv` + `.xlsx` (`04_dong_hang/`) kèm `03_text_sach/{han,viet}.txt`.

3. **Cách kiểm chứng:**
   - Đánh giá **Strict Pair Exact Match (P/R/F1)** trên `gold_set.json` qua `benchmark/evaluate.py`.
   - Kiểm toán phủ `100%` chỉ số câu Bước 4, kiểm tra ngoại lai tỷ lệ độ dài Tukey IQR, audit sự kiện hậu xử lý, kiểm tra định dạng tự động `validate_deliverables`, và chấm mẫu thủ công theo 3 nhãn lỗi (`OMISSION`, `ADDITION`, `MISSING`).

4. **Rủi ro và phương án dự phòng:**
   - *Rủi ro thư viện remote:* `googletrans>=4.0.2` đổi `detect()` sang `async` và `faiss-cpu` thiếu `StandardGpuResources` → đã vá trong `src/aligners/bertalign_runner.py` bằng nhận diện ngôn ngữ cục bộ (`_local_detect_lang`) và fallback `faiss.IndexFlatIP`.
   - *Rủi ro ép gộp câu khuyết dịch khi bật `--merge-empty`:* → Tắt `--merge-empty` với sách có lược dịch/cụt dòng (*Bàng Cư Sĩ*, *Bảo Vương*) để cô lập `1-0`/`0-1` vào `unmatched_audit.json`, sau đó xử lý chính xác bằng script hậu xử lý (`postprocess_bangcusi.py`, `postprocess_baovuong.py`).
   - *Rủi ro lệch quá `--max_align 8` ở đoạn liệt kê dài (`bv_s19`):* → Tách vế con trước ở Bước 4 (`_expand_baovuong_s19_han_lists`).

5. **Khả năng tái lập bởi người khác:**
   - Toàn bộ tham số (`--book`, `--max_align 8`, `--block-type`), quy tắc cắt/lọc, danh sách anchor đều cố định trong mã nguồn và tài liệu hướng dẫn chạy remote `README_BERTALIGN_REMOTE.md`; các bước 1–4 và 6 chạy hoàn toàn trên CPU máy cá nhân chỉ trong vài giây.

---

## 5. Tổng hợp Số liệu Toàn văn của 3 Bộ Sách

### 5.1. Bảng tổng hợp toàn đồ án

| Tác phẩm | Thư mục nộp & Báo cáo con | Số Block | Câu Hán (Bước 4) | Câu Việt (Bước 4) | Cặp hợp lệ (`parallel`) | `MISSING` | `validate_deliverables` |
|---|---|---:|---:|---:|---:|---:|---:|
| *Sắc Tứ Bách Trượng Thanh Quy* (Q5–Q6) | `DELIVERABLES_SUBMISSION/` ([REPORT.md](DELIVERABLES_SUBMISSION/REPORT.md)) | `47` | `2,157` | `1,133` | **`964`** | `0` | `PASS` |
| *Bàng Cư Sĩ Ngữ Lục* (`X69n1336`) | `DELIVERABLES_BANGCUSI/` ([REPORT.md](DELIVERABLES_BANGCUSI/REPORT.md)) | `205` | `2,195` | `2,220` | **`2,123`** | `0` | `PASS` |
| *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (`T47n1974`) | `DELIVERABLES_BAOVUONG/` ([REPORT.md](DELIVERABLES_BAOVUONG/REPORT.md)) | `30` | `1,612` | `1,160` | **`1,032`** | `0` | `PASS` |
| **Tổng cộng** | **3 tác phẩm** | **`282`** | **`5,964`** | **`4,513`** | **`4,119`** | **`0`** | **`PASS`** |

### 5.2. Tóm tắt số liệu chi tiết từng bộ sách (để trích thẳng vào báo cáo)

- **Bộ 1 — *Sắc Tứ Bách Trượng Thanh Quy* (`SACTUBACHTRUONGTHANHQUY_parallel.{tsv,xlsx}`):**
  - Tổng: **`964` cặp** (Quyển 5: `473` cặp; Quyển 6: `491` cặp).
  - Top kiểu ánh xạ: `2-1` (`299` / `31.0%`), `1-1` (`294` / `30.5%`), `3-1` (`134` / `13.9%`), `4-1` (`60` / `6.2%`), `5-1` (`33` / `3.4%`), `1-2` (`30` / `3.1%`).
  - Thời gian BertAlign: `14.7184s` (chạy chế độ `--merge-empty`).

- **Bộ 2 — *Bàng Cư Sĩ Ngữ Lục* (`BANGCUSINGULUC_parallel.{tsv,xlsx}`):**
  - Tổng: **`2,123` cặp** = Luồng A thơ kệ (`178` blocks → `1,728` cặp: `24` cặp Mục 17 + `1,704` cặp 172 Bài Kệ) + Luồng B đối thoại (`27` blocks → `395` cặp sau hậu xử lý từ `400` cặp thô).
  - Top kiểu ánh xạ: `1-1` (`2,015` / `94.9%`), `1-2` (`43` / `2.0%`), `2-1` (`30` / `1.4%`), `2-2` (`18` / `0.8%`).
  - Hậu xử lý (`postprocess_audit.json`): `5` sự kiện chính (`drop_source_truncation`: `2` cặp do cụt chữ PDF Zh; `drop_unmatched_omission`: `1` câu `1-0`; `merge_split_quote_with_next`: `1`; `resplit_12_10_to_two_11`: `1`; `merge_continuation_with_prev`: `1`).
  - Audit chữ Hán thơ Vi vs Zh (`han_diff_warnings.json` trên `178` bài): khớp 100% = `81`, có dị thể = `97`, không tìm thấy = `0`.

- **Bộ 3 — *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (`BAOVUONGTAMMUOI_parallel.{tsv,xlsx}`):**
  - Tổng: **`1,032` cặp** (`28` blocks văn xuôi = `1,014` cặp; `1` block thần chú `bv_s14b_mantra` = `2` cặp; `1` block kệ `bv_s24b_gatha` = `16` cặp).
  - Top kiểu ánh xạ: `1-1` (`588` / `57.0%`), `2-1` (`231` / `22.4%`), `3-1` (`61` / `5.9%`), `1-2` (`52` / `5.0%`), `2-2` (`40` / `3.9%`).
  - Phủ câu Bước 4: `1,160/1,160` câu Việt (`100%`), `1,598/1,612` câu Hán (chỉ loại `14` câu Hán khuyết dịch có đối chứng).
  - Hậu xử lý (`postprocess_audit.json`, `7` sự kiện từ `1,040` cặp thô): `rebalance_boundary_and_absorb_10` (`1` ở `bv_s06`), `trim_untranslated_koan_and_rebalance` (`1` ở `bv_s09a`, loại `10` câu công án khuyết dịch `H[47..56]`), `merge_cross_clause_boundary` (`2` ở `bv_s17` và `bv_s24a`), `trim_untranslated_clause` (`2` ở `bv_s19` và `bv_s25`), `drop_unmatched_omission` (`1` ở `bv_s25`).

---

## 6. Mẫu Ghi chép Kiểm tra Thủ công (Điền dần trước khi xuất PDF)

### 6.1. Đối chiếu tối thiểu 5 trang PDF gốc vs Text sạch (`HUONG_DAN.docx`)

| Bộ sách | Trang PDF đã đối chiếu (ít nhất 5 trang/cuốn) | Kết quả kiểm tra | Ghi chú sửa lỗi (nếu có) |
|---|---|---|---|
| *Bách Trượng* (Q5 & Q6) | `[Điền số trang, vd: Q5 tr. ...; Q6 tr. ...]` | `[Khớp / Lệch]` | |
| *Bàng Cư Sĩ* (Vi & Zh) | `[Điền số trang, vd: Vi tr. ...; Zh tr. ...]` | `[Khớp / Lệch]` | |
| *Bảo Vương* (Vi & Zh) | `[Điền số trang, vd: Vi tr. ...; Zh tr. ...]` | `[Khớp / Lệch]` | |

### 6.2. Chấm mẫu cặp gióng hàng (`Guideline.pdf` Mục 7–8)
- **Công thức:** `Tỷ lệ lỗi = Số cặp lỗi / Số cặp được kiểm tra hợp lệ` (Đạt `<= 30%`; mục tiêu an toàn `<= 20%`).

| Bộ sách | Số cặp kiểm tra mẫu | `OMISSION` | `ADDITION` | `MISSING` | Tổng lỗi | Tỷ lệ lỗi (%) | Ghi chú đã rà sửa toàn file |
|---|---:|---:|---:|---:|---:|---:|---|
| *Bách Trượng* | `[vd: 50]` | `[ ]` | `[ ]` | `0` | `[ ]` | `[ ]%` | |
| *Bàng Cư Sĩ* | `[vd: 50]` | `[ ]` | `[ ]` | `0` | `[ ]` | `[ ]%` | |
| *Bảo Vương* | `[vd: 50]` | `[ ]` | `[ ]` | `0` | `[ ]` | `[ ]%` | |

---

## 7. Cấu trúc Bàn giao Chuẩn (`Guideline.pdf` Mục 2)

Mỗi tác phẩm đã được xuất đầy đủ theo cấu trúc khuyến nghị:

```text
DELIVERABLES_<TAC_PHAM>/
├── 01_nguon/
│   ├── han/
│   └── viet/
├── 02_ocr_tho/
│   ├── han/
│   └── viet/
├── 03_text_sach/
│   ├── han.txt
│   └── viet.txt
├── 04_dong_hang/
│   ├── <MA_TAC_PHAM>_parallel.tsv
│   └── <MA_TAC_PHAM>_parallel.xlsx   (sheet DONG_HANG, 2 cột: Hán | Việt)
└── REPORT.md
```

*(Lưu ý kiểm tra cuối trước khi nén nộp: không để file mật khẩu/cookie/token cá nhân, không dùng tên kiểu `final2`/`final_new`, và đối chiếu yêu cầu đặt tên file `.zip` + `<MSSV...>_report.pdf` theo thông báo mới nhất của giảng viên hướng dẫn.)*
