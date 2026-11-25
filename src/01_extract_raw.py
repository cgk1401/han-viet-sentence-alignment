"""
src/01_extract_raw.py
---------------------
Bước 1 trong Pipeline Dóng hàng Hán - Việt:
Trích xuất toàn bộ text layer thô từ các file PDF gốc bằng PyMuPDF (fitz).
Giữ nguyên layout và định dạng nguyên bản, đánh dấu từng trang bằng banner
để phục vụ truy vết (traceability) đối chiếu theo yêu cầu của Guideline.
"""

import re
import sys
import json
import time
import argparse
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple, Set
try:
    import pymupdf as fitz
except ImportError:
    import fitz


BOOK_PROFILES: Dict[str, Dict[str, Any]] = {
    "bachtruong": {
        "default_out_dir": "data_processed/01_raw_txt",
        "targets": [
            ("SacTuBachTruongThanhQuy-q5.pdf", "q5_raw.txt"),
            ("SacTuBachTruongThanhQuy-q6.pdf", "q6_raw.txt"),
        ],
    },
    "bangcusi": {
        "default_out_dir": "data_processed_bangcusi/01_raw_txt",
        "targets": [
            ("Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf", "vi_raw.txt"),
            ("Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf", "zh_raw.txt"),
        ],
    },
    "baovuong": {
        "default_out_dir": "data_processed_baovuong/01_raw_txt",
        "targets": [
            ("Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf", "vi_raw.txt"),
            ("Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf", "zh_raw.txt"),
        ],
    },
}

_ZH_PROSE_SKIP_TITLES = {
    "龐居士語錄 X69n1336",
    "龐居士語錄卷上",
    "節度使于頔編集",
    "優婆塞世燈重梓",
    "語錄",
}
_BAOVUONG_ZH_SKIP_TITLES = {
    "右",
    "刻寶王三昧念佛直指序",
    "蕅益道人智旭著",
    "寶王三昧念佛直指總目",
    "卷上",
    "卷下",
    "附真妄心勝劣圖說",
    "附破妄念佛說",
    "附真妄心境圖說",
    "真妄心境勝劣之圖",
    "寶王三昧念佛直指卷上(并序)",
    "四明鄞江沙門妙叶集",
    "寶王三昧念佛直指卷上(終)",
    "寶王三昧念佛直指卷下",
    "寶王三昧念佛直指下",
    "跋語",
}
_ZH_SENTENCE_END_CHARS = set("。！？）」』")


def scan_zh_truncation_warnings(
    pdf_path: Path,
    stop_marker: str = "龐居士詩卷中",
    start_page: int = 1,
    end_page: Optional[int] = None,
    skip_titles: Optional[Set[str]] = None,
    skip_title_regex: Optional[str] = None,
    skip_digits: bool = False,
    skip_fullwidth_space_lines: bool = False,
    extra_end_chars: str = "",
    max_ratio_of_q1: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Quét cảnh báo dòng văn xuôi nghi bị cụt chữ dựa trên ngưỡng ngoại lai Tukey IQR
    (w = x1 - x0 < Q1 - 1.5 * IQR, có thể giới hạn thêm bởi max_ratio_of_q1 * Q1).
    """
    prose_lines: List[Tuple[int, float, float, float, str]] = []
    stopped = False
    active_skip_titles = _ZH_PROSE_SKIP_TITLES if skip_titles is None else skip_titles
    title_pattern = re.compile(skip_title_regex) if skip_title_regex else None
    end_chars = _ZH_SENTENCE_END_CHARS | set(extra_end_chars)

    with fitz.open(pdf_path) as doc:
        for page_idx, page in enumerate(doc, start=1):
            if stopped:
                break
            if page_idx < start_page:
                continue
            if end_page is not None and page_idx > end_page:
                break
            page_dict = page.get_text("dict")
            for block in page_dict.get("blocks", []):
                if "lines" not in block:
                    continue
                for line in block["lines"]:
                    txt = "".join(span.get("text", "") for span in line.get("spans", [])).strip()
                    if not txt:
                        continue
                    if skip_digits and re.fullmatch(r"[0-9]+", txt):
                        continue
                    if stop_marker and stop_marker in txt:
                        stopped = True
                        break
                    x0, _, x1, _ = line["bbox"]
                    width = round(x1 - x0, 1)
                    prose_lines.append((page_idx, round(x0, 1), round(x1, 1), width, txt))
                if stopped:
                    break

    if not prose_lines:
        return {
            "pdf_name": pdf_path.name,
            "total_prose_lines": 0,
            "q1_pt": 0.0,
            "q3_pt": 0.0,
            "iqr_pt": 0.0,
            "threshold_pt": 0.0,
            "warning_count": 0,
            "warnings": [],
        }

    sorted_widths = sorted(item[3] for item in prose_lines)
    n = len(sorted_widths)
    q1 = sorted_widths[n // 4]
    q3 = sorted_widths[(3 * n) // 4]
    iqr = round(q3 - q1, 2)
    threshold = round(q1 - 1.5 * iqr, 2)
    if max_ratio_of_q1 is not None:
        threshold = round(min(threshold, max_ratio_of_q1 * q1), 2)

    warnings: List[Dict[str, Any]] = []
    for idx, (pno, x0, x1, width, txt) in enumerate(prose_lines):
        if txt in active_skip_titles:
            continue
        if title_pattern and title_pattern.search(txt):
            continue
        if skip_fullwidth_space_lines and "\u3000" in txt:
            continue
        if txt[-1] in end_chars:
            continue
        if width < threshold:
            next_line = prose_lines[idx + 1][4] if idx + 1 < len(prose_lines) else ""
            warnings.append({
                "page": pno,
                "x0": x0,
                "x1": x1,
                "width": width,
                "text": txt,
                "next_line": next_line,
            })

    return {
        "pdf_name": pdf_path.name,
        "total_prose_lines": len(prose_lines),
        "q1_pt": q1,
        "q3_pt": q3,
        "iqr_pt": iqr,
        "threshold_pt": threshold,
        "warning_count": len(warnings),
        "warnings": warnings,
    }


class RawPdfExtractor:
    """
    Trích xuất text layer thô từ file PDF theo từng trang.
    """

    def __init__(self, pdf_path: Path):
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.is_file():
            raise FileNotFoundError(f"Không tìm thấy file PDF tại: {self.pdf_path}")
        self.pages_data: Dict[int, str] = {}
        self.total_pages: int = 0
        self.non_empty_pages: int = 0
        self.total_characters: int = 0

    def extract_pages(self, max_pages: Optional[int] = None) -> Dict[int, str]:
        """
        Duyệt qua từng trang PDF và trích xuất text layer thô.
        
        :param max_pages: Số trang tối đa cần trích xuất (None = toàn bộ)
        :return: Dict với key là số trang (1-indexed), value là raw text
        """
        print(f"[*] Bắt đầu đọc PDF: {self.pdf_path.name}")
        self.pages_data = {}
        self.non_empty_pages = 0
        self.total_characters = 0

        with fitz.open(self.pdf_path) as doc:
            self.total_pages = len(doc)
            limit = self.total_pages if max_pages is None else min(max_pages, self.total_pages)

            for idx in range(limit):
                page_num = idx + 1
                page = doc[idx]
                try:
                    text = page.get_text("text") or ""
                except Exception as e:
                    print(f"[!] Cảnh báo trang {page_num}: Lỗi khi get_text ({e})")
                    text = ""

                self.pages_data[page_num] = text
                char_count = len(text)
                self.total_characters += char_count
                if char_count > 0:
                    self.non_empty_pages += 1

        print(f"[✓] Đã trích xuất xong {limit}/{self.total_pages} trang "
              f"({self.non_empty_pages} trang có text, {self.total_characters:,} ký tự)")
        return self.pages_data

    def save_to_disk(self, output_file: Path) -> Path:
        """
        Ghi toàn bộ nội dung thô ra file .txt với banner định vị từng trang.
        """
        output_file = Path(output_file)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        lines = []
        for page_num in sorted(self.pages_data.keys()):
            banner = f"=== TRANG {page_num} ==="
            lines.append(banner)
            lines.append(self.pages_data[page_num])
            lines.append("")  # Dòng trống ngăn cách giữa các trang

        content = "\n".join(lines)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(content)

        file_size_kb = output_file.stat().st_size / 1024
        print(f"[✓] Đã lưu dữ liệu thô: {output_file} ({file_size_kb:.1f} KB)")
        return output_file

    def get_summary(self) -> Dict[str, Any]:
        """
        Trả về tóm tắt thông số trích xuất.
        """
        return {
            "file_name": self.pdf_path.name,
            "total_pages": self.total_pages,
            "extracted_pages": len(self.pages_data),
            "non_empty_pages": self.non_empty_pages,
            "total_characters": self.total_characters,
        }


def run_extraction(
    pdf_dir: Path,
    output_dir: Path,
    max_pages: Optional[int] = None,
    book: str = "bachtruong",
) -> Dict[str, Any]:
    """
    Hàm thực thi trích xuất raw text cho toàn bộ file PDF thuộc profile sách đã chọn.
    """
    if book not in BOOK_PROFILES:
        raise ValueError(f"Book profile không hợp lệ: {book}. Chọn từ: {list(BOOK_PROFILES)}")

    pdf_dir = Path(pdf_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    targets = BOOK_PROFILES[book]["targets"]

    summaries = {}
    total_start = time.time()

    print("=" * 70)
    print(f"STAGE 1: TRÍCH XUẤT RAW TEXT TỪ PDF (PyMuPDF) [book={book}]")
    print(f"Thư mục nguồn PDF:   {pdf_dir}")
    print(f"Thư mục lưu kết quả: {output_dir}")
    print("=" * 70)

    for pdf_name, out_name in targets:
        pdf_file = pdf_dir / pdf_name
        out_file = output_dir / out_name

        if not pdf_file.exists():
            print(f"[x] LỖI: Không tìm thấy file {pdf_file}")
            continue

        print(f"\n--- Xử lý: {pdf_name} ---")
        extractor = RawPdfExtractor(pdf_file)
        extractor.extract_pages(max_pages=max_pages)
        extractor.save_to_disk(out_file)
        summaries[pdf_name] = extractor.get_summary()

    warn_report: Optional[Dict[str, Any]] = None
    if book == "bangcusi":
        zh_pdf = pdf_dir / "Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf"
        if zh_pdf.exists():
            warn_report = scan_zh_truncation_warnings(zh_pdf)
    elif book == "baovuong":
        zh_pdf = pdf_dir / "Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf"
        if zh_pdf.exists():
            warn_report = scan_zh_truncation_warnings(
                zh_pdf,
                stop_marker="",
                start_page=6,
                end_page=48,
                skip_titles=_BAOVUONG_ZH_SKIP_TITLES,
                skip_title_regex=r"第[一二三四五六七八九十]+$",
                skip_digits=True,
                skip_fullwidth_space_lines=True,
                extra_end_chars="):：",
                max_ratio_of_q1=0.75,
            )

    if warn_report is not None:
        warn_path = output_dir / "zh_truncation_warnings.json"
        warn_path.write_text(json.dumps(warn_report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"\n[!] Quét dòng cụt văn xuôi Zh: phát hiện {warn_report['warning_count']} dòng nghi cụt "
            f"(ngưỡng < {warn_report['threshold_pt']} pt; "
            f"Q1={warn_report['q1_pt']}, Q3={warn_report['q3_pt']}, IQR={warn_report['iqr_pt']})"
        )
        print(f"    -> Đã lưu log: {warn_path}")

    elapsed = time.time() - total_start
    print("\n" + "=" * 70)
    print(f"HOÀN THÀNH STAGE 1 TRONG {elapsed:.2f} GIÂY")
    print("=" * 70)
    for name, s in summaries.items():
        print(f"  * {name}: {s['extracted_pages']}/{s['total_pages']} trang, "
              f"{s['non_empty_pages']} trang có chữ, {s['total_characters']:,} ký tự.")

    return summaries


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Trích xuất text layer thô từ các file PDF gốc.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần xử lý (mặc định: bachtruong)",
    )
    parser.add_argument(
        "--pdf_dir",
        type=str,
        default="01_raw_pdf",
        help="Thư mục chứa các file PDF gốc (mặc định: 01_raw_pdf)",
    )
    parser.add_argument(
        "--out_dir",
        type=str,
        default=None,
        help="Thư mục lưu raw text (mặc định tự chọn theo --book)",
    )
    parser.add_argument(
        "--max_pages",
        type=int,
        default=None,
        help="Số trang tối đa cần trích xuất (mặc định: toàn bộ)",
    )

    args = parser.parse_args()
    out_dir = args.out_dir or BOOK_PROFILES[args.book]["default_out_dir"]
    run_extraction(Path(args.pdf_dir), Path(out_dir), args.max_pages, book=args.book)


if __name__ == "__main__":
    main()
