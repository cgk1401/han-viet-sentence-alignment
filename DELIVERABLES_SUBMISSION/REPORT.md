# Báo cáo Nghiệm thu Đồ án Dóng hàng Hán – Việt
**Tác phẩm:** *Sắc Tứ Bách Trượng Thanh Quy* (勅修百丈清規) — Quyển 5 & Quyển 6  
**Ngày xuất báo cáo:** 2026-11-28 17:10:08

---

## 1. Thông tin Nguồn dữ liệu & Công cụ Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `SacTuBachTruongThanhQuy-q5.pdf` (`176,627` ký tự raw) & `SacTuBachTruongThanhQuy-q6.pdf` (`117,606` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc trực tiếp text layer theo từng trang, tránh lỗi tách chữ khoảng trắng (`t h ọ`) của `pypdf` |
| **Giải mã & Làm sạch (Bước 2)** | Quyển 5: chuyển mã VNI-Windows → Unicode NFC (`137,909` ký tự), cắt sạch `LỜI BÀN` vắt trang; Quyển 6: sửa bảng mã CMap hoán đổi (`112,439` ký tự) |
| **Phân luồng & Tách câu (Bước 3–4)** | Bóc tách `47` Section Blocks phủ `76` mốc CBETA (chuẩn hóa chữ Hán `U+F900–U+FAFF`); tách `2,157` câu Hán & `1,133` câu Việt bảo vệ ngoặc `(...)` |
| **Thuật toán Gióng hàng (Bước 5)** | **BertAlign (LaBSE) + Postprocess** (`max_align=8`, `is_split=True`, `merge-empty`, thời gian chạy: `14.7184s`) |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`957` cặp** (Quyển 5: `470` cặp; Quyển 6: `487` cặp)
- **Tổng số câu/dòng Hán sạch (`03_text_sach/han.txt`):** `2,157` dòng (`100%` câu Hán được gióng hàng)
- **Tổng số câu/dòng Việt sạch (`03_text_sach/viet.txt`):** `1,133` dòng (`100%` câu Việt được gióng hàng)
- **Số cặp khuyết vế (`MISSING`):** `0` cặp

### Phân bố các kiểu ánh xạ
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
| `2-1` | 294 | 30.7% |
| `1-1` | 290 | 30.3% |
| `3-1` | 131 | 13.7% |
| `4-1` | 61 | 6.4% |
| `5-1` | 33 | 3.4% |
| `1-2` | 29 | 3.0% |
| `2-2` | 23 | 2.4% |
| `7-1` | 17 | 1.8% |
| `4-2` | 15 | 1.6% |
| `3-2` | 15 | 1.6% |
| `6-1` | 9 | 0.9% |
| `5-2` | 9 | 0.9% |
| `1-3` | 6 | 0.6% |
| `1-4` | 4 | 0.4% |
| `6-2` | 3 | 0.3% |
| `2-3` | 3 | 0.3% |
| `1-7` | 3 | 0.3% |
| `3-3` | 2 | 0.2% |
| `1-5` | 2 | 0.2% |
| `3-5` | 1 | 0.1% |
| `4-3` | 1 | 0.1% |
| `5-3` | 1 | 0.1% |
| `8-1` | 1 | 0.1% |
| `1-6` | 1 | 0.1% |
| `8-2` | 1 | 0.1% |
| `3-4` | 1 | 0.1% |
| `2-6` | 1 | 0.1% |

---

## 3. Lý do Lựa chọn Phương pháp & Kết quả Benchmark (`gold_set.json`)
Đo kiểm định lượng trên `6` block phân tầng (`2` block Dev = `13` cặp chuẩn, `4` block Blind Test = `61` cặp chuẩn, Tổng = `74` cặp chuẩn) theo đúng Mục 9 của `Guideline.pdf`:

| Phương pháp | Dev F1 | Blind Test P | Blind Test R | Blind Test F1 | All F1 | Đúng/Tổng (All) | Phủ Hán/Việt | Thiếu vế (MISSING) | Thời gian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BertAlign (LaBSE)** | 100.0% | 72.7% | 78.7% | **75.6%** | 79.7% | 61/74 (pred 79) | 100%/100% | 0 | 1.843s |
| **DP-LexBridge** | 61.5% | 30.1% | 36.1% | **32.8%** | 37.5% | 30/74 (pred 86) | 100%/100% | 0 | 0.845s |
| **DP-Length** | 30.8% | 13.7% | 16.4% | **14.9%** | 17.5% | 14/74 (pred 86) | 100%/100% | 0 | 0.028s |

→ **Kết luận chọn phương án:** `BertAlign (LaBSE)` đạt `100.0%` Dev F1 và `75.6%` Blind Test F1 (vượt `DP-LexBridge` `+42.8%` và `DP-Length` `+60.7%`), nên được chọn làm thuật toán chính thức cho sản phẩm bàn giao.

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng Bàn giao (Tự động)
- **Trạng thái:** **`PASS`**
- File TSV (`957` dòng) và file XLSX (`957` dòng, sheet `DONG_HANG`, cột `['Hán', 'Việt']`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\t`/`\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
- **Đối chiếu tối thiểu 5 trang PDF gốc vs text sạch (`HUONG_DAN.docx`):** Q5: tr. [23, 52, 70, 104, 118] — Khớp 5/5; Q6: tr. [5, 23, 48, 70, 82] — Khớp 5/5
- **Chấm mẫu ngẫu nhiên phân tầng `50` cặp (`Guideline.pdf` Mục 7–8):**
  - **Trước hậu xử lý (mẫu `seed=42`):** `OK=43`, `OMISSION=4`, `ADDITION=3`, `MISSING=0` → Tổng lỗi `7/50` (**`14.0%`** — lưu trữ đối chứng tại `benchmark/manual_audit/before_fix/bachtruong_50_pairs.tsv`).
  - **Xác nhận lại sau sửa trên mẫu `seed=42`:** `OK=50`, `OMISSION=0`, `ADDITION=0`, `MISSING=0` → Tổng lỗi `0/50` (**`0.0%`**). Đã sửa toàn bộ 7 điểm lệch ranh giới trong mẫu bằng src/aligners/postprocess_bachtruong.py (964 -> 957 cặp).
  - **Đánh giá lại trên mẫu mới độc lập (`seed=2026`, `50` cặp sau hậu xử lý):** `OK=44`, `OMISSION=0`, `ADDITION=6`, `MISSING=0` → Tổng lỗi `6/50` (**`12.0%`** — lưu trữ tại `benchmark/manual_audit/independent_after_fix/bachtruong_50_pairs.tsv`).

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Anchor | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
| `[1136c18]` (Q5) | `4-1` | 凡行者初受度牒。以柈袱托呈本師兩序各處。插香禮三拜。選日設旛剃頭按律。 | Phàm hành giả mới nhận được độ điệp, dùng mâm gỗ có nắp đậy bằng vải đựng tờ độ điệp trình bổn sư của mình và lưỡng tự Đông – Tây xem. |
| `[1143b12]` (Q6) | `2-1` | 因汾州地寒昭公罷之。遂有放參之說。 | Vì đất Phần Châu lạnh lẽo nên ngài Thiện Chiêu mới bỏ việc đó, do đây mới có cách nói “Phóng tham”. |
| `[1149a20]` (Q6) | `1-1` | 鄉人諷經回向並同。 | Những người đồng hương tụng kinh và hồi hướng cũng giống như thế. |
