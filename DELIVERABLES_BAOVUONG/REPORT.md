# Báo cáo Nghiệm thu Dóng hàng Hán – Việt (Bảo Vương Tam Muội Niệm Phật Trực Chỉ)
**Tác phẩm:** *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (寶王三昧念佛直指 — CBETA `T47n1974` / Bản dịch Minh Chánh)  
**Phạm vi:** Toàn bộ `25` mục song ngữ khớp tuyến tính (`S01`–`S25`, tách tinh thành `30` Section Blocks: `28` prose + `1` mantra + `1` gatha)  
**Ngày xuất báo cáo:** 2026-11-28 17:10:08

---

## 1. Thông tin Nguồn dữ liệu & Quy trình Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` (`127` trang, `205,439` ký tự raw) & `Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` (`50` trang, `47,575` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc text layer Unicode NFC chuẩn; quét cảnh báo dòng cụt Zh bằng Tukey IQR (`0` dòng cụt ở ngưỡng `< 322.65 pt`, `Q1=430.2`) |
| **Làm sạch (Bước 2)** | Bản Vi sạch (`176,166` ký tự): bỏ `5` trang đầu, `12` trang cuối (Phụ lục 2–3, Chú thích, Hồi hướng), `110` dòng số trang, `3` dòng chữ ký, xóa `25` chú thích `(1)`..`(24)`/`(8a)`, sửa `1` lỗi dấu câu kép. Bản Zh sạch (`44,029` ký tự): bỏ `5` trang đầu (gồm bài tựa 1 không dịch), `1` trang đồ hình (`附真妄心境圖說`), `2` trang cuối CBETA, `42` dòng số trang, `7` dòng wrapper, xóa `1` chú âm nhỏ `(與奈同音)` |
| **Bóc tách & Tách câu (Bước 3–4)** | `30` blocks (`0` thiếu vế), phủ **`100.0%`** thân bài CJK (`36,160/36,160` chữ Hán); tách `1,612` câu Hán / `1,160` câu Việt (`0` câu rỗng, `0` vỡ ngoặc, `0` mảnh quá ngắn; bảo toàn tổ tự thức `[土*此]`, tách 2 vế thần chú `bv_s14b_mantra`, 16 câu kệ `bv_s24b_gatha`, và 4 danh sách 10 điều `bv_s19`) |
| **Gióng hàng & Hậu xử lý (Bước 5)** | **BertAlign (LaBSE)** trên GPU T4 Colab (`max_align=8`, tắt `--merge-empty`; ghép thẳng `1-1` cho `mantra`/`gatha`) → `1,040` cặp thô (`6` cặp `1-0`, `0` cặp `0-1`) → hậu xử lý còn **`1,029` cặp** sạch |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`1,029` cặp**
  - **Văn xuôi (`prose` — `28` blocks):** `1,011` cặp
  - **Thần chú (`mantra` — `1` block):** `2` cặp
  - **Kệ hồi hướng (`gatha` — `1` block):** `16` cặp
- **Tổng hợp 3 tác phẩm (toàn repo):** `957` cặp (*Sắc Tứ Bách Trượng Thanh Quy*) + `2,123` cặp (*Bàng Cư Sĩ Ngữ Lục*) + `1,029` cặp (*Bảo Vương Tam Muội Niệm Phật Trực Chỉ*) = **`4,109` cặp**
- **Tổng số câu sạch Bước 4 (`03_text_sach/`):** Hán `1,612` dòng (`03_text_sach/han.txt`), Việt `1,160` dòng (`03_text_sach/viet.txt`)
- **Số cặp khuyết vế (`MISSING`) trong thành phẩm:** `0` cặp

### Phân bố các kiểu ánh xạ (`BAOVUONGTAMMUOI_parallel`)
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
| `1-1` | 584 | 56.8% |
| `2-1` | 229 | 22.3% |
| `3-1` | 61 | 5.9% |
| `1-2` | 52 | 5.1% |
| `2-2` | 41 | 4.0% |
| `4-1` | 19 | 1.8% |
| `3-2` | 13 | 1.3% |
| `5-1` | 12 | 1.2% |
| `2-3` | 4 | 0.4% |
| `6-1` | 4 | 0.4% |
| `1-3` | 3 | 0.3% |
| `5-2` | 2 | 0.2% |
| `3-3` | 1 | 0.1% |
| `2-4` | 1 | 0.1% |
| `4-3` | 1 | 0.1% |
| `6-2` | 1 | 0.1% |
| `4-2` | 1 | 0.1% |

---

## 3. Audit Độc lập & Hậu xử lý
- **Kiểm tra độ phủ & tỷ lệ block (`section_coverage_audit.json`):** phạm vi tỷ lệ từ Việt / chữ Hán Tukey IQR `[0.909, 1.181]` (trung vị `1.054`); phát hiện `2` block ngoại lai hợp lệ là `bv_s09a` (`0.825`, do bản Việt lược dịch đoạn công án Thiền) và `bv_s23` (`1.265`, do mật độ danh hiệu chư Tổ phiên âm).
- **Kiểm toán phủ câu 100% (`postprocess_audit.json`):**
  - Tiếng Việt: **`1,160/1,160`** câu (`100%`).
  - Hán văn: **`1,598`** câu giữ lại + **`14`** câu khuyết dịch = **`1,612/1,612`** câu (`100%`).
- **Chi tiết hậu xử lý (`10 sự kiện`):**

| Hành động hậu xử lý | Số sự kiện |
|---|---:|
| `merge_cross_clause_boundary` | 5 |
| `rebalance_boundary_and_absorb_10` | 1 |
| `trim_untranslated_koan_and_rebalance` | 1 |
| `trim_untranslated_clause` | 2 |
| `drop_unmatched_omission` | 1 |

*(Chi tiết: tái cân bằng ranh giới `H[71]` & thu nạp `1-0` `H[74]` tại `bv_s06`; chuyển `H[45]` về cặp dịch tương ứng & loại `10` câu công án Thiền khuyết dịch `H[47..56]` tại `bv_s09a`; gộp `5` cặp vắt mệnh đề thành `2-2`/`3-2` tại `bv_s01`, `bv_s14a`, `bv_s16`, `bv_s17` và `bv_s24a`; loại câu Hán khuyết dịch `H[30]` tại `bv_s19`, `H[57,58]` và `H[72]` tại `bv_s25`.)*

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng (`validate_deliverables`)
- **Trạng thái:** **`PASS`**
- File TSV (`1,029` dòng) và file XLSX (`1,029` dòng, sheet `DONG_HANG`, cột `['Hán', 'Việt']`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\t`/`\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
- **Đối chiếu tối thiểu 5 trang PDF gốc vs text sạch (`HUONG_DAN.docx`):** Vi: tr. [6, 31, 61, 81, 101] — Khớp 5/5; Zh: tr. [6, 17, 23, 32, 47] — Khớp 5/5
- **Chấm mẫu ngẫu nhiên phân tầng `50` cặp (`Guideline.pdf` Mục 7–8):**
  - **Trước hậu xử lý (mẫu `seed=42`):** `OK=47`, `OMISSION=3`, `ADDITION=0`, `MISSING=0` → Tổng lỗi `3/50` (**`6.0%`** — lưu trữ đối chứng tại `benchmark/manual_audit/before_fix/baovuong_50_pairs.tsv`).
  - **Xác nhận lại sau sửa trên mẫu `seed=42`:** `OK=50`, `OMISSION=0`, `ADDITION=0`, `MISSING=0` → Tổng lỗi `0/50` (**`0.0%`**). Đã sửa toàn bộ 3 điểm vắt mệnh đề (bv_s01, bv_s14a, bv_s16) trong src/aligners/postprocess_baovuong.py (1,040 -> 1,029 cặp).
  - **Đánh giá lại trên mẫu mới độc lập (`seed=2026`, `50` cặp sau hậu xử lý):** `OK=47`, `OMISSION=1`, `ADDITION=2`, `MISSING=0` → Tổng lỗi `3/50` (**`6.0%`** — lưu trữ tại `benchmark/manual_audit/independent_after_fix/baovuong_50_pairs.tsv`).

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Block | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
| `bv_s01` (`Vi:6-7\|Zh:6`) | `1-1` | 夫念佛三昧名為如來勝異方便，凡聖均收、利鈍悉被，以一念頓歸佛海，可謂至圓至頓第一了義者也。 | Niệm Phật Tam Muội là phương tiện dễ dàng nhứt, nhiếp cả phàm Thánh, lợi độn gồm thâu, đệ nhứt liễu nghĩa, chí viên chí đốn, khi được nhứt niệm là thẳng vào Phật hải. |
| `bv_s15` (`Vi:64-67\|Zh:28-29`) | `1-1` | 如上所述依正二境乃至精進雖皆圓妙，悉是求生之方，未為正行。 | Như trên đã nói về y chánh báo hai cảnh giới cho đến phần tinh tấn đều là vi diệu, đều là phương tiện cầu được vãng sanh, nhưng chưa phải là chánh hạnh. |
| `bv_s25` (`Vi:111-115\|Zh:46-48`) | `1-1` | 時洪武乙亥九月二十日書附。 | (Hồng Võ ngày 23 tháng chín năm Ất Hợi. Cẩn bút) |
