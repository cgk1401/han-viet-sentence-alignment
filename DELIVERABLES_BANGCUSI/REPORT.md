# Báo cáo Nghiệm thu Dóng hàng Hán – Việt (Bàng Cư Sĩ Ngữ Lục — Toàn văn)
**Tác phẩm:** *Bàng Cư Sĩ Ngữ Lục* (龐居士語錄 — X69n1336 / Bản dịch Dương Đình Hỷ)  
**Phạm vi:** Toàn văn gồm **Luồng A** (`178` block thơ: `6` bài Mục 17 + `172` Bài Kệ) và **Luồng B** (`27` block đối thoại/tán văn `卷上` + Mục 17 `Cử:`)  
**Ngày xuất báo cáo:** 2026-11-28 17:10:09

---

## 1. Thông tin Nguồn dữ liệu & Quy trình Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf` (`146,751` ký tự raw) & `Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf` (`19,678` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc text layer Unicode trực tiếp; quét cảnh báo dòng cụt Zh bằng Tukey IQR (`3` dòng nghi cụt ở ngưỡng `< 228.0 pt` trên `卷上` trang 1 & trang 5) |
| **Làm sạch (Bước 2)** | Bản Vi sạch (`121,628` ký tự): bỏ `5` trang bìa/mục lục, `1` dòng số trang/`Hết`, sửa `2` nhãn `Dịch : <số>`, xóa `2` số trang dính cuối dòng, làm sạch khoảng trắng trên `1,736` dòng Hán. Bản Zh sạch (`19,537` ký tự): xóa `4` byte `\x00`, bỏ `9` dòng wrapper, khử `6` tiêu đề lặp đôi |
| **Bóc tách & Tách câu (Bước 3–4)** | Tổng `205` block (`178` thơ + `27` đối thoại), `0` thiếu vế. Luồng A: `173` bài khớp dòng 1–1, `5` bài lệch dòng (`ke_157, ke_162, ke_166, ke_168, ke_172`), tách `1,736` dòng Hán / `1,728` dòng Việt. Luồng B: phủ `98.87%` chữ Hán `卷上`, tách `459` câu Hán / `492` câu Việt (nuốt dấu `」』”’`, ghép dòng dẫn `:`) |
| **Gióng hàng Luồng A (Bước 5)** | **DP-LexBridge** (`1,728` cặp từ `178` block thơ: ghép `1-1` cho `173` bài khớp dòng; DP-LexBridge cầu Phiên âm cho `5` bài lệch dòng) |
| **Gióng hàng Luồng B (Bước 5)** | **BertAlign (LaBSE)** trên GPU T4 Colab (`max_align=8`, tắt `--merge-empty` để audit) → `400` cặp thô (`4` cặp `0-1`/`1-0`) → hậu xử lý còn **`395` cặp** sạch |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`2,123` cặp**
  - **Luồng B (Đối thoại — `27` blocks):** `395` cặp
  - **Luồng A (Thơ kệ — `178` blocks):** `1,728` cặp (Mục 17 phần thơ: `24` cặp; 172 Bài Kệ: `1,704` cặp)
- **Tổng hợp 3 tác phẩm (toàn repo):** `957` cặp (*Sắc Tứ Bách Trượng Thanh Quy*) + `2,123` cặp (*Bàng Cư Sĩ Ngữ Lục*) + `1,029` cặp (*Bảo Vương Tam Muội Niệm Phật Trực Chỉ*) = **`4,109` cặp**
- **Tổng số câu/dòng sạch Bước 4 (`03_text_sach/`):** Hán `2,195` dòng (`03_text_sach/han.txt`), Việt `2,220` dòng (`03_text_sach/viet.txt`)
- **Số cặp khuyết vế (`MISSING`) trong thành phẩm:** `0` cặp

### Phân bố các kiểu ánh xạ (`BANGCUSINGULUC_parallel`)
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
| `1-1` | 2,016 | 95.0% |
| `1-2` | 42 | 2.0% |
| `2-1` | 30 | 1.4% |
| `2-2` | 18 | 0.8% |
| `1-3` | 5 | 0.2% |
| `2-3` | 4 | 0.2% |
| `3-3` | 3 | 0.1% |
| `3-1` | 2 | 0.1% |
| `5-1` | 1 | 0.0% |
| `3-2` | 1 | 0.0% |
| `1-4` | 1 | 0.0% |

---

## 3. Audit Độc lập & Hậu xử lý
- **Đối chiếu chữ Hán thơ Vi vs Zh (`han_diff_warnings.json`):** `difflib.SequenceMatcher` trên `178` bài (chỉ audit, giữ nguyên chữ gốc): khớp 100% = `81`, có dị thể/khác biệt = `97`, không tìm thấy = `0`.
- **Kiểm tra phủ & bất đối xứng đối thoại (`dialogue_coverage_audit.json`):** phạm vi tỷ lệ Việt/Hán Tukey IQR bình thường `[0.596, 1.336]` (trung vị `0.959`); ghi nhận `4` đoạn chỉ tồn tại đơn phương ở bản Vi hoặc bản Zh (`Đơn Hà #8`, `Bản Khê #3`, `Bà Bàng Ở Chùa`, và bài kệ `無我復無人...` trang 7 Zh).
- **Hậu xử lý Luồng B (`postprocess_audit.json`):** chuyển `400` cặp BertAlign thô → `395` cặp sạch:

| Hành động hậu xử lý | Số sự kiện |
|---|---:|
| `drop_source_truncation` | 2 |
| `merge_split_quote_with_next` | 1 |
| `drop_unmatched_omission` | 1 |
| `resplit_12_10_to_two_11` | 1 |
| `merge_continuation_with_prev` | 1 |
| `move_cross_block_intro` | 1 |

*(Chi tiết: loại `2` cặp dính vết cụt dòng trên PDF Zh ở `bcs_d02_mato` trang 1 và `bcs_d09_daiduc` trang 5; loại `1` câu Hán `1-0` ở `bcs_d13_daidongphote` do bản Việt bỏ không dịch; vá cặp ngoặc `「」` tại `bcs_d05_bachlinh`; tách lại 2 cặp `1-1` tại `bcs_d14d_mucdong`; gộp câu nối tiếp tại `bcs_d16c_cusimat`; chuyển câu dẫn `Ông bèn đọc bài kệ.` từ `bcs_d15a_giangsu` sang `bcs_d15b_ke3bai`.)*

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng (`validate_deliverables`)
- **Trạng thái:** **`PASS`**
- File TSV (`2,123` dòng) và file XLSX (`2,123` dòng, sheet `DONG_HANG`, cột `['Hán', 'Việt']`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\t`/`\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
- **Đối chiếu tối thiểu 5 trang PDF gốc vs text sạch (`HUONG_DAN.docx`):** Vi: tr. [21, 81, 120, 142, 203] — Khớp 5/5; Zh: tr. [4, 10, 15, 20, 25] — Khớp 5/5 (tr. 15 Zh có 1 dòng thơ cụt gốc, không ảnh hưởng vì Luồng A dùng bản Vi)
- **Chấm mẫu ngẫu nhiên phân tầng `50` cặp (`Guideline.pdf` Mục 7–8):**
  - **Trước hậu xử lý (mẫu `seed=42`):** `OK=49`, `OMISSION=1`, `ADDITION=0`, `MISSING=0` → Tổng lỗi `1/50` (**`2.0%`** — lưu trữ đối chứng tại `benchmark/manual_audit/before_fix/bangcusi_50_pairs.tsv`).
  - **Xác nhận lại sau sửa trên mẫu `seed=42`:** `OK=50`, `OMISSION=0`, `ADDITION=0`, `MISSING=0` → Tổng lỗi `0/50` (**`0.0%`**). Đã chuyển 'Ông bèn đọc bài kệ.' từ bcs_d15a_giangsu sang bcs_d15b_ke3bai khớp với '士有偈曰：' (lỗi lệch ranh giới = 0; cụm '了事凡夫' do dịch giả gốc rút gọn khi chuyển thơ 5 chữ).
  - **Đánh giá lại trên mẫu mới độc lập (`seed=2026`, `50` cặp sau hậu xử lý):** `OK=47`, `OMISSION=2`, `ADDITION=1`, `MISSING=0` → Tổng lỗi `3/50` (**`6.0%`** — lưu trữ tại `benchmark/manual_audit/independent_after_fix/bangcusi_50_pairs.tsv`).

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Block | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
| `d00_tieutruyen` (`Vi:6\|Zh:1-7`) | `1-1` | 襄州居士龐蘊，字道玄，衡州衡陽縣人也。 | Nhượng Châu cư sĩ Bàng Uẩn tên tự Đạo Huyền là người huyện Hành Dương, Hành Châu. |
| `ke_092` (`98`) | `1-1` | 見花不識樹 | Thấy hoa chẳng thấy thụ |
| `ke_172` (`204-205`) | `1-1` | 共護無生國 | Cùng nhau hỗ trợ nước vô sinh. |
