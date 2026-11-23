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

import re
import sys
import json
import time
import argparse
import unicodedata
from pathlib import Path
from typing import Any, Dict, Tuple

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

BOOK_DECODE_PROFILES: Dict[str, Dict[str, str]] = {
    "bachtruong": {
        "default_input_dir": "data_processed/01_raw_txt",
        "default_output_dir": "data_processed/02_decoded_txt",
    },
    "bangcusi": {
        "default_input_dir": "data_processed_bangcusi/01_raw_txt",
        "default_output_dir": "data_processed_bangcusi/02_decoded_txt",
    },
}

_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
_BANGCUSI_ZH_WRAPPERS = {
    "龐居士語錄 X69n1336",
    "龐居士語錄卷上",
    "節度使于頔編集",
    "優婆塞世燈重梓",
    "龐居士詩卷中",
    "龐居士詩卷下",
}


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


def _is_cjk_char(ch: str) -> bool:
    code = ord(ch)
    return (
        (0x4E00 <= code <= 0x9FFF)
        or (0x3400 <= code <= 0x4DBF)
        or (0xF900 <= code <= 0xFAFF)
    )


def _normalize_cjk_compat(text: str) -> str:
    """
    Chuẩn hóa các ký tự CJK Compatibility Ideographs (U+F900-U+FAFF) về dạng chuẩn.
    """
    if not text:
        return ""
    return "".join(
        unicodedata.normalize("NFKC", ch) if 0xF900 <= ord(ch) <= 0xFAFF else ch
        for ch in text
    )


def _dedup_zh_heading(line: str) -> str:
    """
    Khử tiêu đề bị lặp đôi dính liền trong PDF Zh (vd: '大丞相張天覺大丞相張天覺'
    hoặc '歷代讚文(并諸方拈古附)歷代讚文').
    """
    s = line.strip()
    if len(s) >= 6 and len(s) % 2 == 0:
        mid = len(s) // 2
        if s[:mid] == s[mid:]:
            return s[:mid]
    return re.sub(r"^([^\s()（）]{3,})\(([^)]+)\)\1$", r"\1(\2)", s)


def process_bangcusi_vi_text(raw_text: str) -> Tuple[str, Dict[str, int]]:
    """
    Làm sạch văn bản bản Việt của Bàng Cư Sĩ Ngữ Lục:
    - Bỏ trang bìa/mục lục (trang 1-5 và phần mục lục trước '---o0o---' ở trang 6).
    - Xóa dòng chỉ chứa số trang, chữ 'Hết', ký tự điều khiển.
    - Chuẩn hóa nhãn 'Dịch : <số>' -> 'Dịch:'.
    - Xóa khoảng trắng xen giữa các chữ Hán và chuẩn hóa dấu câu tiếng Việt.
    """
    ctrl_removed = len(_XML_CTRL_RE.findall(raw_text))
    cleaned_raw = unicodedata.normalize("NFC", _XML_CTRL_RE.sub("", raw_text))
    pages = cleaned_raw.split("=== TRANG ")

    cleaned_pages = []
    stats = {
        "ctrl_chars_removed": ctrl_removed,
        "skipped_front_pages": 0,
        "dropped_page_nums_or_end": 0,
        "cleaned_dich_labels": 0,
        "inline_page_nums_stripped": 0,
        "cjk_lines_cleaned": 0,
    }

    for page_block in pages:
        if not page_block.strip():
            continue
        first_line, _, content = page_block.partition("\n")
        page_num_str = first_line.replace("===", "").strip()
        try:
            page_num = int(page_num_str)
        except ValueError:
            page_num = 0

        if 1 <= page_num <= 5:
            stats["skipped_front_pages"] += 1
            continue

        if page_num == 6:
            parts = re.split(r"^\s*---o0o---\s*$", content, maxsplit=1, flags=re.MULTILINE)
            if len(parts) == 2:
                content = parts[1]

        banner = f"=== TRANG {page_num_str} ==="
        processed_lines = []
        for line in content.splitlines():
            line_str = line.strip()
            if not line_str:
                processed_lines.append("")
                continue

            if re.match(r"^\d+$", line_str) or line_str.lower() == "hết":
                stats["dropped_page_nums_or_end"] += 1
                continue

            if re.match(r"^-{2,}\s*o0o\s*-{2,}$", line_str, re.IGNORECASE):
                processed_lines.append("---o0o---")
                continue

            if re.match(r"^Dịch\s*[:：]\s*\d*\s*$", line_str, re.IGNORECASE):
                if re.search(r"\d", line_str):
                    stats["cleaned_dich_labels"] += 1
                processed_lines.append("Dịch:")
                continue

            cjk_count = sum(1 for ch in line_str if _is_cjk_char(ch))
            if cjk_count > len(line_str) * 0.3:
                proc_line = normalize_cjk_text(_normalize_cjk_compat(line_str)).strip()
                # Xóa số trang in cũ dính cuối dòng chữ Hán (vd: '賣君髻中珠 152')
                no_page = re.sub(r"\s+\d{1,3}$", "", proc_line)
                if no_page != proc_line:
                    stats["inline_page_nums_stripped"] += 1
                # Xóa khoảng trắng dư quanh dấu ngoặc trong dòng chữ Hán (vd: '花蘭(一作爛)  變成香')
                proc_line = re.sub(r"\s+", "", no_page)
                if proc_line != line_str:
                    stats["cjk_lines_cleaned"] += 1
            else:
                proc_line = normalize_vietnamese_punctuation(unicodedata.normalize("NFC", line_str))
                # Xóa số trang in cũ dính cuối dòng tiếng Việt sau dấu kết câu (vd: 'Vô tâm tự độ ách. 68')
                no_page = re.sub(r"(?<=[.!?])\s+\d{1,3}$", "", proc_line)
                if no_page != proc_line:
                    stats["inline_page_nums_stripped"] += 1
                    proc_line = no_page

            processed_lines.append(proc_line)

        page_body = re.sub(r"\n{3,}", "\n\n", "\n".join(processed_lines)).strip()
        cleaned_pages.append(f"{banner}\n{page_body}" if page_body else banner)

    return "\n\n".join(cleaned_pages) + "\n", stats


def process_bangcusi_zh_text(raw_text: str) -> Tuple[str, Dict[str, int]]:
    """
    Làm sạch văn bản bản Hán của Bàng Cư Sĩ Ngữ Lục:
    - Xóa ký tự điều khiển (bao gồm byte NUL \\x00).
    - Bỏ các dòng wrapper đầu/cuối quyển.
    - Khử các tiêu đề bị lặp đôi dính liền.
    """
    ctrl_removed = len(_XML_CTRL_RE.findall(raw_text))
    cleaned_raw = unicodedata.normalize("NFC", _XML_CTRL_RE.sub("", raw_text))
    pages = cleaned_raw.split("=== TRANG ")

    cleaned_pages = []
    stats = {
        "ctrl_chars_removed": ctrl_removed,
        "dropped_wrappers": 0,
        "deduped_headings": 0,
    }

    for page_block in pages:
        if not page_block.strip():
            continue
        first_line, _, content = page_block.partition("\n")
        page_num_str = first_line.replace("===", "").strip()
        banner = f"=== TRANG {page_num_str} ==="

        processed_lines = []
        for line in content.splitlines():
            s = _normalize_cjk_compat(line.strip())
            if not s:
                processed_lines.append("")
                continue
            if s in _BANGCUSI_ZH_WRAPPERS:
                stats["dropped_wrappers"] += 1
                continue
            deduped = _dedup_zh_heading(s)
            if deduped != s:
                stats["deduped_headings"] += 1
            proc_line = normalize_cjk_text(deduped).strip()
            processed_lines.append(proc_line)

        page_body = re.sub(r"\n{3,}", "\n\n", "\n".join(processed_lines)).strip()
        cleaned_pages.append(f"{banner}\n{page_body}" if page_body else banner)

    return "\n\n".join(cleaned_pages) + "\n", stats


def _run_bachtruong_decoding(input_dir: Path, output_dir: Path) -> None:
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


def _run_bangcusi_decoding(input_dir: Path, output_dir: Path) -> None:
    vi_stats: Dict[str, int] = {}
    zh_stats: Dict[str, int] = {}

    vi_raw_path = input_dir / "vi_raw.txt"
    vi_out_path = output_dir / "vi_decoded.txt"
    if vi_raw_path.exists():
        print("\n[*] Đang làm sạch bản Việt (Bàng Cư Sĩ Ngữ Lục)...")
        vi_raw = vi_raw_path.read_text(encoding="utf-8")
        vi_decoded, vi_stats = process_bangcusi_vi_text(vi_raw)
        vi_out_path.write_text(vi_decoded, encoding="utf-8")
        print(f"[✓] Đã lưu bản Việt sạch: {vi_out_path} ({len(vi_decoded):,} ký tự)")
        print(
            f"    -> Bỏ {vi_stats['skipped_front_pages']} trang bìa/mục lục, "
            f"{vi_stats['dropped_page_nums_or_end']} dòng số trang/'Hết', "
            f"sửa {vi_stats['cleaned_dich_labels']} nhãn 'Dịch : <số>', "
            f"xóa {vi_stats['inline_page_nums_stripped']} số trang dính cuối dòng, "
            f"làm sạch khoảng trắng trên {vi_stats['cjk_lines_cleaned']} dòng Hán."
        )
    else:
        print(f"[x] Không tìm thấy file {vi_raw_path}")

    zh_raw_path = input_dir / "zh_raw.txt"
    zh_out_path = output_dir / "zh_decoded.txt"
    if zh_raw_path.exists():
        print("\n[*] Đang làm sạch bản Hán (Bàng Cư Sĩ Ngữ Lục)...")
        zh_raw = zh_raw_path.read_text(encoding="utf-8")
        zh_decoded, zh_stats = process_bangcusi_zh_text(zh_raw)
        zh_out_path.write_text(zh_decoded, encoding="utf-8")
        print(f"[✓] Đã lưu bản Hán sạch:  {zh_out_path} ({len(zh_decoded):,} ký tự)")
        print(
            f"    -> Xóa {zh_stats['ctrl_chars_removed']} ký tự điều khiển (\\x00), "
            f"bỏ {zh_stats['dropped_wrappers']} dòng wrapper, "
            f"khử {zh_stats['deduped_headings']} tiêu đề lặp đôi."
        )
    else:
        print(f"[x] Không tìm thấy file {zh_raw_path}")

    stats_path = output_dir / "decode_stats.json"
    stats_path.write_text(
        json.dumps({"vi": vi_stats, "zh": zh_stats}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[✓] Đã lưu thống kê làm sạch: {stats_path}")


def run_decoding(input_dir: Path, output_dir: Path, book: str = "bachtruong") -> None:
    """
    Hàm thực thi Stage 2 theo bộ sách đã chọn.
    """
    if book not in BOOK_DECODE_PROFILES:
        raise ValueError(f"Book profile không hợp lệ: {book}. Chọn từ: {list(BOOK_DECODE_PROFILES)}")

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print(f"STAGE 2: GIẢI MÃ BẢNG MÃ & LÀM SẠCH VĂN BẢN [book={book}]")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    if book == "bachtruong":
        _run_bachtruong_decoding(input_dir, output_dir)
    else:
        _run_bangcusi_decoding(input_dir, output_dir)

    elapsed = time.time() - start_time
    print("\n" + "=" * 70)
    print(f"HOÀN THÀNH STAGE 2 TRONG {elapsed:.2f} GIÂY")
    print("=" * 70)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Giải mã bảng mã và làm sạch văn bản theo bộ sách.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_DECODE_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần xử lý (mặc định: bachtruong)",
    )
    parser.add_argument(
        "--input_dir",
        type=str,
        default=None,
        help="Thư mục chứa raw text (mặc định tự chọn theo --book)",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default=None,
        help="Thư mục lưu text đã làm sạch (mặc định tự chọn theo --book)",
    )
    args = parser.parse_args()
    profile = BOOK_DECODE_PROFILES[args.book]
    input_dir = args.input_dir or profile["default_input_dir"]
    output_dir = args.output_dir or profile["default_output_dir"]
    run_decoding(Path(input_dir), Path(output_dir), book=args.book)


if __name__ == "__main__":
    main()
