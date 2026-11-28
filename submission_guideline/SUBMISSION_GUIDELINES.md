# HƯỚNG DẪN TỔNG HỢP MÃ NGUỒN, KẾT QUẢ & NỘP BÀI NHÓM (4 THÀNH VIÊN)

> **Mục đích tài liệu:** Quy định chuẩn chung cho cả **4 thành viên** trong đồ án **Xây dựng dữ liệu song ngữ Hán – Việt cấp câu/đoạn** nhằm bảo đảm dữ liệu đồng nhất, kết quả thực nghiệm so sánh công bằng, mã nguồn tái lập được và thuận tiện khi ghép vào báo cáo tổng hợp & gói nộp bài cuối cùng.
>
> **Quy ước phân loại yêu cầu trong tài liệu này:**
> - **`[BẮT BUỘC — Đề bài]`**: Yêu cầu trực tiếp từ đề bài và tài liệu hướng dẫn chính thức (`00_docs/Guideline.pdf`, `00_docs/note.txt`, `00_docs/HUONG_DAN.docx`, `00_docs/QuyDinhDoAn_Han_QuocNgu.docx`). **Vi phạm sẽ bị trừ điểm hoặc yêu cầu làm lại.**
> - **`[QUY ĐỊNH NHÓM]`**: Chuẩn thống nhất nội bộ của nhóm 4 thành viên để tổng hợp mã nguồn, số liệu, bảng biểu và viết báo cáo chung không bị lệch định dạng hay thiếu thông tin.

---

## Mục lục

1. [Quy định và yêu cầu chung cho cả 4 thành viên](#1-quy-định-và-yêu-cầu-chung-cho-cả-4-thành-viên)
2. [Danh sách mã nguồn, cấu hình, dependencies và file cần bàn giao](#2-danh-sách-mã-nguồn-cấu-hình-dependencies-và-file-cần-bàn-giao)
3. [Yêu cầu về kết quả thực nghiệm, metrics, bảng biểu, hình ảnh và logs](#3-yêu-cầu-về-kết-quả-thực-nghiệm-metrics-bảng-biểu-hình-ảnh-và-logs)
4. [Nội dung mô tả phương pháp, thuật toán và phân tích kết quả mỗi thành viên cần chuẩn bị](#4-nội-dung-mô-tả-phương-pháp-thuật-toán-và-phân-tích-kết-quả-mỗi-thành-viên-cần-chuẩn-bị)
5. [Quy chuẩn thực nghiệm chung (đảm bảo so sánh công bằng)](#5-quy-chuẩn-thực-nghiệm-chung-đảm-bảo-so-sánh-công-bằng)
6. [Quy định về cấu trúc thư mục, đặt tên file và định dạng dữ liệu](#6-quy-định-về-cấu-trúc-thư-mục-đặt-tên-file-và-định-dạng-dữ-liệu)
7. [Checklist bắt buộc cho từng thành viên trước khi bàn giao](#7-checklist-bắt-buộc-cho-từng-thành-viên-trước-khi-bàn-giao)
8. [Cấu trúc bộ tài liệu nộp bài cuối cùng của cả nhóm](#8-cấu-trúc-bộ-tài-liệu-nộp-bài-cuối-cùng-của-cả-nhóm)

---

## 1. Quy định và yêu cầu chung cho cả 4 thành viên

### 1.1. Yêu cầu bắt buộc theo đề bài `[BẮT BUỘC — Đề bài]`

1. **Định mức khối lượng dữ liệu tối thiểu (`Guideline.pdf` Mục 1):**
   - **Tài liệu PDF scan / ảnh (cần OCR):** tối thiểu **`2,000` cặp hợp lệ / thành viên** (`>= 8,000` cặp cho nhóm 4 người).
   - **Tài liệu PDF Text Layer / Text trích xuất trực tiếp:** tối thiểu **`3,000` cặp hợp lệ / thành viên** (`>= 12,000` cặp cho nhóm 4 người).
   - *(Nếu nhóm có thành viên làm sách OCR và thành viên làm sách Text Layer, mỗi thành viên phải đạt đủ định mức tương ứng với loại tài liệu được giao.)*
2. **Phạm vi xử lý toàn văn (`QuyDinhDoAn_Han_QuocNgu.docx`):**
   - Luôn xử lý toàn bộ phạm vi quyển/chương được giao; phần nào có cả Hán và Việt (kể cả bìa/mục lục nếu thật sự có bản dịch song ngữ) đều phải xác nhận phạm vi trước khi chạy.
   - Ưu tiên **quy trình tự động (pipeline)**, hạn chế làm thủ công ngoại trừ bước hậu kiểm và sửa các lỗi cụ thể đã phát hiện.
3. **Bảo toàn file gốc & truy vết (`Guideline.pdf` Mục 4 — Bước 3):**
   - Giữ nguyên bản PDF/ảnh gốc, **tuyệt đối không sửa đè lên file nguồn**.
   - Lưu tách biệt dữ liệu thô (`02_ocr_tho/`) và văn bản đã làm sạch (`03_text_sach/`) để có thể đối chiếu/truy vết.
4. **Ngưỡng chất lượng nghiệm thu (`Guideline.pdf` Mục 7–8):**
   - **Tỷ lệ lỗi đánh giá mẫu $\le 30\%$** là ngưỡng đạt; **mục tiêu bắt buộc của nhóm là $\le 20\%$** để có biên an toàn.
   - Mọi lỗi cụ thể phát hiện trong quá trình kiểm tra mẫu **bắt buộc phải được sửa** và rà soát các lỗi tương tự trên toàn bộ file trước khi bàn giao.
   - **`MISSING = 0`** trong file thành phẩm (không có dòng khuyết vế Hán hoặc khuyết vế Việt).
5. **Tiêu chuẩn định dạng & đồng nhất `.tsv` / `.xlsx` (`Guideline.pdf` Mục 3):**
   - Bắt buộc nộp đồng thời `.tsv` và `.xlsx`, nội dung **khớp 100% từng dòng**.
   - Không đặt tên kiểu `final`, `final2`, `final_new`.
   - Tuyệt đối **không đưa mật khẩu, cookie, API key, token cá nhân** vào bất kỳ file nào.

### 1.2. Quy định phối hợp nội bộ của nhóm `[QUY ĐỊNH NHÓM]`

1. **Thông tin cá nhân chuẩn hóa:** Mỗi thành viên cung cấp chính xác **Họ và tên đầy đủ, MSSV, Email sinh viên (`@student.hcmus.edu.vn`), Mã đề tài & tên tác phẩm phụ trách**.
2. **Đóng băng phiên bản bàn giao (`v01`, `v02`, hoặc ngày `YYYYMMDD`):** Mọi bản nộp cho người tổng hợp phải ghi rõ phiên bản (ví dụ `20261128_v01`), kèm lịch sử thay đổi nếu có cập nhật lại sau phản hồi.
3. **Kiểm định tự động trước khi gửi:** Trước khi gửi gói bàn giao cho trưởng nhóm/người tổng hợp, mọi thành viên **bắt buộc chạy kiểm định tự động định dạng** (dùng hàm `validate_deliverables` trong `src/06_export_deliverables.py` hoặc script tương đương) và đạt trạng thái `PASS 100%`.
4. **Tính trung thực số liệu:** Mọi số liệu đưa vào báo cáo phải truy xuất được từ file log/script thực tế; tuyệt đối không ước lượng miệng, không chỉnh sửa thủ công file `.xlsx` mà quên đồng bộ lại `.tsv` và ngược lại.

---

## 2. Danh sách mã nguồn, cấu hình, dependencies và file cần bàn giao

Mỗi thành viên nộp **1 gói thư mục riêng** theo mã thành viên (ví dụ `member_<MSSV>_<MA_TAC_PHAM>/`) gồm đầy đủ 4 nhóm tài nguyên sau:

### 2.1. Dữ liệu tác phẩm (`[BẮT BUỘC — Đề bài]`)
- `01_nguon/han/` và `01_nguon/viet/`: File PDF/ảnh gốc nguyên bản (nếu song ngữ chung 1 file PDF, ghi chú rõ trong báo cáo và đặt bản sao tương ứng theo hướng dẫn Bước 2 `Guideline.pdf`).
- `02_ocr_tho/han/` và `02_ocr_tho/viet/`: Văn bản OCR thô hoặc text trích xuất thô theo từng trang (giữ nguyên đánh dấu số trang `=== TRANG X ===` để đối chiếu).
  - *Nếu làm nhánh PDF scan OCR theo `QuyDinhDoAn_Han_QuocNgu.docx`:* kèm thêm thư mục ảnh đã phân loại (`ch/`, `vi/`, `misc/`...), file `Label.txt` và `fileState.txt` đúng chuẩn PPOCRLabel, và `<Tên sách>_updated.pdf` nếu có xoay/chỉnh ảnh.
- `03_text_sach/han.txt` và `03_text_sach/viet.txt`: Văn bản sạch hoàn toàn (mỗi câu/đơn vị 1 dòng, UTF-8 NFC, không còn header/footer, số trang, chú thích thừa, phiên âm xen kẽ).
- `04_dong_hang/<MA_TAC_PHAM>_parallel.tsv` và `04_dong_hang/<MA_TAC_PHAM>_parallel.xlsx`: Cặp song ngữ thành phẩm (sheet `DONG_HANG`, 2 cột `Hán` và `Việt`).
- `REPORT.md` (hoặc `NOTE.txt` nếu ghi lỗi PDF gốc theo `HUONG_DAN.docx`): Báo cáo thống kê & kết quả tự kiểm tra riêng của tác phẩm.

### 2.2. Mã nguồn (`source/`) (`[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`)
- Toàn bộ script/notebook chạy từ dữ liệu thô → sản phẩm cuối (ưu tiên Python `.py` phân bước rõ ràng như `01_extract` → `06_export`; nếu dùng `.ipynb` trên Colab/Kaggle phải lưu kèm kết quả output hoặc xuất kèm script `.py`).
- Các module tiện ích xử lý đặc thù (chuyển mã VNI, sửa CMap, làm sạch, tách câu, hậu xử lý, kiểm định).
- **Cấu hình & tham số (`config`):** Mọi siêu tham số (`max_align`, `top_k`, `win`, `skip`, `--merge-empty`, bảng anchor, regex lọc, prompt nếu dùng LLM) phải khai báo tường minh trong code hoặc file `config.yaml`/`config.json`, **không chỉnh tay rời rạc không lưu vết**.
- **Prompt & API note (`[BẮT BUỘC — Đề bài]` theo `QuyDinhDoAn_Han_QuocNgu.docx`):** Nếu có dùng mô hình/API tính phí hoặc LLM/VLM (ví dụ Gemini, GPT, Qwen-VL), bắt buộc cung cấp đầy đủ **tên model chính xác, phiên bản, toàn bộ prompt đã dùng và cách cấu hình biến môi trường** (dùng placeholder `<YOUR_API_KEY>`, **không điền key thật**).

### 2.3. Dependencies & thông tin môi trường (`[BẮT BUỘC — Đề bài]`)
Mỗi thành viên bắt buộc cung cấp:
- `requirements.txt` (hoặc `requirements_local.txt` + `requirements_gpu.txt`) với **phiên bản cố định (pinned)**, ví dụ:
  ```text
  # Local CPU (Python 3.14.7)
  pymupdf==2.1
  numpy==2.5.4

  # Remote GPU (Colab T4 / Kaggle)
  torch==<version>
  sentence-transformers==<version>
  faiss-cpu==<version>
  numba==<version>
  sentence-splitter==<version>
  googletrans==<version>
  ```
- Khai báo môi trường thực thi trong `ENV_INFO.md` (hoặc mục đầu `MEMBER_REPORT_INPUT.md`):
  - Hệ điều hành (Windows / Ubuntu / Colab Linux), phiên bản Python (`python --version`).
  - Phần cứng: CPU, RAM, loại GPU (nếu chạy OCR hoặc BertAlign/LaBSE, ví dụ Tesla T4 16GB VRAM).
  - Các bản vá tương thích thư viện đã áp dụng (nếu có, ví dụ patch `googletrans` async và `faiss.IndexFlatIP`).

### 2.4. Hướng dẫn chạy tái lập (`[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`)
- File `RUN_INSTRUCTIONS.md` của riêng thành viên (để người tổng hợp ghép vào `USER_GUIDE.md` chung của nhóm): liệt kê từng câu lệnh theo đúng thứ tự từ cài thư viện → chạy từng bước → sinh `.tsv`/`.xlsx` trên một máy mới hoàn toàn.

---

## 3. Yêu cầu về kết quả thực nghiệm, metrics, bảng biểu, hình ảnh và logs

### 3.1. Bộ chỉ số (Metrics) bắt buộc phải báo cáo

| Nhóm đánh giá | Chỉ số / Hạng mục | Yêu cầu & Công thức | Mức độ |
|---|---|---|---|
| **1. Quy mô dữ liệu** | Tổng số trang PDF, ký tự thô, số block/section, số câu Hán (`han.txt`), số câu Việt (`viet.txt`), tổng số cặp hợp lệ (`parallel`) | Đếm trực tiếp từ file sản phẩm cuối (`03_text_sach/` và `04_dong_hang/`) | `[BẮT BUỘC — Đề bài]` |
| **2. Phân bố ánh xạ** | Số lượng & tỷ lệ `%` các kiểu `1-1`, `1-n`, `n-1`, `n-m` (chi tiết từng kiểu `2-1`, `3-1`, `1-2`...) | Tính trên `100%` cặp trong file thành phẩm | `[QUY ĐỊNH NHÓM]` |
| **3. Độ phủ & tính đầy đủ** | Tỷ lệ `%` câu Hán & câu Việt được đưa vào cặp cuối; số cặp khuyết vế (`MISSING`) | Mục tiêu `MISSING = 0`; mọi câu bị loại do khuyết dịch/cụt nguồn phải có log giải trình | `[BẮT BUỘC — Đề bài]` |
| **4. Đối chiếu PDF gốc** | Số trang đối chiếu ngẫu nhiên giữa PDF gốc và text sạch | Tối thiểu **`5` trang ngẫu nhiên / cuốn sách** (`HUONG_DAN.docx`), ghi rõ số trang & kết quả | `[BẮT BUỘC — Đề bài]` |
| **5. Đánh giá lỗi thủ công** | Số cặp kiểm tra mẫu, số lỗi `OMISSION`, `ADDITION`, `MISSING`, và `Tỷ lệ lỗi` | $\text{Tỷ lệ lỗi} = \frac{\text{Số cặp lỗi}}{\text{Số cặp kiểm tra hợp lệ}} \le 30\%$ (mục tiêu nhóm $\le 20\%$) | `[BẮT BUỘC — Đề bài]` |
| **6. Kiểm định định dạng** | Kết quả kiểm tra tự động `.tsv` & `.xlsx` | `PASS 100%` (khớp từng dòng, đúng sheet `DONG_HANG`, 2 cột `Hán`/`Việt`, không lỗi cấu trúc) | `[BẮT BUỘC — Đề bài]` |
| **7. Benchmark thuật toán** *(nếu so sánh nhiều phương pháp)* | **Strict Pair Exact Match** (`Precision`, `Recall`, `F1`) trên Dev / Blind Test / All, thời gian chạy (`wall-clock seconds`) | Chấm bằng script dùng chung (`benchmark/evaluate.py`) trên cùng input & Gold Set đã khóa | `[QUY ĐỊNH NHÓM]` |
| **8. Chất lượng OCR** *(chỉ áp dụng nếu làm PDF scan)* | Tỷ lệ ký tự đúng / lỗi OCR (`CER` ước lượng trên mẫu) hoặc độ tương đồng dịch âm nếu là sách dịch âm 1–1 | Ghi rõ lỗi OCR điển hình (từ Hán–Việt bị sửa nhầm, chữ dị thể, đọc cột dọc) | `[BẮT BUỘC — Đề bài]` *(nhánh OCR)* |

### 3.2. Các bảng biểu mỗi thành viên phải điền sẵn (dạng Markdown hoặc CSV) `[QUY ĐỊNH NHÓM]`

1. **Bảng 1 — Bảng kiểm kê nguồn dữ liệu (`[BẮT BUỘC — Đề bài]`, đủ 8 trường theo `Guideline.pdf` Bước 2):**

   | Tên tài liệu | Ngôn ngữ | Link nguồn | Tên tệp | Số trang (Tổng / Nội dung) | Định dạng & Bảng mã | Phạm vi xử lý | Ghi chú lỗi nguồn |
   |---|---|---|---|---:|---|---|---|
   | `<Tên tác phẩm>` | Hán / Việt / Song ngữ | `<URL>` | `<file.pdf>` | `... / ...` | PDF Text / PDF Scan | Quyển/chương/trang | Mờ, mất trang, VNI, CMap, cụt dòng... |

2. **Bảng 2 — Thống kê sản lượng & phân bố kiểu ánh xạ** (tổng block, dòng Hán, dòng Việt, tổng cặp, bảng phân bố `1-1`, `2-1`, `3-1`, `1-2`, `n-m`).
3. **Bảng 3 — Kết quả đối chiếu tối thiểu 5 trang PDF gốc vs text sạch:**

   | Tác phẩm / File PDF | Các trang đã đối chiếu (>= 5 trang) | Kết quả (Khớp / Lệch) | Ghi chú lỗi đã sửa hoặc ghi `NOTE.txt` |
   |---|---|---|---|
   | | | | |

4. **Bảng 4 — Kết quả chấm mẫu chất lượng dóng hàng (theo `Guideline.pdf` Mục 7–8):**

   | Tác phẩm | Cỡ mẫu kiểm tra | `OMISSION` | `ADDITION` | `MISSING` | Tổng lỗi | Tỷ lệ lỗi (%) | Đã sửa & rà toàn file? |
   |---|---:|---:|---:|---:|---:|---:|:---:|
   | | `>= 50` | | | `0` | | `<= 20%` | Có / Đã cập nhật |

5. **Bảng 5 — Mẫu dữ liệu dóng hàng tiêu biểu (`3–5` cặp):** Lấy ít nhất 1 cặp đầu sách, 1 cặp giữa sách, 1 cặp cuối sách, và 1 cặp kiểu `n-1` hoặc `1-n` tiêu biểu (kèm `block_id`/`trang`, kiểu ánh xạ, câu Hán, câu Việt).

### 3.3. Hình ảnh minh chứng & biểu đồ cần cung cấp

- **`[BẮT BUỘC — Đề bài]` Ảnh chụp mở file `.xlsx`:** Chụp rõ toàn bảng gồm tên sheet `DONG_HANG`, hàng tiêu đề `Hán` và `Việt`, các dòng dữ liệu hiển thị đúng font chữ Hán và tiếng Việt (không lỗi font/ô vuông `□`, không công thức).
- **`[BẮT BUỘC — Đề bài]` Ảnh chụp mở file `.tsv`:** Mở bằng VS Code / Notepad++ có bật hiển thị ký tự khoảng trắng/tab (`→`) để chứng minh phân cách đúng 1 ký tự `\t`, đúng 2 cột, không xuống dòng vỡ hàng.
- **`[BẮT BUỘC — Đề bài]` *(chỉ nếu làm nhánh OCR/PPOCRLabel)*:** Ảnh chụp mở 1 trang chữ Hán và 1 trang Quốc ngữ trên `PPOCRLabel` (rõ bounding box và text).
- **`[QUY ĐỊNH NHÓM]` Ảnh minh họa lỗi dữ liệu & trước/sau xử lý (`1–2` ảnh/tác phẩm):** Ví dụ đoạn chữ VNI/CMap bị lỗi trước và sau giải mã, trang PDF bị cụt dòng/scan nhiễu, hoặc ảnh trang gốc khó xử lý.
- **Quy chuẩn file ảnh (`[QUY ĐỊNH NHÓM]`):** Định dạng `.png`, độ phân giải rõ nét (`>= 1280px` chiều ngang), đặt tên theo mẫu `<MA_TAC_PHAM>_xlsx_preview.png`, `<MA_TAC_PHAM>_tsv_preview.png`, `<MA_TAC_PHAM>_before_after.png`.

### 3.4. File Logs & Audit cần nộp kèm `[QUY ĐỊNH NHÓM]`
- Log kiểm toán trích xuất / làm sạch (nếu có): ví dụ `zh_truncation_warnings.json`, `decode_stats.json`, `section_coverage_audit.json`.
- Log các cặp khuyết vế / hậu xử lý (nếu có): `unmatched_audit.json`, `postprocess_audit.json`.
- File mẫu kiểm tra thủ công (`.tsv` hoặc `.xlsx` ghi rõ các cặp đã lấy mẫu và nhãn `OK` / `OMISSION` / `ADDITION` / `MISSING` + ghi chú lý do) để trưởng nhóm có thể kiểm chứng chéo khi viết Chương 5.
- Log terminal/JSON ghi lại kết quả `validate_deliverables: PASS` và thời gian chạy (`elapsed_seconds`).

---

## 4. Nội dung mô tả phương pháp, thuật toán và phân tích kết quả mỗi thành viên cần chuẩn bị

Mỗi thành viên tạo một file **`MEMBER_REPORT_INPUT.md`** ngắn gọn (`2–4` trang chữ) viết theo đúng khung dưới đây để người tổng hợp ghép trực tiếp vào **6 chương của báo cáo chung** (`00_docs/note.txt`) và **5 ý bắt buộc Mục 9** (`00_docs/Guideline.pdf`):

### Khung chuẩn `MEMBER_REPORT_INPUT.md`

1. **Thông tin thành viên & phạm vi phụ trách:** Họ tên, MSSV, Email, tên tác phẩm, nguồn dữ liệu, loại PDF (Text Layer hay Scan OCR), tổng số cặp đạt được.
2. **Đặc thù dữ liệu & các bẫy kỹ thuật của bộ sách:**
   - Bố cục tài liệu (chung file hay 2 file rời, thứ tự chương mục có bị đảo không, có phần đơn phương nào bị cắt bỏ).
   - Các lỗi đặc thù đã gặp (bảng mã VNI/CMap, OCR sai từ Hán–Việt, mất chữ lề phải, chú thích nội dòng, chữ dị thể/tổ tự thức, thơ kệ/thần chú không dấu câu).
3. **Quy trình xử lý chi tiết (từ PDF → TSV/XLSX):**
   - Liệt kê từng bước xử lý và công cụ/thư viện tương ứng.
   - Nêu rõ quy tắc làm sạch, quy tắc khóa block/anchor, quy tắc tách câu theo thể loại văn bản.
4. **Mô tả thuật toán / phương pháp đề xuất (`[BẮT BUỘC — Đề bài]` đủ 5 ý theo `Guideline.pdf` Mục 9):**
   - **(1) Lý do lựa chọn:** Tại sao chọn công cụ OCR / thuật toán dóng hàng này (có số liệu so sánh/thử nghiệm càng tốt).
   - **(2) Dữ liệu đầu vào và đầu ra:** Schema/định dạng input & output của thuật toán.
   - **(3) Cách kiểm chứng:** Đánh giá tự động + kiểm tra thủ công bằng chỉ số nào.
   - **(4) Rủi ro và phương án dự phòng:** Các trường hợp thuật toán dễ lỗi (ví dụ đoạn lược dịch, quá cửa sổ `max_align`, hết quota GPU, xung đột thư viện) và cách xử lý dự phòng đã áp dụng.
   - **(5) Khả năng tái lập bởi người khác:** Các điều kiện phần cứng/thư viện/tham số để người khác chạy lại cho ra kết quả tương đương.
5. **Phân tích kết quả & Thảo luận lỗi:**
   - Nhận xét phân bố kiểu ánh xạ (`1-1`, `2-1`, `n-1`, `1-2`, `n-m`) và giải thích nguyên nhân theo văn phong dịch thuật của tác phẩm.
   - Phân tích **3–5 lỗi điển hình** gặp phải (`OMISSION`, `ADDITION`, ranh giới câu, lỗi OCR/PDF nguồn), nguyên nhân gốc rễ và cách đã khắc phục (hoặc ghi nhận là hạn chế nếu do bản gốc).
   - Đề xuất cải tiến (1–2 gạch đầu dòng thực tế cho phần Hướng phát triển của báo cáo chung).

---

## 5. Quy chuẩn thực nghiệm chung (đảm bảo so sánh công bằng)

Để số liệu giữa 4 thành viên và giữa các thuật toán (`DP-Length`, `DP-LexBridge`, `BertAlign`, hoặc mô hình khác do thành viên đề xuất) có thể đặt cạnh nhau trong cùng bảng so sánh của báo cáo chung, toàn nhóm áp dụng **6 quy chuẩn thực nghiệm sau** `[QUY ĐỊNH NHÓM]`:

1. **Cùng chuẩn định nghĩa đơn vị câu & cặp (`Guideline.pdf` Mục 3.1 & Mục 6):**
   - Ưu tiên **đơn vị nhỏ nhất có ý nghĩa đầy đủ**; không cắt vụn cơ học theo dấu phẩy làm mất quan hệ dịch, cũng không gom cả đoạn dài thành 1 dòng để "né" khó khăn dóng hàng.
   - Chỉ dùng `n-m` khi bản dịch tái cấu trúc mạnh không thể tách nhỏ hơn.
2. **Cùng đầu vào khi so sánh nhiều thuật toán (Fair Input Lock — theo `plans_Benchmark.md`):**
   - Khi một thành viên so sánh nhiều thuật toán dóng hàng (ví dụ Baseline DP vs BertAlign vs Vecalign/LLM), **tất cả thuật toán phải chạy trên cùng một tập block và cùng danh sách câu đầu vào đã tách sẵn (`is_split=True`)**.
   - Nếu dùng tầng phụ trợ (như Phiên âm Hán–Việt hoặc từ điển), tuyệt đối **không xuất nội dung phụ trợ đó vào cặp Hán–Việt đầu ra**.
3. **Khóa tập chuẩn (Gold Standard Lock) trước khi chấm điểm:**
   - Khi xây dựng tập Gold Standard để đo `Strict Pair Exact Match (P/R/F1)`, phải gán nhãn và **khóa tập Gold trước khi xem dự đoán của các thuật toán**. Không điều chỉnh tham số riêng cho từng block thuộc tập Blind Test.
   - Dùng chung script chấm điểm `benchmark/evaluate.py` (hoặc công thức giống hệt: khớp chính xác cả tập chỉ số `(han_indices, viet_indices)`).
4. **Quy chuẩn lấy mẫu & chấm lỗi thủ công thống nhất giữa 4 thành viên:**
   - **Cỡ mẫu tối thiểu:** Chọn ngẫu nhiên phân tầng (đầu – giữa – cuối tác phẩm, bao phủ đủ các thể loại văn xuôi/đối thoại/thơ nếu có) tối thiểu **`50` cặp / tác phẩm** (khuyến nghị `100` cặp nếu sách trên `2,000` cặp).
   - **Tiêu chí gắn nhãn lỗi thống nhất:** Một cặp chỉ cần vi phạm ít nhất 1 trong 7 tiêu chí ở `Guideline.pdf` Mục 6 là tính **1 cặp lỗi** và gắn đúng nhãn chính (`OMISSION` / `ADDITION` / `MISSING`). Bản dịch thoát ý nhưng đủ nội dung chính vẫn được tính là **Đúng**.
   - **Quy tắc báo cáo trước & sau sửa lỗi:** Nếu sau khi chấm mẫu có sửa lỗi hàng loạt, phải ghi rõ **tỷ lệ lỗi trước sửa (nếu có)** và **tỷ lệ lỗi sau khi sửa trên tập mẫu mới/độc lập** để tránh thiên vị "vừa chấm vừa sửa trên đúng 50 câu đó".
5. **Thống nhất đơn vị đo chi phí vận hành:**
   - Luôn ghi rõ **thời gian chạy thực tế (`wall-clock seconds`)** kèm cấu hình phần cứng (CPU hay GPU loại nào) và dung lượng mô hình (ví dụ `0 MB` thuần Python vs `~1.88 GB` LaBSE).
6. **Không đánh giá vòng tròn (No Circular Evaluation):**
   - Không dùng chính embedding của thuật toán dóng hàng (ví dụ `LaBSE` của BertAlign) làm điểm số duy nhất để kết luận thuật toán đó tốt hơn thuật toán khác; so sánh giữa các thuật toán bắt buộc dựa trên **Gold Standard / chấm thủ công bởi con người**.

---

## 6. Quy định về cấu trúc thư mục, đặt tên file và định dạng dữ liệu

### 6.1. Cấu trúc thư mục mỗi tác phẩm `[BẮT BUỘC — Đề bài]`
Tuân thủ chính xác cấu trúc khuyến nghị trong `00_docs/Guideline.pdf` (Mục 2) & `00_docs/note.txt`:

```text
<MA_DE_TAI>_<MA_TAC_PHAM>/
├── 01_nguon/
│   ├── han/                  # PDF/ảnh nguồn bản Hán (giữ nguyên tên gốc)
│   └── viet/                 # PDF/ảnh nguồn bản Việt (giữ nguyên tên gốc)
├── 02_ocr_tho/
│   ├── han/                  # Raw text / OCR thô bản Hán (có đánh dấu trang)
│   └── viet/                 # Raw text / OCR thô bản Việt (có đánh dấu trang)
├── 03_text_sach/
│   ├── han.txt               # Văn bản Hán sạch (UTF-8 NFC, mỗi câu 1 dòng)
│   └── viet.txt              # Văn bản Việt sạch (UTF-8 NFC, mỗi câu 1 dòng)
├── 04_dong_hang/
│   ├── <MA_TAC_PHAM>_parallel.tsv
│   └── <MA_TAC_PHAM>_parallel.xlsx
└── REPORT.md                 # Báo cáo tóm tắt & kết quả tự kiểm tra tác phẩm
```

> *Ghi chú nếu thành viên có làm nhánh PDF Scan OCR theo `QuyDinhDoAn_Han_QuocNgu.docx`:* đặt thêm thư mục `02_ocr_tho/ppocr_label/{ch,vi}/` chứa ảnh `<Tên sách>.001.jpg`, `Label.txt`, `fileState.txt` (hoặc đặt vào `extras.zip` theo thống nhất với giảng viên) và nêu rõ trong báo cáo.

### 6.2. Quy tắc đặt tên file `[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`
- `<MA_TAC_PHAM>`: VIẾT HOA KHÔNG DẤU, liền mạch hoặc gạch dưới, ngắn gọn, nhất quán (ví dụ: `SACTUBACHTRUONGTHANHQUY`, `BANGCUSINGULUC`, `BAOVUONGTAMMUOI`).
- File PDF gốc trong `01_nguon/`: **giữ đúng tên file gốc** mà giảng viên bàn giao (không đổi khoảng trắng thành `%20`).
- Ảnh trang (nếu có): đánh số cố định chiều dài từ `1` (`0001.png`, `0002.png` hoặc `<Tên sách>.001.jpg` nếu dùng PPOCRLabel).
- **Cấm** đặt tên kiểu `final`, `final2`, `final_new`, `ok_nhat`, `sua_lai`. Khi cần đánh phiên bản nội bộ, dùng `v01`, `v02` hoặc ngày `20261128`.

### 6.3. Quy chuẩn kỹ thuật định dạng dữ liệu `[BẮT BUỘC — Đề bài]`

| File | Yêu cầu kỹ thuật chi tiết | Cách kiểm tra tự động |
|---|---|---|
| `*.tsv` | - Mã hóa `UTF-8` (không BOM), chuẩn hóa **Unicode NFC**.<br>- Ký tự xuống dòng `LF (\n)`, mỗi dòng đúng 1 cặp `<CÂU_HÁN>\t<CÂU_VIỆT>`.<br>- Đúng `1` ký tự `\t` trên mỗi dòng; không chứa `\t`, `\r`, `\n` hoặc ký tự điều khiển XML (`\x00–\x1f`) bên trong vế.<br>- Không dòng trống, không vế rỗng (`MISSING = 0`). | Chạy `validate_deliverables(tsv_path, xlsx_path)` từ `src/06_export_deliverables.py` |
| `*.xlsx` | - Tồn tại sheet tên chính xác là **`DONG_HANG`**.<br>- Hàng 1 là đúng 2 cột tiêu đề: **`Hán`** (cột A) và **`Việt`** (cột B).<br>- Từ hàng 2 trở đi, mỗi hàng **khớp 100% từng ký tự** với dòng tương ứng trong `.tsv`.<br>- Không thêm cột STT, không gộp ô (`mergeCell`), không dòng trống, không đặt công thức (không có ô bắt đầu bằng `=`). | Chạy `validate_deliverables(tsv_path, xlsx_path)` → phải in **`PASS 100%`** |
| `03_text_sach/*.txt` | - Mã hóa `UTF-8` NFC, sạch hoàn toàn (không header/footer, số trang, chú thích thừa, ký tự rác, không lẫn Phiên âm vào `viet.txt`).<br>- Chữ Hán viết liền không khoảng trắng thừa giữa các ký tự CJK; tiếng Việt chuẩn hóa khoảng trắng sau dấu câu. | Rà soát tự động + soi tay tối thiểu 5 trang với PDF gốc |

---

## 7. Checklist bắt buộc cho từng thành viên trước khi bàn giao

Mỗi thành viên tự kiểm tra và đánh dấu hoàn thành **100% các mục sau** trước khi gửi gói bàn giao cho người tổng hợp:

### A. Dữ liệu & định dạng (`[BẮT BUỘC — Đề bài]`)
- [ ] Đạt hoặc vượt định mức số cặp hợp lệ (`>= 3,000` cặp với PDF Text Layer; `>= 2,000` cặp với PDF Scan OCR).
- [ ] Đủ 4 thư mục chuẩn `01_nguon/`, `02_ocr_tho/`, `03_text_sach/`, `04_dong_hang/` và file `REPORT.md`.
- [ ] File PDF/ảnh nguồn trong `01_nguon/` giữ nguyên bản gốc, không bị chỉnh sửa hay đổi tên sai quy cách.
- [ ] Đã chạy kiểm định tự động `validate_deliverables` → **`PASS 100%`** (`.tsv` khớp `.xlsx`, đúng sheet `DONG_HANG`, đúng 2 cột `Hán`/`Việt`, `MISSING = 0`, không lỗi công thức/gộp ô).
- [ ] Đã mở thử file `.xlsx` bằng Excel/LibreOffice và `.tsv` bằng VS Code/Notepad++ để kiểm tra trực quan (không ô vuông `□`, không vỡ cột).

### B. Kiểm tra chất lượng & thực nghiệm (`[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`)
- [ ] Đã soi thủ công **tối thiểu 5 trang ngẫu nhiên / cuốn** giữa PDF gốc và `03_text_sach/`, ghi rõ số trang đã đối chiếu.
- [ ] Đã chấm mẫu ngẫu nhiên **tối thiểu 50 cặp / cuốn** theo 3 nhãn `OMISSION` / `ADDITION` / `MISSING`, có lưu file bảng chấm mẫu.
- [ ] Tỷ lệ lỗi đạt **`<= 20%`** (bắt buộc `<= 30%`); mọi lỗi phát hiện trong mẫu đã được sửa và rà soát các lỗi tương tự trên toàn file.
- [ ] Đã đính kèm đầy đủ log kiểm toán (`audit.json`, `warnings.json`, kết quả benchmark nếu có).

### C. Mã nguồn & tái lập (`[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`)
- [ ] Đã gom đủ toàn bộ source code, cấu hình, prompt (nếu dùng LLM) cần thiết để chạy lại từ PDF gốc → `.tsv`/`.xlsx`.
- [ ] Đã xuất `requirements.txt` có **cố định phiên bản (pinned)** và ghi rõ môi trường chạy (Python, OS, CPU/RAM/GPU).
- [ ] Đã viết `RUN_INSTRUCTIONS.md` hướng dẫn chạy từng bước từ đầu đến cuối.
- [ ] Đã dọn sạch file rác/nháp (`__pycache__`, `.ipynb_checkpoints`, file test tạm) và xác nhận **0 mật khẩu / API key / token / cookie** trong code và dữ liệu.
- [ ] Không có tên file dạng `final`, `final2`, `final_new`.

### D. Tài liệu & hình ảnh phục vụ viết Report chung (`[BẮT BUỘC — Đề bài]` + `[QUY ĐỊNH NHÓM]`)
- [ ] Đã điền đầy đủ thông tin cá nhân: Họ tên, MSSV, Email sinh viên.
- [ ] Đã hoàn thiện file `MEMBER_REPORT_INPUT.md` (đủ Bảng kiểm kê nguồn 8 trường, bảng thống kê, bảng soi 5 trang, bảng chấm mẫu, 5 ý đề xuất phương pháp Mục 9 `Guideline.pdf`, ví dụ cặp tiêu biểu, phân tích lỗi & bài học).
- [ ] Đã đính kèm tối thiểu 2 ảnh minh chứng sắc nét: `<MA_TAC_PHAM>_xlsx_preview.png` và `<MA_TAC_PHAM>_tsv_preview.png` (kèm ảnh PPOCRLabel nếu làm nhánh OCR).

---

## 8. Cấu trúc bộ tài liệu nộp bài cuối cùng của cả nhóm

Sau khi người tổng hợp nhận đủ gói bàn giao của 4 thành viên, thực hiện rà soát chéo và đóng gói thành **1 file nén nộp bài duy nhất** theo quy ước tên file của giảng viên:

```text
<MSSV1_MSSV2_MSSV3_MSSV4>.zip
│
├── <MA_DE_TAI>_<MA_TAC_PHAM_1>/               # Sản phẩm dữ liệu tác phẩm 1 (theo Guideline.pdf)
│   ├── 01_nguon/{han/, viet/}
│   ├── 02_ocr_tho/{han/, viet/}
│   ├── 03_text_sach/{han.txt, viet.txt}
│   ├── 04_dong_hang/
│   │   ├── <MA_TAC_PHAM_1>_parallel.tsv
│   │   └── <MA_TAC_PHAM_1>_parallel.xlsx
│   └── REPORT.md
│
├── <MA_DE_TAI>_<MA_TAC_PHAM_2>/               # Sản phẩm dữ liệu tác phẩm 2 (cùng cấu trúc)
├── <MA_DE_TAI>_<MA_TAC_PHAM_3>/               # Sản phẩm dữ liệu tác phẩm 3 (cùng cấu trúc)
├── ...                                        # Các tác phẩm còn lại của 4 thành viên
│
├── <MSSV1_MSSV2_MSSV3_MSSV4>_report.pdf       # Báo cáo tổng hợp chung của cả nhóm (6 chương + Phụ lục ảnh)
│
├── source.zip                                 # Mã nguồn hợp nhất của cả nhóm
│   ├── README.md                              # Mô tả dự án, môi trường chạy, pinned dependencies
│   ├── USER_GUIDE.md                          # Hướng dẫn cài đặt & chạy đầu cuối trên máy mới cho mọi tác phẩm
│   ├── requirements.txt                       # Dependencies cố định phiên bản (local & remote GPU)
│   ├── run_pipeline.py                        # Script điều phối (nếu dùng chung pipeline)
│   ├── src/                                   # Toàn bộ mã nguồn xử lý của 4 thành viên (phân module rõ ràng)
│   └── benchmark/                             # Bộ benchmark chung (gold_set.json, evaluate.py, results.md)
│
└── extras.zip                                 # (Tùy chọn — nêu rõ trong báo cáo nếu có)
    ├── audit_logs/                            # Các file *_audit.json, *_warnings.json, bảng chấm mẫu thủ công
    └── ocr_intermediate/                      # Dữ liệu PPOCRLabel / ảnh trung gian (nếu nhóm có sách OCR)
```

### Lưu ý khi người tổng hợp hoàn thiện gói nộp cuối `[QUY ĐỊNH NHÓM]`
1. **Kiểm tra tổng định mức cả nhóm:** Đảm bảo tổng số cặp hợp lệ của cả 4 thành viên vượt chuẩn yêu cầu (`>= 12,000` cặp nếu cả 4 đều là PDF Text Layer, hoặc tính tương ứng theo từng loại sách của từng thành viên).
2. **Thống nhất số liệu chéo:** Số cặp, số câu Hán/Việt và tỷ lệ lỗi trong `<MSSV1_...>_report.pdf` phải khớp tuyệt đối với từng file `REPORT.md` con và số dòng thực tế của từng file `*_parallel.tsv` / `*_parallel.xlsx`.
3. **Kiểm tra dung lượng & giải nén thử:** Trước khi nộp lên hệ thống, giải nén file `<MSSV1_MSSV2_MSSV3_MSSV4>.zip` sang một thư mục trống hoàn toàn, mở kiểm tra lại PDF báo cáo (đặc biệt font chữ Hán), 100% file `.xlsx`/`.tsv` và chạy thử 1 lượt `validate_deliverables`. Nếu dung lượng `.zip` vượt giới hạn LMS, lưu trữ dữ liệu nặng lên nền tảng đám mây (ưu tiên Hugging Face theo `QuyDinhDoAn_Han_QuocNgu.docx`) và thông báo sớm cho giảng viên.
