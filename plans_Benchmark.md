# Kế hoạch Benchmark Đánh giá Phương pháp Dóng hàng Câu Hán – Việt

> Tài liệu này được lập và **đóng băng trước khi cài đặt thuật toán gióng hàng (Bước 5)** nhằm đảm bảo quá trình so sánh giữa **DP thuần độ dài**, **DP + Phiên âm Bridge**, và **BertAlign (LaBSE)** hoàn toàn công bằng, khách quan và bám sát tiêu chuẩn nghiệm thu của [00_docs/Guideline.pdf](00_docs/Guideline.pdf).

---

## 1. Mục tiêu & Nguyên tắc công bằng (Pre-Implementation Lock)

### 1.1. Các phương án đem ra so sánh

1. **Method A — `DP-Length` (Baseline)**:
   - Quy hoạch động tối ưu theo tỷ lệ độ dài (`số từ Việt / số chữ Hán`), độ lệch vị trí tương đối trong block, và penalty kiểu ánh xạ (`1-1`, `1-2`, `2-1`, `1-3`, `3-1`, `4-1`).
2. **Method B — `DP-LexBridge` (DP nâng cao thuần Python)**:
   - Vẫn chạy DP nhẹ (không cần model AI), nhưng bổ sung tín hiệu đối chiếu **tầng Phiên âm Hán–Việt** (khớp tên riêng, chức danh Phật học, số hiệu, thuật ngữ Hán–Việt giữa `Hán ↔ Phiên âm ↔ Việt`) kết hợp độ dài và vị trí.
3. **Method C — `BertAlign` (Semantic Alignment với LaBSE)**:
   - Dùng `bfsujason/bertalign` với embedding đa ngữ `sentence-transformers/LaBSE` (`768` chiều) trên từng cặp block song ngữ đồng bộ, truyền `is_split=True` từ kết quả tách câu sạch ở Bước 4.

### 1.2. Nguyên tắc chống sai lệch / thiên vị

- **Khóa tập Gold Standard trước khi chạy thử nghiệm**: Không sửa lại Gold Standard theo kết quả đầu ra của bất kỳ phương pháp nào; chỉ chỉnh Gold Standard nếu phát hiện lỗi gõ tay hoặc hiểu nhầm nghĩa nguồn–đích trước khi chấm.
- **Cùng một đầu vào chuẩn (Bước 3 & Bước 4)**:
  - Cả 3 phương pháp đều nhận **cùng danh sách block đồng bộ từ Bước 3** và **cùng danh sách câu đã tách từ Bước 4**.
  - Lưu ý: Tầng `phienam_text` chỉ dùng cho **Method B** trong hàm tính điểm nội bộ; **tuyệt đối không xuất Phiên âm vào kết quả cặp Hán–Việt cuối cùng** ở cả 3 phương pháp.
- **Không điều chỉnh tham số riêng cho từng block test**: Các siêu tham số (penalty, `opt_ratio`, trọng số bridge, `max_align`, `skip`) được đặt cố định trên toàn bộ tài liệu (hoặc chỉnh trên tập phát triển riêng ngoài tập test).

---

## 2. Đặc điểm dữ liệu nền hiện có (sau Bước 2)

Từ [q5_decoded.txt](data_processed/02_decoded_txt/q5_decoded.txt) (`144,846` ký tự) và [q6_decoded.txt](data_processed/02_decoded_txt/q6_decoded.txt) (`112,439` ký tự):

- **Quyển 5**: `52` mốc Anchor CBETA duy nhất:
  - `34` mốc xuất hiện `>= 3` lần (đồng bộ đủ 3 luồng Hán – Phiên âm – Việt).
  - `18` mốc chỉ xuất hiện `1` lần (mốc con nằm bên trong một mục lớn mà vế Việt dịch gộp vào mục trước).
- **Quyển 6**: `24` mốc Anchor CBETA duy nhất:
  - `20` mốc xuất hiện `>= 3` lần (đồng bộ đủ 3 luồng).
  - `1` mốc xuất hiện `2` lần (`[1148b25]`).
  - `3` mốc chỉ xuất hiện `1` lần (`[1147b16]`, `[1147b17]`, `[1147c06]`).

> **Hệ quả bắt buộc cho Bước 3**: Các mốc con chỉ xuất hiện ở 1 vế phải được gom vào block đồng bộ cha trước khi tách câu và benchmark, bảo đảm **100% block benchmark có đủ cả hai vế Hán và Dịch Việt**.

---

## 3. Thiết kế Tập Gold Standard Benchmark (`benchmark/gold_pairs.json` / `.tsv`)

### 3.1. Chiến lược chọn mẫu phân tầng (Stratified Sampling)

Đã trích xuất cố định **6 block đại diện** (`2,204` chữ Hán, `11,315` ký tự Việt) vào [benchmark/benchmark_blocks.json](benchmark/benchmark_blocks.json) và [benchmark/review_blocks.md](benchmark/review_blocks.md), tách riêng 2 nhóm vai trò:

- **Dev Set (2 block — dùng kiểm tra bug & tinh chỉnh siêu tham số chung)**:
  1. `dev_q5_short` — `[1139a12]` (*Tọa cụ*, Q5, trang 50–51, `106` ký tự Hán): văn xuôi quy tắc ngắn, có chú thích kích thước `(佛一磔手...)` và quy đổi `# 0m72`.
  2. `dev_q6_short` — `[1143b12]` (*Tọa tham*, Q6, trang 3–5, `245` ký tự Hán): mở đầu Q6, có chữ Hán tương thích `U+F900–U+FAFF` (`參`, `行`, `寮`...), thuật ngữ chức danh Tăng đoàn, chú trong ngoặc `(...)`.
- **Blind Test Set (4 block — KHÓA CỨNG, chỉ chạy 1 lần khi chấm điểm so sánh)**:
  3. `test_q5_med` — `[1139c04]` (*Số châu / Xâu chuỗi hạt để lần*, Q5, trang 62–63, `189` ký tự Hán): trích dẫn kinh, hội thoại lồng ngoặc kép, từ Phạn chuyển âm.
  4. `test_q5_hard` — `[1141a01]` (*Đại quải đáp qui đường*, Q5, trang 92–98, `684` ký tự Hán): gom cả `4` mốc con `[1141a25]..[1141a28]`, có cả văn xuôi nghi thức lẫn bảng biểu danh sách.
  5. `test_q6_med` — `[1148a25]` (*Đại dạ niệm tụng*, Q6, trang 80–85, `552` ký tự Hán): nghi thức tang lễ phức tạp, chú tụng niệm trong ngoặc `(...)`, nhiều động từ liệt kê liên tiếp.
  6. `test_q6_hard` — `[1148b18]` (*Tống vong / Đưa đám tang*, Q6, trang 85–88, `428` ký tự Hán): chứa mốc con `[1148b25]` vốn xuất hiện ở Hán và Việt nhưng khuyết ở Phiên âm.

### 3.2. Quy trình tạo Gold Standard thủ công

1. Các block gốc đã được trích trước từ sau Bước 2 vào `benchmark/benchmark_blocks.json` và `benchmark/review_blocks.md` (độc lập hoàn toàn với code Bước 3–4).
2. Người thực hiện tự ghép cặp chuẩn **Hán ↔ Việt** cho từng block dựa trên:
   - Đối chiếu trực tiếp nghĩa câu Hán, Phiên âm Hán–Việt và Dịch nghĩa Việt.
   - Quy tắc của [Guideline.pdf](00_docs/Guideline.pdf) (Mục 3.1 & Mục 6): ưu tiên đơn vị nhỏ nhất có nghĩa đầy đủ (`1-1`, `1-n`, `n-1`, chỉ dùng `n-m` khi bản dịch tái cấu trúc mạnh).
   - Bảo đảm mỗi câu trong block xuất hiện đúng 1 lần theo thứ tự tuyến tính (trừ khi thật sự có câu thiếu/thừa trong bản dịch thì gắn nhãn `1-0` hoặc `0-1` để đo riêng).
3. Lưu kết quả chuẩn hóa vào `benchmark/gold_set.json` với định dạng mỗi cặp:
   ```json
   {
     "block_id": "[1143b12]",
     "volume": 6,
     "han_indices": [0, 1, 2],
     "viet_indices": [0],
     "type": "3-1",
     "han": "...",
     "viet": "..."
   }
   ```

   *(Việc lưu kèm `han_indices` và `viet_indices` dựa trên mảng câu của Bước 4 giúp tính tự động **Precision / Recall / F1 theo cặp** chính xác tuyệt đối, không bị lệch do dấu cách.)*

---

## 4. Bộ Chỉ số Đánh giá (Evaluation Metrics)

### 4.1. Chỉ số chính (tự động từ `han_indices` và `viet_indices`)

1. **Strict Pair Exact Match (`P / R / F1`)**:
   - Một cặp dự đoán `(H_idx_set, V_idx_set)` được tính là **đúng tuyệt đối** khi khớp cả tập chỉ số Hán lẫn tập chỉ số Việt với Gold Standard.
   - Đây là chỉ số khắt khe nhất để phân định độ chính xác ranh giới câu giữa DP và BertAlign.
2. **Alignment Error Rate theo Guideline (`Guideline Error Rate`)**:
   - Chấm mẫu đầu ra theo đúng 3 loại lỗi của `Guideline.pdf` (Mục 7–8):
     - `OMISSION`: Vế Việt bỏ sót ý quan trọng của vế Hán.
     - `ADDITION`: Vế Việt chứa thêm nội dung của câu/đoạn khác.
     - `MISSING`: Cặp bị khuyết một vế (`1-0`, `0-1`) hoặc bỏ sót đoạn nguồn khỏi đầu ra.
   - Công thức: `Tỷ lệ lỗi = Số cặp lỗi / Tổng số cặp kiểm tra` (Ngưỡng nghiệm thu `<= 30%`, mục tiêu an toàn `<= 20%`).
3. **Sentence Coverage (`Độ phủ câu`)**:
   - Tỷ lệ `%` số câu Hán và số câu Việt ở Bước 4 được đưa vào bảng kết quả cuối (mục tiêu `100%`, `0` cặp rỗng).
4. **Mapping Type Distribution (`1-1`, `1-n`, `n-1`, `n-m`)**:
   - Kiểm tra xem thuật toán có lạm dụng `n-m` hoặc gom cục quá dài hay không.

### 4.2. Chỉ số vận hành (chi phí thực thi)

- **Thời gian chạy toàn văn (Wall-clock time)** trên cùng máy (hoặc ghi rõ CPU vs Colab GPU).
- **Dung lượng môi trường / độ phức tạp cài đặt & khả năng tái lập** (phải cài ~`2 GB` model vs `0 MB` thuần Python).

---

## 5. Kịch bản Thực thi & Tiêu chí Chốt Phương án

### Trình tự các bước thực hiện tiếp theo

1. **Bước 3 (`src/03_parse_sections.py`)**: Bóc tách 3 luồng Hán – Phiên âm – Việt, xử lý các mốc con để tạo bộ block đồng bộ `100%` đủ 2 vế; kiểm tra toàn văn 76 mốc.
2. **Bước 4 (`src/04_segment_sentences.py`)**: Tách câu Hán & câu Việt sạch (không cắt vụn theo dấu phẩy một cách máy móc); kiểm tra tỷ lệ số câu trên từng block.
3. **Tạo & khóa Benchmark (`benchmark/gold_set.json`)**: Thực hiện gán nhãn tay 2 block Dev + 4 block Test dựa trên output cố định của Bước 3–4.
4. **Chạy benchmark 3 phương pháp** (`Method A: DP-Length`, `Method B: DP-LexBridge`, `Method C: BertAlign`) qua một script chấm điểm chung `benchmark/evaluate.py` xuất bảng so sánh ra `benchmark/results.md`.
5. **Quyết định chọn thuật toán chính thức cho Bước 5**:
   - Nếu `Method C (BertAlign)` vượt `Method B (DP-LexBridge)` **>= 5% Strict F1** (hoặc giảm rõ rệt lỗi `OMISSION`/`ADDITION` trên các block khó như `[1141a25]`, `[1144b16]`) → Chọn **BertAlign** làm thuật toán chính cho Bước 5.
   - Nếu `Method B` đạt độ chính xác tương đương hoặc chênh lệch **< 5%** mà nhanh gọn, dễ tái lập `0 MB` model → Chọn **DP-LexBridge** (hoặc dùng DP-LexBridge làm phương án mặc định offline và BertAlign làm tùy chọn nâng cao).
6. **Chạy toàn văn Bước 5 → Hậu kiểm toàn văn (Mục 6) → Bước 6 (`src/06_export_deliverables.py`)**: Kết hợp quét Semantic QA toàn văn để sửa các cặp nghi ngờ và kiểm tra mẫu ngẫu nhiên ngoài tập benchmark, bảo đảm tỷ lệ lỗi thực tế `<= 20%` theo `Guideline.pdf`.

---

## 6. Hậu kiểm Toàn văn bằng Semantic QA Scanner (Post-Alignment QA)

### 6.1. Nguyên tắc sử dụng (tránh thiên vị chấm điểm)

- **Không dùng để phân thắng thua giữa `DP` và `BertAlign`**: Nếu Bước 5 chạy `BertAlign` (vốn dùng `LaBSE`) rồi lấy chính `LaBSE` làm thước đo thì sẽ bị thiên vị vòng tròn. Vì vậy, việc **chọn thuật toán** vẫn dựa trên `benchmark/gold_set.json`.
- **Mục đích chính**: Sau khi đã chạy xong Bước 5 trên toàn bộ Quyển 5 & Quyển 6, dùng bộ quét ngữ nghĩa + heuristic để **rà soát 100% các cặp đã dóng**, tự động khoanh vùng các cặp có nguy cơ cao bị lệch nghĩa, `OMISSION`, `ADDITION` hoặc đứt ranh giới mà không cần đọc thủ công toàn bộ ~1.600 cặp.

### 6.2. Quy trình quét 2 tầng

1. **Tầng 1 — Cờ cảnh báo hình thức & từ khóa (`0 MB`, chạy tức thì trên CPU)**:
   - **Lệch độ dài cực đoan**: Đánh dấu các cặp có tỷ lệ `số từ Việt / số chữ Hán` bất thường (ví dụ `< 0.7` dễ là `OMISSION`, hoặc `> 4.5` dễ là `ADDITION`).
   - **Mất số đếm / từ khóa đối chiếu**: So chữ số hoặc danh hiệu/tên riêng (dựa trên cầu nối Phiên âm của Bước 3) giữa vế Hán và vế Việt; báo cờ nếu xuất hiện một bên mà mất hẳn ở bên còn lại.
2. **Tầng 2 — Quét tương đồng ngữ nghĩa toàn văn (Model độc lập)**:
   - Dùng một mô hình embedding đa ngữ **ưu tiên khác họ với `LaBSE`** (ví dụ `BAAI/bge-m3` trên Google Colab GPU, hoặc nếu chỉ có môi trường nhẹ thì dùng cosine từ model phụ trợ khác) để tính `semantic_score = cosine_sim(han, viet)` cho `100%` các cặp.
   - Xếp hạng toàn bộ kết quả theo `semantic_score` từ thấp lên cao (kết hợp cờ Tầng 1) và xuất ra `benchmark/qa_suspect_pairs.tsv` gồm **Top 50–100 cặp nghi ngờ nhất** (kèm `block_id`, `type`, `semantic_score`, `len_ratio`, `han`, `viet`).

### 6.3. Cách nghiệm thu & xử lý kết quả QA

- Rà soát thủ công danh sách `qa_suspect_pairs.tsv` cùng một mẫu ngẫu nhiên ngoài danh sách đó:
  - Phân loại lỗi đúng theo `Guideline.pdf` (`OMISSION`, `ADDITION`, `MISSING`).
  - Sửa trực tiếp quy tắc tách câu (Bước 4) hoặc tinh chỉnh lại ranh giới cặp cho các block bị lỗi lặp lại trước khi đóng gói TSV/XLSX cuối cùng ở Bước 6.

---

## 7. Kiểm định Tự động Định dạng Bàn giao & Checklist Báo cáo (`REPORT.md`)

### 7.1. Kiểm định Định dạng TSV / XLSX tự động (chạy ở Bước 6)

Viết hàm kiểm tra tự động sau khi xuất `SACTUBACHTRUONGTHANHQUY_parallel.tsv` và `.xlsx`, yêu cầu **Pass 100%** các điều kiện theo Mục 2–3 của [00_docs/Guideline.pdf](00_docs/Guideline.pdf):

- **Tệp `.tsv`**:
  - Mỗi dòng vật lý tách bằng đúng `1` ký tự `\t` thành đúng 2 vế `(Hán, Việt)` khác rỗng (`MISSING = 0`).
  - Không chứa `\t` hay `\n`/`\r` bên trong từng vế; không dùng nhiều dấu cách thay `\t`.
- **Tệp `.xlsx`**:
  - Tồn tại sheet tên chính xác `DONG_HANG`.
  - Hàng đầu tiên là tiêu đề đúng 2 cột `Hán` và `Việt` (không cột STT xen giữa, không gộp ô, không dòng trống, không công thức bắt đầu bằng `=`).
  - Từ hàng thứ 2 trở đi, từng hàng `(Hán, Việt)` **khớp 100% từng dòng** với file `.tsv`.
- **Đối chiếu PDF gốc tối thiểu 5 trang ngẫu nhiên** (theo `HUONG_DAN.docx`): xác nhận các trang mẫu trong `q5_decoded.txt` / `q6_decoded.txt` đúng thứ tự, đủ chữ so với PDF gốc trước khi đóng gói `03_text_sach/han.txt` và `viet.txt`.

### 7.2. Checklist các mục bắt buộc ghi vào `REPORT.md` khi nộp bài

1. **Thông tin nguồn & công cụ xử lý**: Tên 2 file PDF gốc, phương pháp trích xuất (`PyMuPDF`), giải mã (`VNI` + `Q6 CMap`), và thuật toán gióng hàng được chọn.
2. **Thống kê toàn văn**: Tổng số cặp song ngữ, tổng số câu/dòng Hán, tổng số câu/dòng Việt, phân bố các kiểu `1-1`, `1-n`, `n-1`, `n-m`.
3. **Kết quả Benchmark chọn phương pháp (Mục 3–5)**: Bảng so sánh `Strict F1` và tỷ lệ lỗi giữa `DP-Length`, `DP-LexBridge`, và `BertAlign` trên 6 block chuẩn (đáp ứng Mục 9 của `Guideline.pdf`).
4. **Kết quả tự kiểm tra chất lượng & định dạng (Mục 6–7.1)**:
   - Kết quả đối chiếu >= 5 trang ngẫu nhiên giữa PDF gốc và text sạch.
   - Kết quả Semantic QA (`qa_suspect_pairs.tsv`) + kiểm tra mẫu ngẫu nhiên ngoài tập QA: số cặp kiểm tra, số lỗi theo từng loại `OMISSION`, `ADDITION`, `MISSING`, và tỷ lệ lỗi cuối cùng (`<= 30%`, mục tiêu `<= 20%`).
   - Kết quả kiểm định tự động định dạng TSV/XLSX (`Pass/Fail`).
