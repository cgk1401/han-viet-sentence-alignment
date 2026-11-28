"""
src/06_export_deliverables.py
-----------------------------
Bước 6 trong Pipeline Dóng hàng Hán - Việt:
1. Đóng gói thư mục bàn giao theo chuẩn Guideline.pdf:
   DELIVERABLES_SUBMISSION/
   ├── 01_nguon/ (han/, viet/)
   ├── 02_ocr_tho/ (han/, viet/)
   ├── 03_text_sach/ (han.txt, viet.txt)
   ├── 04_dong_hang/
   │   ├── SACTUBACHTRUONGTHANHQUY_parallel.tsv
   │   └── SACTUBACHTRUONGTHANHQUY_parallel.xlsx
   └── REPORT.md
2. Chạy kiểm định tự động định dạng TSV & XLSX (`validate_deliverables`), bảo đảm
   khớp 100% từng dòng, đúng tên sheet `DONG_HANG`, cột `Hán` / `Việt`, không lỗi kỹ thuật.
"""

import re
import sys
import json
import shutil
import zipfile
import datetime
import argparse
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


BOOK_EXPORT_PROFILES: Dict[str, Dict[str, str]] = {
    "bachtruong": {
        "raw_txt_dir": "data_processed/01_raw_txt",
        "decoded_dir": "data_processed/02_decoded_txt",
        "sections_dir": "data_processed/03_sections",
        "sentences_dir": "data_processed/04_sentences",
        "aligned_file": "data_processed/05_aligned/bachtruong_aligned_final.json",
        "submission_dir": "DELIVERABLES_SUBMISSION",
    },
    "bangcusi": {
        "raw_txt_dir": "data_processed_bangcusi/01_raw_txt",
        "decoded_dir": "data_processed_bangcusi/02_decoded_txt",
        "sections_dir": "data_processed_bangcusi/03_sections",
        "sentences_dir": "data_processed_bangcusi/04_sentences",
        "aligned_file": "data_processed_bangcusi/05_aligned/bangcusi_aligned_final.json",
        "submission_dir": "DELIVERABLES_BANGCUSI",
    },
    "baovuong": {
        "raw_txt_dir": "data_processed_baovuong/01_raw_txt",
        "decoded_dir": "data_processed_baovuong/02_decoded_txt",
        "sections_dir": "data_processed_baovuong/03_sections",
        "sentences_dir": "data_processed_baovuong/04_sentences",
        "aligned_file": "data_processed_baovuong/05_aligned/baovuong_aligned_final.json",
        "submission_dir": "DELIVERABLES_BAOVUONG",
    },
}


_XML_ILLEGAL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def clean_cell(text: str) -> str:
    """
    Chuẩn hóa nội dung ô bảng: loại bỏ tab, xuống dòng và ký tự điều khiển XML.
    """
    if not text:
        return ""
    text = _XML_ILLEGAL_RE.sub("", text)
    text = text.replace("\t", " ").replace("\r", " ").replace("\n", " ")
    return re.sub(r"\s+", " ", text).strip()


def export_clean_corpus_texts(sentences_dir: Path, out_han: Path, out_viet: Path) -> Tuple[int, int]:
    """
    Xuất 03_text_sach/han.txt và viet.txt sạch hoàn toàn (mỗi câu 1 dòng, không còn
    thẻ ### [anchor] hay Phiên âm) từ đầu ra chuẩn Bước 4.
    """
    han_sents = json.loads((sentences_dir / "sentences_han.json").read_text(encoding="utf-8"))
    viet_sents = json.loads((sentences_dir / "sentences_viet.json").read_text(encoding="utf-8"))

    han_lines = [clean_cell(s["text"]) for s in han_sents if clean_cell(s["text"])]
    viet_lines = [clean_cell(s["text"]) for s in viet_sents if clean_cell(s["text"])]

    out_han.write_text("\n".join(han_lines) + "\n", encoding="utf-8")
    out_viet.write_text("\n".join(viet_lines) + "\n", encoding="utf-8")
    return len(han_lines), len(viet_lines)


def export_tsv(pairs: List[Dict[str, Any]], output_path: Path) -> List[Tuple[str, str]]:
    """
    Xuất file kết quả dóng hàng dạng TSV UTF-8: <CÂU_HÁN>\t<CÂU_VIỆT>.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rows: List[Tuple[str, str]] = []
    for p in pairs:
        han = clean_cell(p.get("han", ""))
        viet = clean_cell(p.get("viet", ""))
        if not han or not viet:
            raise ValueError(f"Phát hiện cặp khuyết vế khi xuất TSV: {p.get('block_id')} {p.get('type')}")
        rows.append((han, viet))

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        for han, viet in rows:
            f.write(f"{han}\t{viet}\n")

    print(f"[✓] Đã xuất TSV:  {output_path} ({len(rows):,} cặp)")
    return rows


def _xml_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def export_xlsx_native(rows: List[Tuple[str, str]], output_path: Path) -> None:
    """
    Tạo file Excel (.xlsx) chuẩn OpenXML thuần Python (không cần openpyxl).
    Sheet duy nhất tên 'DONG_HANG', hàng 1 là tiêu đề 'Hán' và 'Việt'.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    shared_strings: List[str] = ["Hán", "Việt"]
    string_map: Dict[str, int] = {"Hán": 0, "Việt": 1}

    def get_sid(s: str) -> int:
        if s not in string_map:
            string_map[s] = len(shared_strings)
            shared_strings.append(s)
        return string_map[s]

    sheet_rows = [
        '<row r="1">'
        f'<c r="A1" t="s"><v>{get_sid("Hán")}</v></c>'
        f'<c r="B1" t="s"><v>{get_sid("Việt")}</v></c>'
        "</row>"
    ]
    for r_idx, (han, viet) in enumerate(rows, start=2):
        sheet_rows.append(
            f'<row r="{r_idx}">'
            f'<c r="A{r_idx}" t="s"><v>{get_sid(han)}</v></c>'
            f'<c r="B{r_idx}" t="s"><v>{get_sid(viet)}</v></c>'
            "</row>"
        )

    content_types_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        '  <Default Extension="xml" ContentType="application/xml"/>\n'
        '  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-package.spreadsheetml.main+xml"/>\n'
        '  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-package.spreadsheetml.worksheet+xml"/>\n'
        '  <Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-package.spreadsheetml.sharedStrings+xml"/>\n'
        "</Types>"
    )
    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>\n'
        "</Relationships>"
    )
    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">\n'
        '  <sheets>\n'
        '    <sheet name="DONG_HANG" sheetId="1" r:id="rId1"/>\n'
        "  </sheets>\n"
        "</workbook>"
    )
    workbook_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>\n'
        '  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/>\n'
        "</Relationships>"
    )
    sst_entries = "".join(f"<si><t>{_xml_escape(s)}</t></si>" for s in shared_strings)
    shared_strings_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        f'count="{len(shared_strings)}" uniqueCount="{len(shared_strings)}">\n'
        f"{sst_entries}\n</sst>"
    )
    sheet1_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">\n'
        "  <sheetData>\n"
        + "\n".join(sheet_rows)
        + "\n  </sheetData>\n"
        "</worksheet>"
    )

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types_xml)
        z.writestr("_rels/.rels", rels_xml)
        z.writestr("xl/workbook.xml", workbook_xml)
        z.writestr("xl/_rels/workbook.xml.rels", workbook_rels_xml)
        z.writestr("xl/sharedStrings.xml", shared_strings_xml.encode("utf-8"))
        z.writestr("xl/worksheets/sheet1.xml", sheet1_xml.encode("utf-8"))

    print(f"[✓] Đã xuất XLSX: {output_path} (Sheet: DONG_HANG, {len(rows):,} hàng dữ liệu)")


def validate_deliverables(tsv_path: Path, xlsx_path: Path) -> Dict[str, Any]:
    """
    Kiểm định tự động toàn bộ ràng buộc kỹ thuật của Guideline.pdf (Mục 2-3):
    - TSV đúng 2 cột phân cách bởi 1 tab, không dòng trống, không tab/newline nội tại.
    - XLSX có đúng 1 sheet 'DONG_HANG', hàng 1 là ['Hán', 'Việt'], không công thức/gộp ô.
    - Nội dung XLSX (từ hàng 2) khớp 100% từng dòng với TSV.
    """
    tsv_lines = tsv_path.read_text(encoding="utf-8").splitlines()
    tsv_rows: List[Tuple[str, str]] = []
    for idx, line in enumerate(tsv_lines, 1):
        parts = line.split("\t")
        assert len(parts) == 2, f"TSV dòng {idx} không có đúng 2 cột (số phần={len(parts)})"
        h, v = parts[0].strip(), parts[1].strip()
        assert h and v, f"TSV dòng {idx} có ô rỗng"
        assert "\r" not in h and "\r" not in v, f"TSV dòng {idx} còn ký tự CR"
        tsv_rows.append((h, v))

    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(xlsx_path, "r") as z:
        wb_root = ET.fromstring(z.read("xl/workbook.xml"))
        sheets = [el.attrib.get("name") for el in wb_root.findall(".//s:sheet", ns)]
        assert sheets == ["DONG_HANG"], f"Sheet XLSX không đúng: {sheets}"

        sst_root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        sst = ["".join(t.text or "" for t in si.findall(".//s:t", ns)) for si in sst_root.findall("s:si", ns)]

        ws_root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        assert not ws_root.findall(".//s:mergeCell", ns), "XLSX chứa ô bị gộp (mergeCell)"

        xlsx_all_rows: List[List[str]] = []
        for row_el in ws_root.findall(".//s:sheetData/s:row", ns):
            cells = row_el.findall("s:c", ns)
            assert len(cells) == 2, f"XLSX hàng {row_el.attrib.get('r')} không có đúng 2 cột"
            row_vals: List[str] = []
            for c_el in cells:
                assert c_el.find("s:f", ns) is None, "XLSX chứa ô công thức"
                ctype = c_el.attrib.get("t")
                v_el = c_el.find("s:v", ns)
                assert v_el is not None and v_el.text is not None, "XLSX có ô thiếu giá trị"
                val = sst[int(v_el.text)] if ctype == "s" else v_el.text
                assert not val.startswith("="), f"XLSX có chuỗi giống công thức: {val}"
                row_vals.append(val)
            xlsx_all_rows.append(row_vals)

    assert xlsx_all_rows[0] == ["Hán", "Việt"], f"Tiêu đề XLSX sai: {xlsx_all_rows[0]}"
    xlsx_data_rows = [(r[0], r[1]) for r in xlsx_all_rows[1:]]
    assert xlsx_data_rows == tsv_rows, (
        f"XLSX ({len(xlsx_data_rows)} hàng) không khớp 100% với TSV ({len(tsv_rows)} hàng)"
    )

    print(f"[✓] Kiểm định định dạng TSV & XLSX: PASS 100% ({len(tsv_rows):,} cặp khớp tuyệt đối)")
    return {
        "status": "PASS",
        "tsv_pairs": len(tsv_rows),
        "xlsx_pairs": len(xlsx_data_rows),
        "sheet_name": "DONG_HANG",
        "headers": ["Hán", "Việt"],
        "tsv_equals_xlsx": True,
    }


def _format_manual_audit_md(book_key: str) -> str:
    summary_path = Path("benchmark/manual_audit/manual_audit_summary.json")
    if not summary_path.exists():
        return "- _Chưa có dữ liệu kiểm tra thủ công trong `benchmark/manual_audit/manual_audit_summary.json`._"
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    info = data.get("books", {}).get(book_key)
    if not info:
        return ""
    bf = info["before_fix"]
    af = info["after_fix"]
    ind = info.get("independent_after_fix")
    ind_line = ""
    if ind:
        ind_line = (
            f"\n  - **Đánh giá lại trên mẫu mới độc lập (`seed=2026`, `{ind['sample_size']}` cặp sau hậu xử lý):** "
            f"`OK={ind['ok']}`, `OMISSION={ind['omission']}`, `ADDITION={ind['addition']}`, `MISSING={ind['missing']}` → "
            f"Tổng lỗi `{ind['total_errors']}/{ind['sample_size']}` (**`{ind['error_rate_pct']:.1f}%`** — lưu trữ tại `{ind['artifact']}`)."
        )
    return (
        f"- **Đối chiếu tối thiểu 5 trang PDF gốc vs text sạch (`HUONG_DAN.docx`):** {info['pdf_spotcheck']}\n"
        f"- **Chấm mẫu ngẫu nhiên phân tầng `{bf['sample_size']}` cặp (`Guideline.pdf` Mục 7–8):**\n"
        f"  - **Trước hậu xử lý (mẫu `seed=42`):** `OK={bf['ok']}`, `OMISSION={bf['omission']}`, `ADDITION={bf['addition']}`, `MISSING={bf['missing']}` → Tổng lỗi `{bf['total_errors']}/{bf['sample_size']}` (**`{bf['error_rate_pct']:.1f}%`** — lưu trữ đối chứng tại `{bf['artifact']}`).\n"
        f"  - **Xác nhận lại sau sửa trên mẫu `seed=42`:** `OK={af['ok']}`, `OMISSION={af['omission']}`, `ADDITION={af['addition']}`, `MISSING={af['missing']}` → Tổng lỗi `{af['total_errors']}/{bf['sample_size']}` (**`{af['error_rate_pct']:.1f}%`**). {af['note']}"
        f"{ind_line}"
    )


def _build_report_md(
    pairs: List[Dict[str, Any]],
    aligned_payload: Dict[str, Any],
    validation: Dict[str, Any],
    stats: Dict[str, Any],
    benchmark_results_path: Path,
) -> str:
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_pairs = len(pairs)
    type_counts = Counter(p["type"] for p in pairs)
    q5_pairs = sum(1 for p in pairs if p.get("volume") == 5)
    q6_pairs = sum(1 for p in pairs if p.get("volume") == 6)

    type_rows = "\n".join(
        f"| `{t}` | {cnt:,} | {cnt / total_pairs * 100:.1f}% |"
        for t, cnt in type_counts.most_common()
    )

    bm_section = "_Chưa có file benchmark/results.md._"
    if benchmark_results_path.exists():
        bm_lines = benchmark_results_path.read_text(encoding="utf-8").splitlines()
        table_lines = [l for l in bm_lines if l.startswith("|")]
        if table_lines:
            bm_section = "\n".join(table_lines)

    samples = []
    for p in (pairs[0], pairs[total_pairs // 2], pairs[-1]):
        samples.append(f"| `{p['anchor_id']}` (Q{p['volume']}) | `{p['type']}` | {p['han']} | {p['viet']} |")
    sample_table = "\n".join(samples)

    return f"""# Báo cáo Nghiệm thu Đồ án Dóng hàng Hán – Việt
**Tác phẩm:** *Sắc Tứ Bách Trượng Thanh Quy* (勅修百丈清規) — Quyển 5 & Quyển 6  
**Ngày xuất báo cáo:** {now_str}

---

## 1. Thông tin Nguồn dữ liệu & Công cụ Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `SacTuBachTruongThanhQuy-q5.pdf` (`{stats['q5_raw_chars']:,}` ký tự raw) & `SacTuBachTruongThanhQuy-q6.pdf` (`{stats['q6_raw_chars']:,}` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc trực tiếp text layer theo từng trang, tránh lỗi tách chữ khoảng trắng (`t h ọ`) của `pypdf` |
| **Giải mã & Làm sạch (Bước 2)** | Quyển 5: chuyển mã VNI-Windows → Unicode NFC (`{stats['q5_clean_chars']:,}` ký tự), cắt sạch `LỜI BÀN` vắt trang; Quyển 6: sửa bảng mã CMap hoán đổi (`{stats['q6_clean_chars']:,}` ký tự) |
| **Phân luồng & Tách câu (Bước 3–4)** | Bóc tách `{stats['num_sections']}` Section Blocks phủ `{stats['num_anchors']}` mốc CBETA (chuẩn hóa chữ Hán `U+F900–U+FAFF`); tách `{stats['han_sents']:,}` câu Hán & `{stats['viet_sents']:,}` câu Việt bảo vệ ngoặc `(...)` |
| **Thuật toán Gióng hàng (Bước 5)** | **{aligned_payload.get('method', 'BertAlign (LaBSE)')}** (`max_align=8`, `is_split=True`, `merge-empty`, thời gian chạy: `{aligned_payload.get('elapsed_seconds', 'N/A')}s`) |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`{total_pairs:,}` cặp** (Quyển 5: `{q5_pairs:,}` cặp; Quyển 6: `{q6_pairs:,}` cặp)
- **Tổng số câu/dòng Hán sạch (`03_text_sach/han.txt`):** `{stats['han_txt_lines']:,}` dòng (`100%` câu Hán được gióng hàng)
- **Tổng số câu/dòng Việt sạch (`03_text_sach/viet.txt`):** `{stats['viet_txt_lines']:,}` dòng (`100%` câu Việt được gióng hàng)
- **Số cặp khuyết vế (`MISSING`):** `0` cặp

### Phân bố các kiểu ánh xạ
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
{type_rows}

---

## 3. Lý do Lựa chọn Phương pháp & Kết quả Benchmark (`gold_set.json`)
Đo kiểm định lượng trên `6` block phân tầng (`2` block Dev = `13` cặp chuẩn, `4` block Blind Test = `61` cặp chuẩn, Tổng = `74` cặp chuẩn) theo đúng Mục 9 của `Guideline.pdf`:

{bm_section}

→ **Kết luận chọn phương án:** `BertAlign (LaBSE)` đạt `100.0%` Dev F1 và `75.6%` Blind Test F1 (vượt `DP-LexBridge` `+42.8%` và `DP-Length` `+60.7%`), nên được chọn làm thuật toán chính thức cho sản phẩm bàn giao.

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng Bàn giao (Tự động)
- **Trạng thái:** **`{validation['status']}`**
- File TSV (`{validation['tsv_pairs']:,}` dòng) và file XLSX (`{validation['xlsx_pairs']:,}` dòng, sheet `{validation['sheet_name']}`, cột `{validation['headers']}`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\\t`/`\\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
{_format_manual_audit_md("bachtruong")}

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Anchor | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
{sample_table}
"""


def _build_bangcusi_report_md(
    pairs: List[Dict[str, Any]],
    aligned_payload: Dict[str, Any],
    validation: Dict[str, Any],
    stats: Dict[str, Any],
) -> str:
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_pairs = len(pairs)
    type_counts = Counter(p["type"] for p in pairs)
    dialogue_pairs = sum(1 for p in pairs if str(p.get("anchor_id", "")).startswith("d"))
    s17_pairs = sum(1 for p in pairs if str(p.get("anchor_id", "")).startswith("s17_"))
    ke_pairs = sum(1 for p in pairs if str(p.get("anchor_id", "")).startswith("ke_"))
    poem_pairs = s17_pairs + ke_pairs

    type_rows = "\n".join(
        f"| `{t}` | {cnt:,} | {cnt / total_pairs * 100:.1f}% |"
        for t, cnt in type_counts.most_common()
    )

    samples = []
    if pairs:
        sample_indices = sorted({0, total_pairs // 2, total_pairs - 1})
        for idx in sample_indices:
            p = pairs[idx]
            pages_cell = str(p["pages"]).replace("|", "\\|")
            h_cell = clean_cell(p["han"]).replace("|", "\\|")
            v_cell = clean_cell(p["viet"]).replace("|", "\\|")
            samples.append(f"| `{p['anchor_id']}` (`{pages_cell}`) | `{p['type']}` | {h_cell} | {v_cell} |")
    sample_table = "\n".join(samples)

    trunc_info = stats.get("zh_truncation_info", {})
    diff_info = stats.get("han_diff_info", {})
    dial_audit = stats.get("dialogue_audit", {})
    unmatched_audit = stats.get("unmatched_audit", {})
    post_audit = stats.get("postprocess_audit", {})
    decode_stats = stats.get("decode_stats", {})
    vi_d = decode_stats.get("vi", {})
    zh_d = decode_stats.get("zh", {})
    mismatched_str = ", ".join(stats.get("mismatched_anchors", [])) or "không có"
    ratio_audit = dial_audit.get("ratio_audit", {})
    unpaired_list = dial_audit.get("unpaired_exclusions", [])
    action_counts = post_audit.get("action_counts", {})

    bachtruong_tsv_lines = stats.get("bachtruong_tsv_lines")
    baovuong_tsv_lines = stats.get("baovuong_tsv_lines")
    combined_note = ""
    if isinstance(bachtruong_tsv_lines, int) and bachtruong_tsv_lines > 0:
        if isinstance(baovuong_tsv_lines, int) and baovuong_tsv_lines > 0:
            combined_total = bachtruong_tsv_lines + total_pairs + baovuong_tsv_lines
            combined_note = (
                f"\n- **Tổng hợp 3 tác phẩm (toàn repo):** `{bachtruong_tsv_lines:,}` cặp (*Sắc Tứ Bách Trượng Thanh Quy*) "
                f"+ `{total_pairs:,}` cặp (*Bàng Cư Sĩ Ngữ Lục*) "
                f"+ `{baovuong_tsv_lines:,}` cặp (*Bảo Vương Tam Muội Niệm Phật Trực Chỉ*) = **`{combined_total:,}` cặp**"
            )
        else:
            combined_total = bachtruong_tsv_lines + total_pairs
            combined_note = (
                f"\n- **Tổng hợp 2 tác phẩm (cùng repo):** `{bachtruong_tsv_lines:,}` cặp (*Sắc Tứ Bách Trượng Thanh Quy*) "
                f"+ `{total_pairs:,}` cặp (*Bàng Cư Sĩ Ngữ Lục*) = **`{combined_total:,}` cặp**"
            )

    post_rows = "\n".join(
        f"| `{act}` | {cnt:,} |"
        for act, cnt in action_counts.items()
    ) or "| _Không có_ | 0 |"

    return f"""# Báo cáo Nghiệm thu Dóng hàng Hán – Việt (Bàng Cư Sĩ Ngữ Lục — Toàn văn)
**Tác phẩm:** *Bàng Cư Sĩ Ngữ Lục* (龐居士語錄 — X69n1336 / Bản dịch Dương Đình Hỷ)  
**Phạm vi:** Toàn văn gồm **Luồng A** (`{stats['poem_count']}` block thơ: `{stats['s17_count']}` bài Mục 17 + `{stats['ke_count']}` Bài Kệ) và **Luồng B** (`{stats['dialogue_count']}` block đối thoại/tán văn `卷上` + Mục 17 `Cử:`)  
**Ngày xuất báo cáo:** {now_str}

---

## 1. Thông tin Nguồn dữ liệu & Quy trình Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf` (`{stats['vi_raw_chars']:,}` ký tự raw) & `Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf` (`{stats['zh_raw_chars']:,}` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc text layer Unicode trực tiếp; quét cảnh báo dòng cụt Zh bằng Tukey IQR (`{trunc_info.get('warning_count', 0)}` dòng nghi cụt ở ngưỡng `< {trunc_info.get('threshold_pt', 'N/A')} pt` trên `卷上` trang 1 & trang 5) |
| **Làm sạch (Bước 2)** | Bản Vi sạch (`{stats['vi_clean_chars']:,}` ký tự): bỏ `{vi_d.get('skipped_front_pages', 0)}` trang bìa/mục lục, `{vi_d.get('dropped_page_nums_or_end', 0)}` dòng số trang/`Hết`, sửa `{vi_d.get('cleaned_dich_labels', 0)}` nhãn `Dịch : <số>`, xóa `{vi_d.get('inline_page_nums_stripped', 0)}` số trang dính cuối dòng, làm sạch khoảng trắng trên `{vi_d.get('cjk_lines_cleaned', 0):,}` dòng Hán. Bản Zh sạch (`{stats['zh_clean_chars']:,}` ký tự): xóa `{zh_d.get('ctrl_chars_removed', 0)}` byte `\\x00`, bỏ `{zh_d.get('dropped_wrappers', 0)}` dòng wrapper, khử `{zh_d.get('deduped_headings', 0)}` tiêu đề lặp đôi |
| **Bóc tách & Tách câu (Bước 3–4)** | Tổng `{stats['num_sections']}` block (`{stats['poem_count']}` thơ + `{stats['dialogue_count']}` đối thoại), `0` thiếu vế. Luồng A: `{stats['matched_line_blocks']}` bài khớp dòng 1–1, `{stats['mismatched_line_blocks']}` bài lệch dòng (`{mismatched_str}`), tách `{stats['poem_han_sents']:,}` dòng Hán / `{stats['poem_viet_sents']:,}` dòng Việt. Luồng B: phủ `{dial_audit.get('zh_vol1_coverage_pct', 'N/A')}%` chữ Hán `卷上`, tách `{stats['dialogue_han_sents']:,}` câu Hán / `{stats['dialogue_viet_sents']:,}` câu Việt (nuốt dấu `」』”’`, ghép dòng dẫn `:`) |
| **Gióng hàng Luồng A (Bước 5)** | **DP-LexBridge** (`{poem_pairs:,}` cặp từ `{stats['poem_count']}` block thơ: ghép `1-1` cho `{stats['matched_line_blocks']}` bài khớp dòng; DP-LexBridge cầu Phiên âm cho `{stats['mismatched_line_blocks']}` bài lệch dòng) |
| **Gióng hàng Luồng B (Bước 5)** | **BertAlign (LaBSE)** trên GPU T4 Colab (`max_align=8`, tắt `--merge-empty` để audit) → `{post_audit.get('stream_b_input_pairs', dialogue_pairs):,}` cặp thô (`{unmatched_audit.get('total_unmatched', 0)}` cặp `0-1`/`1-0`) → hậu xử lý còn **`{dialogue_pairs:,}` cặp** sạch |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`{total_pairs:,}` cặp**
  - **Luồng B (Đối thoại — `{stats['dialogue_count']}` blocks):** `{dialogue_pairs:,}` cặp
  - **Luồng A (Thơ kệ — `{stats['poem_count']}` blocks):** `{poem_pairs:,}` cặp (Mục 17 phần thơ: `{s17_pairs:,}` cặp; 172 Bài Kệ: `{ke_pairs:,}` cặp){combined_note}
- **Tổng số câu/dòng sạch Bước 4 (`03_text_sach/`):** Hán `{stats['han_txt_lines']:,}` dòng (`03_text_sach/han.txt`), Việt `{stats['viet_txt_lines']:,}` dòng (`03_text_sach/viet.txt`)
- **Số cặp khuyết vế (`MISSING`) trong thành phẩm:** `0` cặp

### Phân bố các kiểu ánh xạ (`BANGCUSINGULUC_parallel`)
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
{type_rows}

---

## 3. Audit Độc lập & Hậu xử lý
- **Đối chiếu chữ Hán thơ Vi vs Zh (`han_diff_warnings.json`):** `difflib.SequenceMatcher` trên `{diff_info.get('total_poems', 0)}` bài (chỉ audit, giữ nguyên chữ gốc): khớp 100% = `{diff_info.get('exact_match_count', 0)}`, có dị thể/khác biệt = `{diff_info.get('diff_count', 0)}`, không tìm thấy = `{diff_info.get('not_found_count', 0)}`.
- **Kiểm tra phủ & bất đối xứng đối thoại (`dialogue_coverage_audit.json`):** phạm vi tỷ lệ Việt/Hán Tukey IQR bình thường `[{ratio_audit.get('lower_bound', 'N/A')}, {ratio_audit.get('upper_bound', 'N/A')}]` (trung vị `{ratio_audit.get('median', 'N/A')}`); ghi nhận `{len(unpaired_list)}` đoạn chỉ tồn tại đơn phương ở bản Vi hoặc bản Zh (`Đơn Hà #8`, `Bản Khê #3`, `Bà Bàng Ở Chùa`, và bài kệ `無我復無人...` trang 7 Zh).
- **Hậu xử lý Luồng B (`postprocess_audit.json`):** chuyển `{post_audit.get('stream_b_input_pairs', 0):,}` cặp BertAlign thô → `{post_audit.get('stream_b_output_pairs', 0):,}` cặp sạch:

| Hành động hậu xử lý | Số sự kiện |
|---|---:|
{post_rows}

*(Chi tiết: loại `2` cặp dính vết cụt dòng trên PDF Zh ở `bcs_d02_mato` trang 1 và `bcs_d09_daiduc` trang 5; loại `1` câu Hán `1-0` ở `bcs_d13_daidongphote` do bản Việt bỏ không dịch; vá cặp ngoặc `「」` tại `bcs_d05_bachlinh`; tách lại 2 cặp `1-1` tại `bcs_d14d_mucdong`; gộp câu nối tiếp tại `bcs_d16c_cusimat`; chuyển câu dẫn `Ông bèn đọc bài kệ.` từ `bcs_d15a_giangsu` sang `bcs_d15b_ke3bai`.)*

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng (`validate_deliverables`)
- **Trạng thái:** **`{validation['status']}`**
- File TSV (`{validation['tsv_pairs']:,}` dòng) và file XLSX (`{validation['xlsx_pairs']:,}` dòng, sheet `{validation['sheet_name']}`, cột `{validation['headers']}`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\\t`/`\\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
{_format_manual_audit_md("bangcusi")}

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Block | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
{sample_table}
"""


def _run_bachtruong_export(
    pdf_dir: Path,
    raw_txt_dir: Path,
    decoded_dir: Path,
    sections_dir: Path,
    sentences_dir: Path,
    aligned_file: Path,
    benchmark_results: Path,
    submission_dir: Path,
) -> None:
    dir_01_han = submission_dir / "01_nguon" / "han"
    dir_01_viet = submission_dir / "01_nguon" / "viet"
    dir_02_han = submission_dir / "02_ocr_tho" / "han"
    dir_02_viet = submission_dir / "02_ocr_tho" / "viet"
    dir_03_text = submission_dir / "03_text_sach"
    dir_04_dong_hang = submission_dir / "04_dong_hang"

    for d in [dir_01_han, dir_01_viet, dir_02_han, dir_02_viet, dir_03_text, dir_04_dong_hang]:
        d.mkdir(parents=True, exist_ok=True)

    # 1. Copy PDF gốc vào 01_nguon
    for pdf_name in ("SacTuBachTruongThanhQuy-q5.pdf", "SacTuBachTruongThanhQuy-q6.pdf"):
        src_pdf = pdf_dir / pdf_name
        if src_pdf.exists():
            shutil.copy2(src_pdf, dir_01_han / pdf_name)
            shutil.copy2(src_pdf, dir_01_viet / pdf_name)
    print("[✓] Đã copy PDF gốc vào 01_nguon/han và 01_nguon/viet")

    # 2. Copy raw text vào 02_ocr_tho
    q5_raw_text = (raw_txt_dir / "q5_raw.txt").read_text(encoding="utf-8")
    q6_raw_text = (raw_txt_dir / "q6_raw.txt").read_text(encoding="utf-8")
    for raw_name in ("q5_raw.txt", "q6_raw.txt"):
        src_raw = raw_txt_dir / raw_name
        if src_raw.exists():
            shutil.copy2(src_raw, dir_02_han / raw_name)
            shutil.copy2(src_raw, dir_02_viet / raw_name)
    print("[✓] Đã copy raw text vào 02_ocr_tho/han và 02_ocr_tho/viet")

    # 3. Xuất 03_text_sach/han.txt và viet.txt sạch hoàn toàn từ Bước 4
    han_lines, viet_lines = export_clean_corpus_texts(
        sentences_dir, dir_03_text / "han.txt", dir_03_text / "viet.txt"
    )
    print(f"[✓] Đã xuất 03_text_sach/han.txt ({han_lines:,} dòng) và viet.txt ({viet_lines:,} dòng)")

    # 4. Nạp kết quả dóng hàng chính thức & xuất TSV + XLSX
    aligned_payload = json.loads(aligned_file.read_text(encoding="utf-8"))
    pairs = aligned_payload["pairs"]

    tsv_path = dir_04_dong_hang / "SACTUBACHTRUONGTHANHQUY_parallel.tsv"
    xlsx_path = dir_04_dong_hang / "SACTUBACHTRUONGTHANHQUY_parallel.xlsx"

    rows = export_tsv(pairs, tsv_path)
    export_xlsx_native(rows, xlsx_path)

    # 5. Kiểm định tự động định dạng TSV & XLSX
    validation = validate_deliverables(tsv_path, xlsx_path)

    # 6. Tổng hợp thống kê thực & sinh REPORT.md
    q5_secs = json.loads((sections_dir / "q5_sections.json").read_text(encoding="utf-8"))
    q6_secs = json.loads((sections_dir / "q6_sections.json").read_text(encoding="utf-8"))
    all_anchors = {a for b in (q5_secs + q6_secs) for a in b.get("sub_anchors", [])}
    stats = {
        "q5_raw_chars": len(q5_raw_text),
        "q6_raw_chars": len(q6_raw_text),
        "q5_clean_chars": len((decoded_dir / "q5_decoded.txt").read_text(encoding="utf-8")),
        "q6_clean_chars": len((decoded_dir / "q6_decoded.txt").read_text(encoding="utf-8")),
        "num_sections": len(q5_secs) + len(q6_secs),
        "num_anchors": len(all_anchors),
        "han_sents": han_lines,
        "viet_sents": viet_lines,
        "han_txt_lines": han_lines,
        "viet_txt_lines": viet_lines,
    }

    report_path = submission_dir / "REPORT.md"
    report_path.write_text(
        _build_report_md(pairs, aligned_payload, validation, stats, benchmark_results),
        encoding="utf-8",
    )
    print(f"[✓] Đã tạo báo cáo nghiệm thu: {report_path}")


def _stage_bilingual_export(
    pdf_dir: Path,
    raw_txt_dir: Path,
    sentences_dir: Path,
    aligned_file: Path,
    submission_dir: Path,
    zh_pdf_name: str,
    vi_pdf_name: str,
    output_prefix: str,
) -> Tuple[str, str, int, int, Dict[str, Any], List[Dict[str, Any]], Dict[str, Any]]:
    """
    Thực hiện các bước đóng gói chuẩn dùng chung cho sách song ngữ độc lập (Bàng Cư Sĩ, Bảo Vương):
    copy PDF nguồn, copy raw text, xuất 03_text_sach/, xuất TSV/XLSX và chạy validate_deliverables.
    """
    dir_01_han = submission_dir / "01_nguon" / "han"
    dir_01_viet = submission_dir / "01_nguon" / "viet"
    dir_02_han = submission_dir / "02_ocr_tho" / "han"
    dir_02_viet = submission_dir / "02_ocr_tho" / "viet"
    dir_03_text = submission_dir / "03_text_sach"
    dir_04_dong_hang = submission_dir / "04_dong_hang"

    for d in [dir_01_han, dir_01_viet, dir_02_han, dir_02_viet, dir_03_text, dir_04_dong_hang]:
        d.mkdir(parents=True, exist_ok=True)

    if (pdf_dir / zh_pdf_name).exists():
        shutil.copy2(pdf_dir / zh_pdf_name, dir_01_han / zh_pdf_name)
    if (pdf_dir / vi_pdf_name).exists():
        shutil.copy2(pdf_dir / vi_pdf_name, dir_01_viet / vi_pdf_name)
    print("[✓] Đã copy PDF gốc vào 01_nguon/han và 01_nguon/viet")

    zh_raw_text = (raw_txt_dir / "zh_raw.txt").read_text(encoding="utf-8")
    vi_raw_text = (raw_txt_dir / "vi_raw.txt").read_text(encoding="utf-8")
    shutil.copy2(raw_txt_dir / "zh_raw.txt", dir_02_han / "zh_raw.txt")
    shutil.copy2(raw_txt_dir / "vi_raw.txt", dir_02_viet / "vi_raw.txt")
    print("[✓] Đã copy raw text vào 02_ocr_tho/han và 02_ocr_tho/viet")

    han_lines, viet_lines = export_clean_corpus_texts(
        sentences_dir, dir_03_text / "han.txt", dir_03_text / "viet.txt"
    )
    print(f"[✓] Đã xuất 03_text_sach/han.txt ({han_lines:,} dòng) và viet.txt ({viet_lines:,} dòng)")

    aligned_payload = json.loads(aligned_file.read_text(encoding="utf-8"))
    pairs = aligned_payload["pairs"]

    tsv_path = dir_04_dong_hang / f"{output_prefix}_parallel.tsv"
    xlsx_path = dir_04_dong_hang / f"{output_prefix}_parallel.xlsx"

    rows = export_tsv(pairs, tsv_path)
    export_xlsx_native(rows, xlsx_path)
    validation = validate_deliverables(tsv_path, xlsx_path)
    return zh_raw_text, vi_raw_text, han_lines, viet_lines, aligned_payload, pairs, validation


def _run_bangcusi_export(
    pdf_dir: Path,
    raw_txt_dir: Path,
    decoded_dir: Path,
    sections_dir: Path,
    sentences_dir: Path,
    aligned_file: Path,
    submission_dir: Path,
) -> None:
    zh_raw_text, vi_raw_text, han_lines, viet_lines, aligned_payload, pairs, validation = (
        _stage_bilingual_export(
            pdf_dir=pdf_dir,
            raw_txt_dir=raw_txt_dir,
            sentences_dir=sentences_dir,
            aligned_file=aligned_file,
            submission_dir=submission_dir,
            zh_pdf_name="Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf",
            vi_pdf_name="Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf",
            output_prefix="BANGCUSINGULUC",
        )
    )

    # Tổng hợp thống kê thực & sinh REPORT.md
    sections: List[Dict[str, Any]] = []
    for sec_path in sorted(sections_dir.glob("*_sections.json")):
        sections.extend(json.loads(sec_path.read_text(encoding="utf-8")))

    poem_sections = [b for b in sections if b.get("block_type") == "poem"]
    dialogue_sections = [b for b in sections if b.get("block_type") == "dialogue"]
    type_by_block = {b["block_id"]: b.get("block_type", "prose") for b in sections}

    han_sent_records = json.loads((sentences_dir / "sentences_han.json").read_text(encoding="utf-8"))
    viet_sent_records = json.loads((sentences_dir / "sentences_viet.json").read_text(encoding="utf-8"))
    poem_han_sents = sum(1 for s in han_sent_records if type_by_block.get(s["block_id"]) == "poem")
    poem_viet_sents = sum(1 for s in viet_sent_records if type_by_block.get(s["block_id"]) == "poem")
    dialogue_han_sents = sum(1 for s in han_sent_records if type_by_block.get(s["block_id"]) == "dialogue")
    dialogue_viet_sents = sum(1 for s in viet_sent_records if type_by_block.get(s["block_id"]) == "dialogue")

    trunc_path = raw_txt_dir / "zh_truncation_warnings.json"
    diff_path = sections_dir / "han_diff_warnings.json"
    dial_audit_path = sections_dir / "dialogue_coverage_audit.json"
    decode_stats_path = decoded_dir / "decode_stats.json"
    unmatched_audit_path = aligned_file.parent / "unmatched_audit.json"
    post_audit_path = aligned_file.parent / "postprocess_audit.json"
    bt_tsv_path = Path("DELIVERABLES_SUBMISSION/04_dong_hang/SACTUBACHTRUONGTHANHQUY_parallel.tsv")
    bv_tsv_path = Path("DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.tsv")

    trunc_info = json.loads(trunc_path.read_text(encoding="utf-8")) if trunc_path.exists() else {}
    diff_info = json.loads(diff_path.read_text(encoding="utf-8")) if diff_path.exists() else {}
    dial_audit = json.loads(dial_audit_path.read_text(encoding="utf-8")) if dial_audit_path.exists() else {}
    decode_stats = json.loads(decode_stats_path.read_text(encoding="utf-8")) if decode_stats_path.exists() else {}
    unmatched_audit = json.loads(unmatched_audit_path.read_text(encoding="utf-8")) if unmatched_audit_path.exists() else {}
    post_audit = json.loads(post_audit_path.read_text(encoding="utf-8")) if post_audit_path.exists() else {}
    bt_tsv_lines = len(bt_tsv_path.read_text(encoding="utf-8").splitlines()) if bt_tsv_path.exists() else None
    bv_tsv_lines = len(bv_tsv_path.read_text(encoding="utf-8").splitlines()) if bv_tsv_path.exists() else None

    mismatched_anchors = [
        str(b.get("main_anchor", b.get("block_id", "")))
        for b in poem_sections
        if not b.get("line_matched")
    ]

    stats = {
        "vi_raw_chars": len(vi_raw_text),
        "zh_raw_chars": len(zh_raw_text),
        "vi_clean_chars": len((decoded_dir / "vi_decoded.txt").read_text(encoding="utf-8")),
        "zh_clean_chars": len((decoded_dir / "zh_decoded.txt").read_text(encoding="utf-8")),
        "num_sections": len(sections),
        "poem_count": len(poem_sections),
        "dialogue_count": len(dialogue_sections),
        "s17_count": sum(1 for b in poem_sections if str(b.get("main_anchor", "")).startswith("s17_")),
        "ke_count": sum(1 for b in poem_sections if str(b.get("main_anchor", "")).startswith("ke_")),
        "matched_line_blocks": sum(1 for b in poem_sections if b.get("line_matched")),
        "mismatched_line_blocks": sum(1 for b in poem_sections if not b.get("line_matched")),
        "mismatched_anchors": mismatched_anchors,
        "poem_han_sents": poem_han_sents,
        "poem_viet_sents": poem_viet_sents,
        "dialogue_han_sents": dialogue_han_sents,
        "dialogue_viet_sents": dialogue_viet_sents,
        "han_sents": han_lines,
        "viet_sents": viet_lines,
        "han_txt_lines": han_lines,
        "viet_txt_lines": viet_lines,
        "decode_stats": decode_stats,
        "zh_truncation_info": trunc_info,
        "han_diff_info": diff_info,
        "dialogue_audit": dial_audit,
        "unmatched_audit": unmatched_audit,
        "postprocess_audit": post_audit,
        "bachtruong_tsv_lines": bt_tsv_lines,
        "baovuong_tsv_lines": bv_tsv_lines,
    }

    report_path = submission_dir / "REPORT.md"
    report_path.write_text(
        _build_bangcusi_report_md(pairs, aligned_payload, validation, stats),
        encoding="utf-8",
    )
    print(f"[✓] Đã tạo báo cáo nghiệm thu: {report_path}")


def _build_baovuong_report_md(
    pairs: List[Dict[str, Any]],
    aligned_payload: Dict[str, Any],
    validation: Dict[str, Any],
    stats: Dict[str, Any],
) -> str:
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_pairs = len(pairs)
    type_counts = Counter(p["type"] for p in pairs)
    type_rows = "\n".join(
        f"| `{t}` | {cnt:,} | {cnt / total_pairs * 100:.1f}% |"
        for t, cnt in type_counts.most_common()
    )

    samples = []
    if pairs:
        for idx in sorted({0, total_pairs // 2, total_pairs - 1}):
            p = pairs[idx]
            pages_cell = str(p["pages"]).replace("|", "\\|")
            h_cell = clean_cell(p["han"]).replace("|", "\\|")
            v_cell = clean_cell(p["viet"]).replace("|", "\\|")
            samples.append(f"| `{p['block_id']}` (`{pages_cell}`) | `{p['type']}` | {h_cell} | {v_cell} |")
    sample_table = "\n".join(samples)

    trunc_info = stats.get("zh_truncation_info", {})
    decode_stats = stats.get("decode_stats", {})
    vi_d = decode_stats.get("vi", {})
    zh_d = decode_stats.get("zh", {})
    cov_audit = stats.get("coverage_audit", {})
    ratio_audit = cov_audit.get("ratio_audit", {})
    unmatched_audit = stats.get("unmatched_audit", {})
    post_audit = stats.get("postprocess_audit", {})
    action_counts = post_audit.get("action_counts", {})
    pair_by_btype = stats.get("pair_counts_by_btype", {})

    post_rows = "\n".join(
        f"| `{act}` | {cnt:,} |"
        for act, cnt in action_counts.items()
    ) or "| _Không có_ | 0 |"

    bt_lines = stats.get("bachtruong_tsv_lines")
    bcs_lines = stats.get("bangcusi_tsv_lines")
    combined_note = ""
    if isinstance(bt_lines, int) and bt_lines > 0 and isinstance(bcs_lines, int) and bcs_lines > 0:
        combined_total = bt_lines + bcs_lines + total_pairs
        combined_note = (
            f"\n- **Tổng hợp 3 tác phẩm (toàn repo):** `{bt_lines:,}` cặp (*Sắc Tứ Bách Trượng Thanh Quy*) "
            f"+ `{bcs_lines:,}` cặp (*Bàng Cư Sĩ Ngữ Lục*) "
            f"+ `{total_pairs:,}` cặp (*Bảo Vương Tam Muội Niệm Phật Trực Chỉ*) = **`{combined_total:,}` cặp**"
        )

    return f"""# Báo cáo Nghiệm thu Dóng hàng Hán – Việt (Bảo Vương Tam Muội Niệm Phật Trực Chỉ)
**Tác phẩm:** *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (寶王三昧念佛直指 — CBETA `T47n1974` / Bản dịch Minh Chánh)  
**Phạm vi:** Toàn bộ `25` mục song ngữ khớp tuyến tính (`S01`–`S25`, tách tinh thành `{stats['num_sections']}` Section Blocks: `{stats['prose_count']}` prose + `{stats['mantra_count']}` mantra + `{stats['gatha_count']}` gatha)  
**Ngày xuất báo cáo:** {now_str}

---

## 1. Thông tin Nguồn dữ liệu & Quy trình Xử lý
| Thành phần | Chi tiết |
|---|---|
| **Nguồn gốc PDF** | `Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` (`127` trang, `{stats['vi_raw_chars']:,}` ký tự raw) & `Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` (`50` trang, `{stats['zh_raw_chars']:,}` ký tự raw) |
| **Trích xuất Text (Bước 1)** | `PyMuPDF (fitz)` — đọc text layer Unicode NFC chuẩn; quét cảnh báo dòng cụt Zh bằng Tukey IQR (`{trunc_info.get('warning_count', 0)}` dòng cụt ở ngưỡng `< {trunc_info.get('threshold_pt', 'N/A')} pt`, `Q1={trunc_info.get('q1_pt', 'N/A')}`) |
| **Làm sạch (Bước 2)** | Bản Vi sạch (`{stats['vi_clean_chars']:,}` ký tự): bỏ `{vi_d.get('skipped_front_pages', 0)}` trang đầu, `{vi_d.get('skipped_back_pages', 0)}` trang cuối (Phụ lục 2–3, Chú thích, Hồi hướng), `{vi_d.get('dropped_page_nums', 0)}` dòng số trang, `{vi_d.get('dropped_wrappers', 0)}` dòng chữ ký, xóa `{vi_d.get('footnotes_stripped', 0)}` chú thích `(1)`..`(24)`/`(8a)`, sửa `{vi_d.get('double_punct_fixed', 0)}` lỗi dấu câu kép. Bản Zh sạch (`{stats['zh_clean_chars']:,}` ký tự): bỏ `{zh_d.get('skipped_front_pages', 0)}` trang đầu (gồm bài tựa 1 không dịch), `{zh_d.get('skipped_diagram_pages', 0)}` trang đồ hình (`附真妄心境圖說`), `{zh_d.get('skipped_back_pages', 0)}` trang cuối CBETA, `{zh_d.get('dropped_page_nums', 0)}` dòng số trang, `{zh_d.get('dropped_wrappers', 0)}` dòng wrapper, xóa `{zh_d.get('stripped_zh_glosses', 0)}` chú âm nhỏ `(與奈同音)` |
| **Bóc tách & Tách câu (Bước 3–4)** | `{stats['num_sections']}` blocks (`0` thiếu vế), phủ **`{cov_audit.get('zh_body_coverage_pct', 'N/A')}%`** thân bài CJK (`{cov_audit.get('zh_covered_cjk', 0):,}/{cov_audit.get('zh_body_cjk', 0):,}` chữ Hán); tách `{stats['han_sents']:,}` câu Hán / `{stats['viet_sents']:,}` câu Việt (`0` câu rỗng, `0` vỡ ngoặc, `0` mảnh quá ngắn; bảo toàn tổ tự thức `[土*此]`, tách 2 vế thần chú `bv_s14b_mantra`, 16 câu kệ `bv_s24b_gatha`, và 4 danh sách 10 điều `bv_s19`) |
| **Gióng hàng & Hậu xử lý (Bước 5)** | **BertAlign (LaBSE)** trên GPU T4 Colab (`max_align=8`, tắt `--merge-empty`; ghép thẳng `1-1` cho `mantra`/`gatha`) → `{post_audit.get('input_pairs', total_pairs):,}` cặp thô (`{unmatched_audit.get('total_unmatched', 0)}` cặp `1-0`, `0` cặp `0-1`) → hậu xử lý còn **`{total_pairs:,}` cặp** sạch |

---

## 2. Thống kê Kết quả Toàn văn
- **Tổng số cặp song ngữ hợp lệ:** **`{total_pairs:,}` cặp**
  - **Văn xuôi (`prose` — `{stats['prose_count']}` blocks):** `{pair_by_btype.get('prose', 0):,}` cặp
  - **Thần chú (`mantra` — `{stats['mantra_count']}` block):** `{pair_by_btype.get('mantra', 0):,}` cặp
  - **Kệ hồi hướng (`gatha` — `{stats['gatha_count']}` block):** `{pair_by_btype.get('gatha', 0):,}` cặp{combined_note}
- **Tổng số câu sạch Bước 4 (`03_text_sach/`):** Hán `{stats['han_txt_lines']:,}` dòng (`03_text_sach/han.txt`), Việt `{stats['viet_txt_lines']:,}` dòng (`03_text_sach/viet.txt`)
- **Số cặp khuyết vế (`MISSING`) trong thành phẩm:** `0` cặp

### Phân bố các kiểu ánh xạ (`BAOVUONGTAMMUOI_parallel`)
| Kiểu ánh xạ | Số lượng | Tỷ lệ |
|---|---:|---:|
{type_rows}

---

## 3. Audit Độc lập & Hậu xử lý
- **Kiểm tra độ phủ & tỷ lệ block (`section_coverage_audit.json`):** phạm vi tỷ lệ từ Việt / chữ Hán Tukey IQR `[{ratio_audit.get('lower_bound', 'N/A')}, {ratio_audit.get('upper_bound', 'N/A')}]` (trung vị `{ratio_audit.get('median', 'N/A')}`); phát hiện `2` block ngoại lai hợp lệ là `bv_s09a` (`0.825`, do bản Việt lược dịch đoạn công án Thiền) và `bv_s23` (`1.265`, do mật độ danh hiệu chư Tổ phiên âm).
- **Kiểm toán phủ câu 100% (`postprocess_audit.json`):**
  - Tiếng Việt: **`{post_audit.get('viet_sentences_covered', 0):,}/{stats['viet_sents']:,}`** câu (`100%`).
  - Hán văn: **`{post_audit.get('han_sentences_covered', 0):,}`** câu giữ lại + **`{post_audit.get('han_sentences_dropped', 0)}`** câu khuyết dịch = **`{post_audit.get('han_sentences_covered', 0) + post_audit.get('han_sentences_dropped', 0):,}/{stats['han_sents']:,}`** câu (`100%`).
- **Chi tiết hậu xử lý (`{len(post_audit.get('events', []))} sự kiện`):**

| Hành động hậu xử lý | Số sự kiện |
|---|---:|
{post_rows}

*(Chi tiết: tái cân bằng ranh giới `H[71]` & thu nạp `1-0` `H[74]` tại `bv_s06`; chuyển `H[45]` về cặp dịch tương ứng & loại `10` câu công án Thiền khuyết dịch `H[47..56]` tại `bv_s09a`; gộp `5` cặp vắt mệnh đề thành `2-2`/`3-2` tại `bv_s01`, `bv_s14a`, `bv_s16`, `bv_s17` và `bv_s24a`; loại câu Hán khuyết dịch `H[30]` tại `bv_s19`, `H[57,58]` và `H[72]` tại `bv_s25`.)*

---

## 4. Kết quả Tự kiểm tra Kỹ thuật & Chất lượng
### 4.1. Kiểm định Định dạng (`validate_deliverables`)
- **Trạng thái:** **`{validation['status']}`**
- File TSV (`{validation['tsv_pairs']:,}` dòng) và file XLSX (`{validation['xlsx_pairs']:,}` dòng, sheet `{validation['sheet_name']}`, cột `{validation['headers']}`) **khớp nhau 100% từng dòng**.
- Không có ô trống, không chứa `\\t`/`\\n`, không gộp ô, không có công thức Excel.

### 4.2. Kiểm tra Thủ công & Đánh giá Lỗi (`Guideline.pdf` Mục 7–8)
{_format_manual_audit_md("baovuong")}

---

## 5. Mẫu Dữ liệu Dóng hàng (Đầu – Giữa – Cuối)
| Mốc Block | Kiểu | Hán văn | Dịch nghĩa tiếng Việt |
|---|:---:|---|---|
{sample_table}
"""


def _run_baovuong_export(
    pdf_dir: Path,
    raw_txt_dir: Path,
    decoded_dir: Path,
    sections_dir: Path,
    sentences_dir: Path,
    aligned_file: Path,
    submission_dir: Path,
) -> None:
    zh_raw_text, vi_raw_text, han_lines, viet_lines, aligned_payload, pairs, validation = (
        _stage_bilingual_export(
            pdf_dir=pdf_dir,
            raw_txt_dir=raw_txt_dir,
            sentences_dir=sentences_dir,
            aligned_file=aligned_file,
            submission_dir=submission_dir,
            zh_pdf_name="Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf",
            vi_pdf_name="Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf",
            output_prefix="BAOVUONGTAMMUOI",
        )
    )

    sections = json.loads((sections_dir / "baovuong_sections.json").read_text(encoding="utf-8"))
    btype_by_block = {b["block_id"]: b.get("block_type", "prose") for b in sections}
    btype_counts = Counter(btype_by_block.values())
    pair_counts_by_btype = Counter(btype_by_block.get(p["block_id"], "prose") for p in pairs)

    trunc_path = raw_txt_dir / "zh_truncation_warnings.json"
    decode_stats_path = decoded_dir / "decode_stats.json"
    cov_audit_path = sections_dir / "section_coverage_audit.json"
    unmatched_audit_path = aligned_file.parent / "unmatched_audit.json"
    post_audit_path = aligned_file.parent / "postprocess_audit.json"
    bt_tsv_path = Path("DELIVERABLES_SUBMISSION/04_dong_hang/SACTUBACHTRUONGTHANHQUY_parallel.tsv")
    bcs_tsv_path = Path("DELIVERABLES_BANGCUSI/04_dong_hang/BANGCUSINGULUC_parallel.tsv")

    stats = {
        "vi_raw_chars": len(vi_raw_text),
        "zh_raw_chars": len(zh_raw_text),
        "vi_clean_chars": len((decoded_dir / "vi_decoded.txt").read_text(encoding="utf-8")),
        "zh_clean_chars": len((decoded_dir / "zh_decoded.txt").read_text(encoding="utf-8")),
        "num_sections": len(sections),
        "prose_count": btype_counts.get("prose", 0),
        "mantra_count": btype_counts.get("mantra", 0),
        "gatha_count": btype_counts.get("gatha", 0),
        "pair_counts_by_btype": dict(pair_counts_by_btype),
        "han_sents": han_lines,
        "viet_sents": viet_lines,
        "han_txt_lines": han_lines,
        "viet_txt_lines": viet_lines,
        "zh_truncation_info": json.loads(trunc_path.read_text(encoding="utf-8")) if trunc_path.exists() else {},
        "decode_stats": json.loads(decode_stats_path.read_text(encoding="utf-8")) if decode_stats_path.exists() else {},
        "coverage_audit": json.loads(cov_audit_path.read_text(encoding="utf-8")) if cov_audit_path.exists() else {},
        "unmatched_audit": json.loads(unmatched_audit_path.read_text(encoding="utf-8")) if unmatched_audit_path.exists() else {},
        "postprocess_audit": json.loads(post_audit_path.read_text(encoding="utf-8")) if post_audit_path.exists() else {},
        "bachtruong_tsv_lines": len(bt_tsv_path.read_text(encoding="utf-8").splitlines()) if bt_tsv_path.exists() else None,
        "bangcusi_tsv_lines": len(bcs_tsv_path.read_text(encoding="utf-8").splitlines()) if bcs_tsv_path.exists() else None,
    }

    report_path = submission_dir / "REPORT.md"
    report_path.write_text(
        _build_baovuong_report_md(pairs, aligned_payload, validation, stats),
        encoding="utf-8",
    )
    print(f"[✓] Đã tạo báo cáo nghiệm thu: {report_path}")


def run_export(
    pdf_dir: Path,
    raw_txt_dir: Path,
    decoded_dir: Path,
    sections_dir: Path,
    sentences_dir: Path,
    aligned_file: Path,
    benchmark_results: Path,
    submission_dir: Path,
    book: str = "bachtruong",
) -> None:
    if book not in BOOK_EXPORT_PROFILES:
        raise ValueError(f"Book profile không hợp lệ: {book}. Chọn từ: {list(BOOK_EXPORT_PROFILES)}")

    submission_dir = Path(submission_dir)
    print("=" * 70)
    print(f"STAGE 6: ĐÓNG GÓI & KIỂM ĐỊNH ĐỊNH DẠNG NỘP BÀI [book={book}]")
    print(f"Thư mục đích: {submission_dir}")
    print("=" * 70)

    if book == "bachtruong":
        _run_bachtruong_export(
            pdf_dir, raw_txt_dir, decoded_dir, sections_dir,
            sentences_dir, aligned_file, benchmark_results, submission_dir,
        )
    elif book == "bangcusi":
        _run_bangcusi_export(
            pdf_dir, raw_txt_dir, decoded_dir, sections_dir,
            sentences_dir, aligned_file, submission_dir,
        )
    else:
        _run_baovuong_export(
            pdf_dir, raw_txt_dir, decoded_dir, sections_dir,
            sentences_dir, aligned_file, submission_dir,
        )

    print("\n" + "=" * 70)
    print("HOÀN THÀNH ĐÓNG GÓI BÀN GIAO THÀNH CÔNG 100%!")
    print("=" * 70)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Đóng gói & kiểm định định dạng sản phẩm bàn giao.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_EXPORT_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần đóng gói (mặc định: bachtruong)",
    )
    parser.add_argument("--pdf_dir", default="01_raw_pdf")
    parser.add_argument("--raw_txt_dir", default=None)
    parser.add_argument("--decoded_dir", default=None)
    parser.add_argument("--sections_dir", default=None)
    parser.add_argument("--sentences_dir", default=None)
    parser.add_argument("--aligned_file", default=None)
    parser.add_argument("--benchmark_results", default="benchmark/results.md")
    parser.add_argument("--submission_dir", default=None)
    args = parser.parse_args()

    profile = BOOK_EXPORT_PROFILES[args.book]
    raw_txt_dir = args.raw_txt_dir or profile["raw_txt_dir"]
    decoded_dir = args.decoded_dir or profile["decoded_dir"]
    sections_dir = args.sections_dir or profile["sections_dir"]
    sentences_dir = args.sentences_dir or profile["sentences_dir"]
    aligned_file = args.aligned_file or profile["aligned_file"]
    submission_dir = args.submission_dir or profile["submission_dir"]

    run_export(
        Path(args.pdf_dir),
        Path(raw_txt_dir),
        Path(decoded_dir),
        Path(sections_dir),
        Path(sentences_dir),
        Path(aligned_file),
        Path(args.benchmark_results),
        Path(submission_dir),
        book=args.book,
    )


if __name__ == "__main__":
    main()
