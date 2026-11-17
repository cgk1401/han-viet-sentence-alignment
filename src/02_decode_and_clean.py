"""
src/02_decode_and_clean.py
--------------------------
Bước 2 trong Pipeline Dóng hàng Hán - Việt:
1. Đọc raw text từ data_processed/01_raw_txt/
2. Quyển 5: Giải mã toàn bộ bảng mã VNI-Windows sang Unicode NFC, làm sạch header/footer, loại bỏ 'Lời bàn'.
3. Quyển 6: Sửa lỗi phông CMap (đĩ->đó, vơ->vô...), làm sạch header/footer.
4. Chuẩn hóa khoảng trắng và dấu câu cho cả 2 quyển.
5. Xuất kết quả đã giải mã sạch ra data_processed/02_decoded_txt/
"""

import sys
import time
import argparse
from pathlib import Path

# Đảm bảo import được các module trong src/utils dù chạy từ bất kỳ thư mục nào
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from utils.vni_converter import vni_to_unicode, is_vni_encoded
from utils.q6_font_corrector import correct_q6_text
from utils.text_cleaner import (
    remove_running_headers_footers,
    strip_editorial_notes,
    remove_commentary_blocks,
    normalize_vietnamese_punctuation,
    normalize_cjk_text,
)


def process_q5_text(raw_text: str) -> str:
    """
    Xử lý giải mã và làm sạch toàn bộ văn bản Quyển 5.
    """
    # Cắt bỏ các khối 'LỜI BÀN' trước khi tách trang để xử lý trọn vẹn khối vắt qua nhiều trang
    raw_text = remove_commentary_blocks(raw_text)
    pages = raw_text.split("=== TRANG ")
    cleaned_pages = []

    for page_block in pages:
        if not page_block.strip():
            continue
        # Tách số trang và nội dung
        first_line, _, content = page_block.partition("\n")
        page_num_str = first_line.replace("===", "").strip()
        banner = f"=== TRANG {page_num_str} ==="

        # 1. Xóa running headers và số trang
        cleaned = remove_running_headers_footers(content)
        # 2. Xóa các chỉ mục chú thích biên tập [1], [2]
        cleaned = strip_editorial_notes(cleaned)

        # 4. Phân biệt dòng Hán vs dòng tiếng Việt/VNI
        processed_lines = []
        for line in cleaned.splitlines():
            line_str = line.strip()
            if not line_str:
                processed_lines.append("")
                continue

            # Đếm số lượng ký tự CJK trong dòng
            cjk_count = len([ch for ch in line_str if 0x4E00 <= ord(ch) <= 0x9FFF])
            is_cjk_dominant = cjk_count > (len(line_str) * 0.3)

            if is_cjk_dominant:
                # Dòng chữ Hán: chuẩn hóa CJK
                proc_line = normalize_cjk_text(line_str)
            else:
                # Dòng tiếng Việt: chuyển đổi VNI sang Unicode
                proc_line = vni_to_unicode(line_str)
                proc_line = normalize_vietnamese_punctuation(proc_line)

            processed_lines.append(proc_line)

        page_final = banner + "\n" + "\n".join(processed_lines)
        cleaned_pages.append(page_final)

    return "\n\n".join(cleaned_pages)


def process_q6_text(raw_text: str) -> str:
    """
    Xử lý giải mã và làm sạch toàn bộ văn bản Quyển 6.
    """
    pages = raw_text.split("=== TRANG ")
    cleaned_pages = []

    for page_block in pages:
        if not page_block.strip():
            continue
        first_line, _, content = page_block.partition("\n")
        page_num_str = first_line.replace("===", "").strip()
        banner = f"=== TRANG {page_num_str} ==="

        # 1. Xóa running headers và số trang
        cleaned = remove_running_headers_footers(content)
        # 2. Xóa các chỉ mục chú thích biên tập [1], [2]
        cleaned = strip_editorial_notes(cleaned)

        # 3. Phân biệt dòng Hán vs dòng tiếng Việt
        # Gom các dòng tiếng Việt liên tiếp thành khối để ngữ cảnh sửa CMap khớp được qua ngắt dòng.
        processed_lines = []
        viet_buffer = []

        def flush_viet_buffer():
            if not viet_buffer:
                return
            block_fixed = correct_q6_text("\n".join(viet_buffer))
            for fixed_line in block_fixed.splitlines():
                processed_lines.append(normalize_vietnamese_punctuation(fixed_line))
            viet_buffer.clear()

        for line in cleaned.splitlines():
            line_str = line.strip()
            if not line_str:
                flush_viet_buffer()
                processed_lines.append("")
                continue

            cjk_count = len([ch for ch in line_str if 0x4E00 <= ord(ch) <= 0x9FFF])
            is_cjk_dominant = cjk_count > (len(line_str) * 0.3)

            if is_cjk_dominant:
                flush_viet_buffer()
                processed_lines.append(normalize_cjk_text(line_str))
            else:
                viet_buffer.append(line_str)

        flush_viet_buffer()

        page_final = banner + "\n" + "\n".join(processed_lines)
        cleaned_pages.append(page_final)

    return "\n\n".join(cleaned_pages)


def run_decoding(input_dir: Path, output_dir: Path) -> None:
    """
    Hàm thực thi Stage 2 cho cả 2 quyển.
    """
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print("STAGE 2: GIẢI MÃ BẢNG MÃ & LÀM SẠCH VĂN BẢN (DECODE & CLEAN)")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    # 1. Xử lý Quyển 5
    q5_raw_path = input_dir / "q5_raw.txt"
    q5_out_path = output_dir / "q5_decoded.txt"
    if q5_raw_path.exists():
        print("\n[*] Đang giải mã VNI & làm sạch Quyển 5...")
        with open(q5_raw_path, "r", encoding="utf-8") as f:
            q5_raw = f.read()
        q5_decoded = process_q5_text(q5_raw)
        with open(q5_out_path, "w", encoding="utf-8") as f:
            f.write(q5_decoded)
        print(f"[✓] Đã lưu Quyển 5 sạch: {q5_out_path} ({len(q5_decoded):,} ký tự)")
        
        # Hậu kiểm VNI
        vni_check = is_vni_encoded(q5_decoded)
        print(f"    -> Tự kiểm tra VNI còn sót lại: {'PHÁT HIỆN SÓT' if vni_check else 'HOÀN TOÀN SẠCH 100%'}")
    else:
        print(f"[x] Không tìm thấy file {q5_raw_path}")

    # 2. Xử lý Quyển 6
    q6_raw_path = input_dir / "q6_raw.txt"
    q6_out_path = output_dir / "q6_decoded.txt"
    if q6_raw_path.exists():
        print("\n[*] Đang sửa lỗi CMap & làm sạch Quyển 6...")
        with open(q6_raw_path, "r", encoding="utf-8") as f:
            q6_raw = f.read()
        q6_decoded = process_q6_text(q6_raw)
        with open(q6_out_path, "w", encoding="utf-8") as f:
            f.write(q6_decoded)
        print(f"[✓] Đã lưu Quyển 6 sạch: {q6_out_path} ({len(q6_decoded):,} ký tự)")
    else:
        print(f"[x] Không tìm thấy file {q6_raw_path}")

    elapsed = time.time() - start_time
    print("\n" + "=" * 70)
    print(f"HOÀN THÀNH STAGE 2 TRONG {elapsed:.2f} GIÂY")
    print("=" * 70)


def main():
    parser = argparse.ArgumentParser(description="Giải mã VNI và làm sạch văn bản Q5, Q6.")
    parser.add_argument(
        "--input_dir",
        type=str,
        default="data_processed/01_raw_txt",
        help="Thư mục chứa raw text",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default="data_processed/02_decoded_txt",
        help="Thư mục lưu text đã giải mã sạch",
    )
    args = parser.parse_args()
    run_decoding(Path(args.input_dir), Path(args.output_dir))


if __name__ == "__main__":
    main()
