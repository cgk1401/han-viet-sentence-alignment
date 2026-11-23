# Báo cáo Nghiệm thu Dóng hàng Hán – Việt (Bàng Cư Sĩ Ngữ Lục — Luồng A)
**Tác phẩm:** *Bàng Cư Sĩ Ngữ Lục* (龐居士語錄 — X69n1336 / Bản dịch Dương Đình Hỷ)  
**Phạm vi hiện tại:** Luồng A — `17. Lịch Đại Tản Văn` (phần thơ, `6` bài) & `Những Bài Kệ Của Bàng Uẩn` (`172` bài kệ)  
**Ngày xuất báo cáo:** 2026-11-23 10:00:15

---

## 1. Thông tin Nguồn dữ liệu & Công cụ Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf` (`146,751` ký tự raw) & `Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf` (`19,678` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc text layer Unicode trực tiếp; quét cảnh báo dòng cụt Zh bằng Tukey IQR (`3` dòng nghi cụt ở ngưỡng `< 228.0 pt`, nằm ở phần văn xuôi `卷上` thuộc Luồng B) |
| **Làm sạch (Bước 2)** | Bản Vi sạch (`121,628` ký tự): bỏ `5` trang bìa/mục lục, `1` dòng số trang/`Hết`, sửa `2` nhãn `Dịch : <số>`, xóa `2` số trang dính cuối dòng, làm sạch khoảng trắng trên `1,736` dòng Hán. Bản Zh sạch (`19,537` ký tự): xóa `4` byte `\x00`, bỏ `9` dòng wrapper, khử `6` tiêu đề lặp đôi |
| **Bóc tách & Tách câu (Bước 3–4)** | Bóc `178` block thơ (`6` bài Mục 17 + `172` bài kệ), `0` thiếu vế; `173` bài khớp dòng 1–1, `5` bài lệch số dòng (`ke_157, ke_162, ke_166, ke_168, ke_172`); tách `1,736` dòng Hán & `1,728` dòng Việt |
| **Đối chiếu chữ Hán Vi vs Zh (Audit)** | `difflib.SequenceMatcher` trên `178` bài (chỉ xuất log, không sửa chữ): khớp 100% = `81`, có khác biệt (dị thể/thiếu chữ) = `97`, không tìm thấy = `0` |
| **Thuật toán Gióng hàng (Bước 5)** | **DP-LexBridge** (ghép thẳng `1-1` cho `173` bài khớp dòng; DP-LexBridge tối ưu thơ cho `5` bài lệch dòng, thời gian chạy: `0.1047s`) |

---

## 2. Thống kê Kết quả Toàn văn (Luồng A)
- **Tổng số cặp song ngữ hợp lệ:** **`1,728` cặp** (Mục 17 phần thơ: `24` cặp; 172 Bài Kệ: `1,704` cặp)
- **Tổng số câu/dòng Hán sạch (`03_text_sach/han.txt`):** `1,736` dòng (`100%` câu Hán được dóng hàng)
- **Tổng số câu/dòng Việt sạch (`03_text_sach/viet.txt`):** `1,728` dòng (`100%` câu Việt được dóng hàng)
- **Số cặp khuyết vế (`MISSING`):** `0` cặp

### Phân bố các kiểu ánh xạ
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
| `1-1` | 1,720 | 99.5% |
| `2-1` | 8 | 0.5% |

---

## 3. Kết quả Tự kiểm tra Kỹ thuật (`validate_deliverables`)
- **Trạng thái:** **`PASS`**
- File TSV (`1,728` dòng) và file XLSX (`1,728` dòng, sheet `DONG_HANG`, cột `['Hán', 'Việt']`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\t`/`\n`, không gộp ô, không có công thức Excel.

---

## 4. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Block | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
| `s17_01` (tr.25) | `1-1` | 寧可饑寒死路邊 | Thà chết đói lạnh bên lề đường |
| `ke_112` (tr.118-119) | `1-1` | 心靜越諸天 | Tâm tĩnh vượt mọi mặt |
| `ke_172` (tr.204-205) | `1-1` | 共護無生國 | Cùng nhau hỗ trợ nước vô sinh. |
