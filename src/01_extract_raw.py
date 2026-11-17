"""
src/01_extract_raw.py
---------------------
Bước 1 trong Pipeline Dóng hàng Hán - Việt:
Trích xuất toàn bộ text layer thô từ các file PDF gốc bằng PyMuPDF (fitz).
Giữ nguyên layout và định dạng nguyên bản, đánh dấu từng trang bằng banner
để phục vụ truy vết (traceability) đối chiếu theo yêu cầu của Guideline.
"""

import time
import argparse
from pathlib import Path
from typing import Optional, Dict, Any
try:
    import pymupdf as fitz
except ImportError:
    import fitz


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


def run_extraction(pdf_dir: Path, output_dir: Path, max_pages: Optional[int] = None) -> Dict[str, Any]:
    """
    Hàm thực thi trích xuất cho cả 2 Quyển 5 và Quyển 6.
    """
    pdf_dir = Path(pdf_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    targets = [
        ("SacTuBachTruongThanhQuy-q5.pdf", "q5_raw.txt"),
        ("SacTuBachTruongThanhQuy-q6.pdf", "q6_raw.txt"),
    ]

    summaries = {}
    total_start = time.time()

    print("=" * 70)
    print("STAGE 1: TRÍCH XUẤT RAW TEXT TỪ PDF (PyMuPDF)")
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

    elapsed = time.time() - total_start
    print("\n" + "=" * 70)
    print(f"HOÀN THÀNH STAGE 1 TRONG {elapsed:.2f} GIÂY")
    print("=" * 70)
    for name, s in summaries.items():
        print(f"  * {name}: {s['extracted_pages']}/{s['total_pages']} trang, "
              f"{s['non_empty_pages']} trang có chữ, {s['total_characters']:,} ký tự.")

    return summaries


def main():
    parser = argparse.ArgumentParser(description="Trích xuất text layer thô từ PDF Bách Trượng Thanh Quy.")
    parser.add_argument(
        "--pdf_dir",
        type=str,
        default="01_raw_pdf",
        help="Thư mục chứa các file PDF gốc (mặc định: 01_raw_pdf)",
    )
    parser.add_argument(
        "--out_dir",
        type=str,
        default="data_processed/01_raw_txt",
        help="Thư mục lưu raw text (mặc định: data_processed/01_raw_txt)",
    )
    parser.add_argument(
        "--max_pages",
        type=int,
        default=None,
        help="Số trang tối đa cần trích xuất (mặc định: toàn bộ)",
    )

    args = parser.parse_args()
    run_extraction(Path(args.pdf_dir), Path(args.out_dir), args.max_pages)


if __name__ == "__main__":
    main()
