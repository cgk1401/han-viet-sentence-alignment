# Kế hoạch Viết Báo cáo (Report) & Chuẩn bị Nộp bài Đồ án Dóng hàng Hán – Việt

Tài liệu này tổng hợp toàn bộ yêu cầu từ 4 văn bản trong `00_docs/` (`Guideline.pdf`, `note.txt`, `HUONG_DAN.docx`, `QuyDinhDoAn_Han_QuocNgu.docx`), đối chiếu với mã nguồn (`src/`, `benchmark/`, `run_pipeline.py`) và dữ liệu sản phẩm hiện tại (`DELIVERABLES_SUBMISSION/`, `DELIVERABLES_BANGCUSI/`, `DELIVERABLES_BAOVUONG/`).

---

## 1. Yêu cầu về Report và Submission

### 1.1. Sản phẩm dữ liệu & cấu trúc bàn giao
Theo `00_docs/note.txt` và `00_docs/Guideline.pdf` (Mục 1–3), gói nộp bài `.zip` (mặc định `<MSSV1_MSSV2_...>.zip` theo `QuyDinhDoAn_Han_QuocNgu.docx`) cần gồm:

1. **Thư mục dữ liệu cho từng tác phẩm theo chuẩn `Guideline.pdf`:**
   ```text
   <MA_DE_TAI>_<MA_TAC_PHAM>/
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
   │   └── <MA_TAC_PHAM>_parallel.xlsx
   └── REPORT.md   (báo cáo thống kê & tự kiểm tra của tác phẩm)
   ```
2. **Định dạng bắt buộc của file dóng hàng:**
   - **`.tsv`:** UTF-8, mỗi cặp nằm trên đúng 1 dòng vật lý `<CÂU_HÁN>\t<CÂU_VIỆT>`, không dùng nhiều dấu cách thay tab, không có `\t`/`\n` bên trong vế, không dòng khuyết vế (`MISSING = 0`).
   - **`.xlsx`:** Có sheet tên `DONG_HANG`, hàng 1 là tiêu đề đúng 2 cột `Hán` và `Việt`, không cột STT xen giữa, không gộp ô, không dòng trống, không công thức Excel, nội dung khớp 100% từng dòng với `.tsv`. *(Cả 3 bộ sách đã vượt qua kiểm định tự động `validate_deliverables` → `PASS`.)*
3. **Chỉ tiêu khối lượng (`Guideline.pdf` Mục 1):**
   - Tài liệu PDF Text Layer (trích xuất trực tiếp): tối thiểu **`3,000` cặp hợp lệ / thành viên** (`12,000` cặp nếu nhóm 4 thành viên).
   - Hiện tại 3 tác phẩm trong repo đạt **`4,119` cặp** (vượt chỉ tiêu cho 1 thành viên; nếu nộp theo nhóm nhiều thành viên cần cộng gộp sản lượng chung của cả nhóm).
4. **Tiêu chuẩn kiểm tra chất lượng:**
   - Soi thủ công **tối thiểu 5 trang ngẫu nhiên** giữa PDF gốc và text sạch (`00_docs/HUONG_DAN.docx`).
   - Chấm mẫu cặp dóng hàng theo 7 tiêu chí cặp đúng và 3 nhãn lỗi `OMISSION`, `ADDITION`, `MISSING` (`00_docs/Guideline.pdf` Mục 6–8):
     $$\text{Tỷ lệ lỗi} = \frac{\text{Số cặp lỗi}}{\text{Số cặp được kiểm tra hợp lệ}} \le 30\% \quad (\text{mục tiêu nội bộ} \le 20\%)$$
   - Mọi lỗi phát hiện trong mẫu phải được sửa và rà soát các lỗi tương tự trên toàn file trước khi chốt số liệu.
5. **Quy định đặt tên & an toàn dữ liệu:**
   - Không đặt tên kiểu `final`, `final2`, `final_new` cho các file bàn giao.
   - Không để mật khẩu, cookie, API key hoặc dữ liệu tài khoản trong thư mục nộp bài.

### 1.2. Yêu cầu về File Báo cáo (PDF) và Mã nguồn (`source.zip`)
- **File báo cáo PDF (`<MSSV1_...>_report.pdf`):**
  - Ghi đầy đủ **Họ tên, MSSV, Email sinh viên** của từng thành viên (và mã đề tài/tác phẩm).
  - Bám sát **6 chương** theo `00_docs/note.txt`, tích hợp **Bảng kiểm kê nguồn 8 trường** (`Guideline.pdf` Bước 2) và **5 ý bắt buộc khi đề xuất phương pháp** (`Guideline.pdf` Mục 9: Lý do lựa chọn, Đầu vào/Đầu ra, Cách kiểm chứng, Rủi ro & dự phòng, Khả năng tái lập).
  - **Phụ lục ảnh minh chứng (`QuyDinhDoAn_Han_QuocNgu.docx`):** ảnh chụp mở file `.xlsx` (không lỗi font Hán–Việt, đúng sheet `DONG_HANG`) và ảnh chụp mở file `.tsv` (đúng 2 cột, không lệch cột).
- **Mã nguồn (`source.zip`):**
  - Bắt buộc có **`README.md`** (mô tả dự án, môi trường chạy: Python `3.14.7`, OS, RAM, GPU Colab T4, và danh sách **dependencies đã cố định phiên bản**).
  - Bắt buộc có **`USER_GUIDE.md`** (hướng dẫn chi tiết cách cài đặt và chạy lại từ đầu đến cuối trên máy mới với dữ liệu đã nộp).

> **Lưu ý giải trình phạm vi giữa 2 tài liệu quy định:** `00_docs/QuyDinhDoAn_Han_QuocNgu.docx` có thêm quy cách riêng cho sách scan OCR dùng PPOCRLabel (`.csv` 3 cột `img_id, sentence_id, ChuQN_txt`, ảnh chụp PPOCRLabel, độ tương đồng dịch âm `>= 95%`), trong khi `00_docs/note.txt` xác nhận nộp theo cấu trúc `Guideline.pdf`. Vì cả 3 tác phẩm trong repo đều là **PDF Text Layer** dịch nghĩa (không phải PDF scan OCR), cần giải trình rõ ở Chương 2 việc áp dụng nhánh trích xuất trực tiếp theo `Guideline.pdf` + `HUONG_DAN.docx` (Hướng A).

---

## 2. Đề xuất Cấu trúc Report & Nội dung từng phần

### Trang bìa & Thông tin nhóm
- Tên đồ án, môn học, giảng viên hướng dẫn.
- Bảng thông tin thành viên: Họ tên, MSSV, Email sinh viên, phân công công việc (nếu làm theo nhóm).
- Tóm tắt điều hành (Executive Summary): 1 đoạn ngắn nêu tổng kết **`4,119` cặp song ngữ Hán–Việt sạch (`0` cặp `MISSING`, `100%` PASS kiểm định định dạng)** trên **3 tác phẩm Phật điển** (`6` file PDF, `650` trang).

### Chương 1. Giới thiệu
- **1.1. Mục tiêu của đồ án:** Xây dựng tập dữ liệu song ngữ Hán–Việt cấp câu/đoạn chất lượng cao cùng quy trình (pipeline) xử lý tự động, có khả năng tái lập và kiểm toán minh bạch.
- **1.2. Bài toán được giao & Thách thức đặc thù:**
  - Chênh lệch câu chữ cổ văn Hán súc tích vs tiếng Việt diễn giải (ánh xạ nhiều-một `2-1`, `3-1` đến `7-1`).
  - Lỗi bảng mã cũ (`VNI-Windows` ở *Bách Trượng* Q5; lỗi `CMap` hoán đổi ký tự ở Q6).
  - Bất đối xứng nguồn–đích: phần đơn phương (`LỜI BÀN`, phụ lục, đồ hình không dịch), đảo thứ tự mục (*Bàng Cư Sĩ*), mất chữ lề phải trong PDF gốc (*Bàng Cư Sĩ* Zh), lược dịch đoạn công án (*Bảo Vương* `S09`).
- **1.3. Phạm vi dữ liệu & Kết quả mong đợi:** 3 tác phẩm (*Sắc Tứ Bách Trượng Thanh Quy* Q5–Q6, *Bàng Cư Sĩ Ngữ Lục* `X69n1336`, *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* `T47n1974`), chuẩn đầu ra `.tsv`/`.xlsx` khớp 100%, `MISSING = 0`, tỷ lệ lỗi `<= 20%`.

### Chương 2. Dữ liệu và Công cụ sử dụng
- **2.1. Kiểm kê nguồn dữ liệu đầu vào:** Trình bày **Bảng kiểm kê 8 trường** (`Guideline.pdf` Bước 2): Tên tài liệu, Ngôn ngữ, Link nguồn CBETA/ebook, Tên tệp, Số trang, Định dạng (PDF Text Layer & bảng mã), Phạm vi giữ/bỏ, Ghi chú kỹ thuật.
- **2.2. Đặc điểm bố cục 3 bộ sách:**
  - *Sắc Tứ Bách Trượng Thanh Quy* (Q5–Q6): Song ngữ xen kẽ 3 luồng `Hán – Phiên âm – Việt` chung file PDF, có `76` mốc CBETA `[xxxxa00]`.
  - *Bàng Cư Sĩ Ngữ Lục*: 2 file rời; file Vi tích hợp sẵn Hán–Phiên âm–Dịch cho `172` bài kệ + thơ Mục 17, còn phần đối thoại (`卷上`) thuần Việt và bị đảo thứ tự mục + cụt chữ trên file Zh.
  - *Bảo Vương Tam Muội Niệm Phật Trực Chỉ*: 2 file rời thuần Hán và thuần Việt, `25` mục khớp tuyến tính, có nhiều phần đơn phương đầu/cuối, `25` chỉ mục chú thích `(1)`..`(24)`/`(8a)`, tổ tự thức `[土*此]`, thần chú `S14`, kệ `S24`, công án khuyết dịch `S09`.
- **2.3. Công cụ, Thư viện, Mô hình & Môi trường thực thi:**
  - Môi trường cục bộ (CPU, Python `3.14.7`, Windows): `PyMuPDF (fitz)` trích xuất text & tọa độ `bbox`, bộ xuất/kiểm định `.xlsx` OpenXML thuần Python, `unicodedata`, `difflib`, `re`.
  - Môi trường remote GPU (Google Colab / Marimo T4): `BertAlign` (`bfsujason/bertalign`), `sentence-transformers/LaBSE` (`768` chiều), `PyTorch`, `faiss-cpu` (`IndexFlatIP`), `numba`.

### Chương 3. Quy trình thực hiện & Đề xuất phương pháp
- **3.1. Tổng quan kiến trúc Pipeline 6 bước đa sách (`--book {bachtruong, bangcusi, baovuong}`):** Sơ đồ luồng xử lý đầu cuối từ `01_raw_pdf/` → `DELIVERABLES_*/`.
- **3.2. Chi tiết các bước tiền xử lý (Bước 1 → Bước 4):**
  - **Bước 1 (`src/01_extract_raw.py`):** Đọc text layer bằng `PyMuPDF`, chèn banner `=== TRANG X ===` để truy vết; quét cảnh báo dòng cụt trên PDF Hán bằng ngưỡng ngoại lai **Tukey IQR trên độ rộng `bbox`** (`scan_zh_truncation_warnings`).
  - **Bước 2 (`src/02_decode_and_clean.py`):** Giải mã `VNI-Windows → Unicode NFC` (`vni_converter.py`), sửa CMap Q6 bằng từ điển đơn nghĩa + 18 luật ngữ cảnh (`q6_font_corrector.py`), cắt khối đơn phương, khử tiêu đề lặp đôi, xóa chọn lọc 25 chú thích `(1)`..`(24)`/`(8a)` mà giữ nguyên `(100.000)`..`(300.000)`.
  - **Bước 3 (`src/03_parse_sections.py`):** Khóa cứng Anchor `1–1` cho từng sách (*Bách Trượng*: `47` blocks gom `76` mốc CBETA; *Bàng Cư Sĩ*: `205` blocks tách 2 luồng Thơ/Đối thoại; *Bảo Vương*: `30` blocks tách tinh `S09a/b`, `S14a/b/c`, `S24a/b/c`); kiểm toán độ phủ chữ Hán và ngoại lai tỷ lệ từ Việt/chữ Hán bằng Tukey IQR.
  - **Bước 4 (`src/04_segment_sentences.py`):** Tách câu nhận thức cấu trúc theo `block_type` (`prose`, `dialogue`, `poem`, `mantra`, `gatha`), bảo vệ ngoặc `(...)`, nuốt dấu đóng ngoặc `」』”’`, giữ viết tắt `v.v.`/số thứ tự/tổ tự thức `[土*此]`, tách thần chú `S14` (`2-2`), kệ `S24` (`16-16`), mở rộng danh sách dài `S19`.
- **3.3. Đề xuất phương pháp dóng hàng lai (Bước 5) — Đáp ứng đủ 5 ý Mục 9 `Guideline.pdf`:**
  1. *Lý do lựa chọn:* Dựa trên benchmark đối chứng 3 thuật toán (`DP-Length`, `DP-LexBridge`, `BertAlign LaBSE`) trên tập chuẩn `gold_set.json`; áp dụng chiến lược **Hybrid** (`BertAlign` cho văn xuôi/đối thoại; ghép thẳng `1-1` + `DP-LexBridge` cho thơ kệ cân dòng).
  2. *Dữ liệu đầu vào và đầu ra:* Input (`03_sections/*.json`, `04_sentences/sentences_{han,viet}.json`) → Output (`05_aligned/*.json`, `unmatched_audit.json`, `postprocess_audit.json`, `04_dong_hang/*.{tsv,xlsx}`).
  3. *Cơ chế hậu xử lý có kiểm toán (`postprocess_bangcusi.py`, `postprocess_baovuong.py`):* Tắt `--merge-empty` với sách có cụt chữ/lược dịch để cô lập `1-0`/`0-1` vào `unmatched_audit.json`, sau đó xử lý theo luật và ghi nhật ký `postprocess_audit.json`.
  4. *Cách kiểm chứng:* Benchmark Strict Pair Exact Match (P/R/F1), kiểm toán độ phủ 100%, kiểm định định dạng tự động `validate_deliverables`, soi >= 5 trang PDF gốc, chấm mẫu lỗi thủ công `OMISSION`/`ADDITION`/`MISSING`.
  5. *Rủi ro, phương án dự phòng & Khả năng tái lập:* Vá `googletrans` async (`_local_detect_lang`), vá `faiss.StandardGpuResources` (`IndexFlatIP`), chia sub-anchor cho đoạn khuyết dịch/quá cửa sổ `max_align=8`, cố định tham số và hướng dẫn tái lập trọn vẹn trên CPU/GPU.
- **3.4. Đóng gói & Kiểm định định dạng tự động (Bước 6 — `src/06_export_deliverables.py`):** Tạo `.tsv`, `.xlsx` (OpenXML thuần Python), `03_text_sach/`, `REPORT.md` và xác thực 100% qua `validate_deliverables`.

### Chương 4. Kết quả đạt được
- **4.1. Thống kê tổng hợp toàn đồ án** (3 tác phẩm, `282` blocks, `5,964` câu Hán, `4,513` câu Việt → **`4,119` cặp hợp lệ**, `0` `MISSING`).
- **4.2. Chi tiết sản lượng & phân bố kiểu ánh xạ (`1-1`, `2-1`, `3-1`, `1-2`, `n-m`) theo từng tác phẩm.**
- **4.3. Sản phẩm bàn giao đã tạo** (`DELIVERABLES_SUBMISSION/`, `DELIVERABLES_BANGCUSI/`, `DELIVERABLES_BAOVUONG/` và mã nguồn).
- **4.4. Ví dụ minh họa kết quả dóng hàng** (mỗi bộ sách chọn 3–4 cặp tiêu biểu: `1-1`, `n-1`, `1-n`, thơ kệ, thần chú/kệ hồi hướng).

### Chương 5. Đánh giá và Thảo luận
- **5.1. Kết quả Benchmark chọn phương pháp (`benchmark/gold_set.json`):** Phân tích bảng đối chứng `DP-Length` vs `DP-LexBridge` vs `BertAlign (LaBSE)` trên Dev & Blind Test; giải thích khoảng cách `+42.8%` F1 và phân tích 18 cặp lệch ranh giới còn lại của BertAlign.
- **5.2. Kết quả kiểm toán tự động & hậu xử lý:**
  - `validate_deliverables`: `PASS` 3/3 bộ sách.
  - Quét cụt dòng Tukey IQR (`3` dòng ở *Bàng Cư Sĩ*, `0` dòng ở *Bảo Vương*).
  - Đối chiếu dị thể chữ Hán thơ Vi vs Zh (`81` khớp 100%, `97` dị thể, `0` không tìm thấy).
  - Kiểm toán tỷ lệ V/H & hậu xử lý (`6` sự kiện ở *Bàng Cư Sĩ*; `7` sự kiện loại `14` câu Hán khuyết dịch ở *Bảo Vương*).
- **5.3. Kết quả kiểm tra thủ công:**
  - Bảng đối chiếu >= 5 trang ngẫu nhiên PDF gốc vs `03_text_sach/` cho từng bộ sách.
  - Bảng chấm mẫu ngẫu nhiên theo 3 nhãn `OMISSION` / `ADDITION` / `MISSING` và tỷ lệ lỗi cuối cùng.
- **5.4. Các vấn đề gặp phải & Phân tích nguyên nhân:** Tổng hợp 6 vấn đề kỹ thuật lớn (tách chữ của `pypdf` vs `PyMuPDF`, bảng mã VNI & CMap Q6, mất chữ lề phải PDF Zh, đảo thứ tự 53 lần ở 172 bài kệ, in nhầm số mục `22.` & lược dịch công án `S09`, xung đột thư viện `googletrans`/`faiss`).

### Chương 6. Kết luận và Hướng phát triển
- **6.1. Những nội dung đã hoàn thành:** Vượt chỉ tiêu sản lượng, xây dựng pipeline đa sách tự động, benchmark khách quan, hệ thống kiểm toán đa tầng và đóng gói đạt chuẩn 100%.
- **6.2. Những hạn chế còn tồn tại:** Một số luật anchor và hậu xử lý Tầng 1 mang tính đặc thù theo từng bộ sách; Bước 5 văn xuôi cần GPU để đạt tốc độ cao; `run_pipeline.py` hiện mới chạy mặc định cho *Bách Trượng*; chưa chạy tầng quét Semantic QA độc lập bằng model khác họ (`BAAI/bge-m3`).
- **6.3. Hướng phát triển:** Tích hợp Semantic QA Scanner độc lập (`bge-m3`) để chấm điểm tự động toàn văn; xây dựng công cụ web hiệu đính nhẹ cho chuyên gia Hán–Nôm; mở rộng pipeline hỗ trợ tài liệu PDF scan OCR (PaddleOCR-VL / Qwen-VL).

### Tài liệu tham khảo & Phụ lục
- **Tài liệu tham khảo:** Bertalign (Liu & Zhu, 2022), LaBSE (Feng et al., 2022), CBETA (`X69n1336`, `T47n1974`), PyMuPDF.
- **Phụ lục A:** Ảnh chụp minh chứng mở file `.xlsx` (sheet `DONG_HANG`) và `.tsv` cho các bộ sách.
- **Phụ lục B:** Chi tiết bảng ánh xạ Anchor / Danh sách cặp lệch benchmark / Trích xuất `postprocess_audit.json`.

---

## 3. Thuật toán, Bảng biểu, Hình ảnh & Kết quả Thực nghiệm cần đưa vào Report

### 3.1. Các thuật toán & kỹ thuật cốt lõi trong mã nguồn

| # | Thuật toán / Kỹ thuật | File trong repo | Nội dung cốt lõi cần trình bày |
|---|---|---|---|
| 1 | **Phát hiện cụt dòng bằng Tukey IQR trên `bbox`** | `src/01_extract_raw.py` | Tính độ rộng dòng $w = x_1 - x_0$, ngưỡng $\theta = Q_1 - 1.5 \times \text{IQR}$; lọc tiêu đề & dấu kết câu, bắt đúng `3` dòng cụt ở *Bàng Cư Sĩ* (`< 228.0 pt`) và `0` báo động giả ở *Bảo Vương* (`< 322.65 pt`). |
| 2 | **Giải mã VNI-Windows & Sửa CMap theo ngữ cảnh** | `src/utils/vni_converter.py`, `src/utils/q6_font_corrector.py` | Ghép tổ hợp dấu VNI → Unicode NFC (vá lỗi trật tự gõ gốc); sửa CMap Q6 2 tầng (từ điển đơn nghĩa `ó→ĩ`, `ô→ơ`, `ò→ị`, `oa→ô` + 18 luật ngữ cảnh cho từ đồng dạng như `hồ/hòa`, `tồn/toàn`, `ngồi/ngoài`). |
| 3 | **Khóa Anchor 1–1 & Kiểm toán ngoại lai tỷ lệ `V/H`** | `src/03_parse_sections.py` | Gom sub-anchor CBETA, bảng ánh xạ Thiền sư triệt tiêu đảo mục, kiểm toán độ phủ CJK và phát hiện đoạn lược dịch qua Tukey IQR tỷ lệ từ Việt/chữ Hán (`bv_s09a = 0.825`, `bv_s23 = 1.265`). |
| 4 | **Tách câu nhận thức cấu trúc & thể loại** | `src/04_segment_sentences.py` | State-machine theo độ sâu ngoặc `paren_depth`, nuốt dấu đóng ngoặc `」』”’`, bảo vệ `v.v.`/số thứ tự/tổ tự thức `[土*此]`, tách riêng theo `prose`/`dialogue`/`poem`/`mantra`/`gatha`. |
| 5 | **Baseline 1 — `DP-Length`** | `src/aligners/dp_length.py`, `src/aligners/common.py` | Quy hoạch động 2D trên $(M+1)\times(N+1)$ với 15 bước chuyển (`1-1` đến `8-1`, `1-4`): $\text{cost} = \left\|\ln\frac{r}{1.85}\right\| + 2\|\text{rel}_H - \text{rel}_V\| + \text{penalty}$. |
| 6 | **Baseline 2 & Thơ kệ — `DP-LexBridge`** | `src/aligners/dp_lex_bridge.py` | Mở rộng DP bằng cầu nối Phiên âm Hán–Việt (1-gram/2-gram overlap, từ điển lõi Hán–Việt, khớp số đếm, khớp ngoặc `(...)`, `echo_bonus` cho điệp ngữ thơ qua `SequenceMatcher`); xử lý `5` bài thơ lệch dòng ở *Bàng Cư Sĩ*. |
| 7 | **Thuật toán chính — `BertAlign (LaBSE)` + Vá tương thích** | `src/aligners/bertalign_runner.py` | Two-step DP + embedding đa ngữ `LaBSE` (`max_align=8`, `top_k=3`, `win=5`, `skip=-0.1`, `is_split=True`), thay `detect_lang` cục bộ & `faiss.IndexFlatIP`, hỗ trợ tắt `--merge-empty` để cô lập `1-0`/`0-1` vào `unmatched_audit.json`. |
| 8 | **Hậu xử lý có kiểm toán 2 tầng** | `src/aligners/postprocess_bangcusi.py`, `src/aligners/postprocess_baovuong.py` | Loại cặp dính vết cụt dòng (`truncation_seams`), vá ngoặc `「」` chẻ đôi, tách lại `(1-2)+(1-0) → 2×(1-1)`, tái cân bằng tỷ lệ với hàng xóm quanh trung vị, loại đoạn khuyết dịch và xuất `postprocess_audit.json`. |

### 3.2. Các bảng biểu & số liệu thực nghiệm đã xác thực

1. **Bảng 1 — Bảng kiểm kê nguồn dữ liệu (`6` file PDF, `650` trang):** Trích từ Mục 2 của `notes_BaoCaoTongHop.md` (bổ sung cột `Link nguồn` nếu có).
2. **Bảng 2 — Kết quả Benchmark đối chứng trên `benchmark/gold_set.json` (`2` block Dev = `13` cặp; `4` block Blind Test = `61` cặp; Tổng = `74` cặp):**

   | Phương pháp | Dev F1 | Blind Test P | Blind Test R | Blind Test F1 | All F1 | Đúng/Tổng (All) | Phủ Hán/Việt | `MISSING` | Thời gian |
   |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
   | **BertAlign (LaBSE)** | `100.0%` | `72.7%` | `78.7%` | **`75.6%`** | **`79.7%`** | `61/74` (pred `79`) | `100%/100%` | `0` | `1.843s` |
   | **DP-LexBridge** | `61.5%` | `30.1%` | `36.1%` | `32.8%` | `37.5%` | `30/74` (pred `86`) | `100%/100%` | `0` | `0.845s` |
   | **DP-Length** | `30.8%` | `13.7%` | `16.4%` | `14.9%` | `17.5%` | `14/74` (pred `86`) | `100%/100%` | `0` | `0.028s` |

3. **Bảng 3 — Tổng hợp sản lượng & phân bố kiểu ánh xạ của 3 bộ sách:**

   | Tác phẩm | Số Block | Câu Hán (`han.txt`) | Câu Việt (`viet.txt`) | Cặp hợp lệ (`parallel`) | Kiểu ánh xạ nổi bật | `MISSING` | `validate` |
   |---|---:|---:|---:|---:|---|---:|---:|
   | *Sắc Tứ Bách Trượng Thanh Quy* (Q5–Q6) | `47` | `2,157` | `1,133` | **`964`** (`473` Q5 + `491` Q6) | `2-1` (31.0%), `1-1` (30.5%), `3-1` (13.9%) | `0` | `PASS` |
   | *Bàng Cư Sĩ Ngữ Lục* (`X69n1336`) | `205` (`178` thơ + `27` đối thoại) | `2,195` | `2,220` | **`2,123`** (`1,728` Luồng A + `395` Luồng B) | `1-1` (94.9%), `1-2` (2.0%), `2-1` (1.4%) | `0` | `PASS` |
   | *Bảo Vương Tam Muội* (`T47n1974`) | `30` (`28` văn xuôi + `1` chú + `1` kệ) | `1,612` | `1,160` | **`1,032`** (`1,014` + `2` + `16`) | `1-1` (57.0%), `2-1` (22.4%), `3-1` (5.9%) | `0` | `PASS` |
   | **Tổng cộng** | **`282`** | **`5,964`** | **`4,513`** | **`4,119`** | — | **`0`** | **`PASS`** |

4. **Bảng 4 — Tổng hợp kiểm toán tự động & hậu xử lý:**
   - Quét cụt dòng Tukey IQR: *Bàng Cư Sĩ* (`Q1=300.0`, `IQR=48.0`, ngưỡng `228.0 pt` → `3` dòng cụt); *Bảo Vương* (`Q1=430.2`, `IQR=5.0`, ngưỡng `322.65 pt` → `0` dòng cụt).
   - Độ phủ thân bài CJK: *Bàng Cư Sĩ* đối thoại `98.87%` (`4,557/4,609`); *Bảo Vương* thân bài `100.0%` (`36,160/36,160`).
   - Sự kiện hậu xử lý: *Bàng Cư Sĩ* (`400 → 395` cặp, `6` sự kiện từ `postprocess_audit.json`); *Bảo Vương* (`1,040 → 1,032` cặp, `7` sự kiện, phủ `1,160/1,160` câu Việt và `1,598 + 14 = 1,612/1,612` câu Hán).
5. **Bảng 5 — Ví dụ minh họa cặp dóng hàng tiêu biểu** (trích từ mục 5 của 3 file `DELIVERABLES_*/REPORT.md`).
6. **Bảng 6 & Bảng 7 — Kết quả kiểm tra thủ công:** Đối chiếu >= 5 trang PDF gốc/cuốn và chấm mẫu `OMISSION`/`ADDITION`/`MISSING` (điền số liệu thực tế sau khi kiểm tra).

### 3.3. Danh mục Hình ảnh & Biểu đồ cần tạo cho Report
1. **Hình 1 — Sơ đồ kiến trúc Pipeline 6 bước đa sách:** Từ 3 nhóm PDF nguồn → Bước 1–4 → rẽ nhánh Bước 5 (`DP-LexBridge` cho thơ kệ / `BertAlign LaBSE` + `Postprocess` cho văn xuôi & đối thoại) → Bước 6 xuất `.tsv`/`.xlsx` + `validate_deliverables`.
2. **Hình 2 — Biểu đồ cột nhóm so sánh Benchmark:** So sánh `Dev F1`, `Blind Test P`, `Blind Test R`, `Blind Test F1`, `All F1` giữa `DP-Length`, `DP-LexBridge` và `BertAlign (LaBSE)`.
3. **Hình 3 — Biểu đồ phân bố kiểu ánh xạ (`1-1`, `2-1`, `3-1`, `1-2`, `2-2`, khác) của 3 bộ sách:** Minh họa rõ đặc thù thể loại giữa cổ văn súc tích (*Bách Trượng*), thơ kệ đối xứng (*Bàng Cư Sĩ*) và luận thuyết (*Bảo Vương*).
4. **Hình 4 — Biểu đồ kiểm toán Tukey IQR:**
   - (a) Độ rộng `bbox` dòng Hán ở *Bàng Cư Sĩ* (nổi bật 3 điểm ngoại lai `< 228 pt`).
   - (b) Tỷ lệ từ Việt / chữ Hán của 30 blocks *Bảo Vương* (nổi bật ngoại lai `bv_s09a = 0.825` và `bv_s23 = 1.265`).
5. **Hình 5 — Minh họa Before/After làm sạch:** Mẫu văn bản VNI-Windows (Q5) / lỗi CMap (Q6) trước và sau Bước 2, hoặc dẫn chứng dòng cụt trang 1/5 `Zh - X1336.pdf` đối chiếu bản dịch Việt.
6. **Hình 6 (Phụ lục bắt buộc theo `QuyDinhDoAn_Han_QuocNgu.docx`) — Ảnh chụp minh chứng bàn giao:**
   - Ảnh chụp mở `*_parallel.xlsx` trong Excel/LibreOffice (rõ sheet `DONG_HANG`, 2 cột `Hán` | `Việt`, không lỗi font CJK/Việt).
   - Ảnh chụp mở `*_parallel.tsv` trong VS Code / Notepad++ (bật hiển thị tab `→`, rõ 2 cột không lệch).

---

## 4. Checklist Công việc & Tài liệu cần chuẩn bị trước khi Nộp bài

### Nhóm A — Kiểm tra thủ công & hoàn thiện số liệu bắt buộc
- [ ] Điền đầy đủ thông tin thành viên vào báo cáo: **Họ tên, MSSV, Email sinh viên**, mã đề tài/tác phẩm, link nguồn CBETA/PDF (nếu có).
- [ ] **Soi tối thiểu 5 trang ngẫu nhiên/cuốn** giữa PDF gốc (`01_raw_pdf/`) và text sạch (`03_text_sach/`) cho cả 3 bộ sách; thay thế placeholder `_[Ghi rõ 5 số trang...]_` trong `DELIVERABLES_SUBMISSION/REPORT.md` (mục `4.2`).
- [ ] **Chấm mẫu ngẫu nhiên các cặp dóng hàng** (khuyến nghị `50–100` cặp/cuốn) theo 3 nhãn `OMISSION` / `ADDITION` / `MISSING`, tính tỷ lệ lỗi (`<= 20%`, ngưỡng đạt `<= 30%`). Nếu gặp lỗi thật trong mẫu, sửa & rà soát lỗi tương tự trên toàn file rồi chạy lại Bước 6 (`validate_deliverables`).
- [ ] Cập nhật kết quả soi 5 trang & chấm mẫu vào mục `4.2` của cả 3 file `DELIVERABLES_SUBMISSION/REPORT.md`, `DELIVERABLES_BANGCUSI/REPORT.md`, `DELIVERABLES_BAOVUONG/REPORT.md`.
- [ ] Đồng bộ dòng 24 của `DELIVERABLES_BANGCUSI/REPORT.md` (hiện đang ghi cũ `3,087` cặp của 2 tác phẩm) lên tổng **`4,119` cặp** của 3 tác phẩm.

### Nhóm B — Hoàn thiện mã nguồn & tài liệu kỹ thuật (`source.zip`)
- [ ] Hoàn thiện `README.md` (hiện mới có 1 dòng `# han-viet-sentence-alignment`): mô tả dự án, cấu trúc thư mục, kết quả 3 bộ sách, môi trường thực thi (Python `3.14.7`, Windows CPU & Colab GPU T4), danh sách **pinned dependencies**.
- [ ] Tạo `requirements.txt` (cố định phiên bản thư viện local & remote) và `USER_GUIDE.md` (hướng dẫn cài đặt & chạy từ đầu đến cuối trên máy mới cho cả 3 `--book {bachtruong, bangcusi, baovuong}`, tích hợp nội dung `README_BERTALIGN_REMOTE.md`).
- [ ] Rà soát `run_pipeline.py` (bổ sung hỗ trợ `--book` hoặc ghi chú rõ trong `USER_GUIDE.md` rằng `run_pipeline.py` chạy mặc định cho `bachtruong`, còn chạy đa sách dùng từng script `src/01`–`src/06` kèm `--book`).
- [ ] Dọn dẹp file nháp / file lạc vị trí trước khi đóng gói `source.zip`:
  - Loại bỏ `t.txt` (nháp báo cáo tiến độ).
  - Xóa file thừa `data_processed/04_sentences/bertalign_full.json` (bản chính ở `data_processed/05_aligned/bertalign_full.json`).
  - Không đưa `.git/`, `__pycache__/`, file cache, hay ghi chú nháp cá nhân không cần thiết vào gói nộp.

### Nhóm C — Tạo hình ảnh, viết & xuất Báo cáo PDF
- [ ] Vẽ các biểu đồ thực nghiệm từ số liệu trong repo (Benchmark F1, phân bố kiểu ánh xạ 3 sách, kiểm toán Tukey IQR, sơ đồ pipeline 6 bước).
- [ ] Chụp ảnh màn hình minh chứng Phụ lục cho file `.xlsx` (`DONG_HANG`) và `.tsv` (hiển thị ký tự tab) của các bộ sách.
- [ ] Soạn & xuất báo cáo PDF (`<MSSV1_...>_report.pdf`), kiểm tra kỹ font hiển thị chữ Hán (dùng font hỗ trợ CJK như Noto Serif CJK / MingLiU / HAN NOM để không bị lỗi ô vuông `□`) và lỗi chính tả.

### Nhóm D — Kiểm tra cuối & Đóng gói nộp bài
- [ ] Chuẩn hóa tên thư mục sản phẩm bàn giao theo đúng quy ước `<MA_DE_TAI>_<MA_TAC_PHAM>/` của giảng viên (từ `DELIVERABLES_SUBMISSION/`, `DELIVERABLES_BANGCUSI/`, `DELIVERABLES_BAOVUONG/`).
- [ ] Giải nén thử gói `.zip` cuối cùng sang một thư mục tạm:
  - Mở thử từng file `.xlsx` và `.tsv` kiểm tra hiển thị font, cột, không lỗi cấu trúc.
  - Xác nhận không có tên file kiểu `final`/`final2`/`final_new` trong bộ bàn giao chính thức và không chứa mật khẩu/cookie/token cá nhân.
  - Kiểm tra dung lượng file `.zip` so với giới hạn hệ thống nộp bài (nếu vượt giới hạn thì lưu trữ dữ liệu phụ trợ trên nền tảng đám mây theo hướng dẫn giảng viên).
