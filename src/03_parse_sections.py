"""
src/03_parse_sections.py
------------------------
Bước 3 trong Pipeline Dóng hàng Hán - Việt:
Bóc tách cấu trúc tài liệu theo Section Triplet (Hán văn -> Phiên âm -> Dịch Việt),
gom trọn các mốc Anchor CBETA con vào Section cha đồng bộ để bảo đảm 100% block
đều có đủ cả vế Hán văn và vế Dịch nghĩa tiếng Việt.

Đầu ra tại data_processed/03_sections/:
  - q5_sections.json, q6_sections.json
  - han_full.txt, phienam_bridge.txt, viet_dich.txt
"""

import re
import json
import time
import argparse
import unicodedata
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Tuple, Optional


ANCHOR_PATTERN = re.compile(r"(\[\d{4}[a-z]\d{2}\])")
PAGE_BANNER_PATTERN = re.compile(r"=== TRANG (\d+) ===")

_BOOK_WRAPPER_PATTERNS = [
    re.compile(r"^\s*勅修百丈清規卷第[五六](?:\(終\)|終。)?\s*$"),
    re.compile(r"^\s*.*(?:奉勅重編|奉勅校正)\s*$"),
    re.compile(r"^\s*SẮC\s+TU\s+BÁCH\s+TRƯỢNG\s+THANH\s+QUI\s+QUYỂN(?:\s+(?:ĐỆ(?:\s+(?:NGŨ|LỤC))?|[56]))?(?:\s+(?:CHUNG|HẾT)\.?)?\s*$", re.IGNORECASE),
    re.compile(r"^\s*(?:SẮC\s+TRÙNG\s+TU|TRỤ\s+TRÌ\s+CHÙA\s+.*)\s*$"),
    re.compile(r"^\s*ĐẠI\s+TRÍ\s+THỌ\s+THÁNH.*$"),
    re.compile(r"^\s*ĐẠI\s+LONG\s+TƯỜNG.*$"),
    re.compile(r"^\s*(?:THẦN,\s*)?TĂNG(?:\s+(?:BỀ\s+TÔI|ĐỨC\s+HUY|ĐẠI\s+HÂN).*)?$"),
    re.compile(r"^\s*(?:BỀ\s+TÔI\s+(?:ĐỨC\s+HUY|ĐẠI\s+HÂN).*|CHỈ\s+BIÊN\s+SOẠN\s+LẠI|CHỈ\s+HIỆU\s+CHÍNH|SẮC\s+HIỆU\s+CHÍNH|SOẠN\s+LẠI|CHÍNH|LỤC)\s*$"),
]


@dataclass
class SectionBlock:
    block_id: str
    main_anchor: str
    sub_anchors: List[str]
    volume: int
    pages: str
    title_han: str
    title_phienam: str
    title_viet: str
    han_text: str
    phienam_text: str
    viet_text: str


def normalize_cjk_compat(text: str) -> str:
    """
    Chuẩn hóa các ký tự Hán thuộc khối CJK Compatibility Ideographs (U+F900-U+FAFF,
    ví dụ 六->六, 行->行, 寮->寮, 參->參, 龍->龍...) về chữ Hán chuẩn.
    """
    if not text:
        return ""
    return "".join(
        unicodedata.normalize("NFKC", ch) if 0xF900 <= ord(ch) <= 0xFAFF else ch
        for ch in text
    )


def count_cjk(text: str) -> int:
    return sum(
        1 for ch in text
        if (0x4E00 <= ord(ch) <= 0x9FFF) or (0xF900 <= ord(ch) <= 0xFAFF)
    )


def is_book_wrapper_line(line: str) -> bool:
    s = normalize_cjk_compat(line.strip())
    if not s or s == "*":
        return True
    return any(p.match(s) for p in _BOOK_WRAPPER_PATTERNS)


def clean_volume_lines(raw_text: str) -> Tuple[str, List[Tuple[int, int]]]:
    """
    Loại bỏ tiêu đề bìa/colophon của quyển, dòng '*' phân cách, và banner '=== TRANG X ==='
    nhưng vẫn lưu bảng ánh xạ offset -> số trang để truy vết.
    """
    out_lines: List[str] = []
    page_markers: List[Tuple[int, int]] = []
    char_offset = 0

    for line in raw_text.splitlines():
        s = line.strip()
        m_page = PAGE_BANNER_PATTERN.match(s)
        if m_page:
            page_markers.append((char_offset, int(m_page.group(1))))
            continue
        if is_book_wrapper_line(s):
            continue
        out_lines.append(s)
        char_offset += len(s) + 1

    return "\n".join(out_lines), page_markers


def page_at_offset(offset: int, page_markers: List[Tuple[int, int]]) -> int:
    page = page_markers[0][1] if page_markers else 1
    for pos, pnum in page_markers:
        if pos <= offset:
            page = pnum
        else:
            break
    return page


def _is_cjk_title_line(line: str) -> bool:
    s = line.strip()
    if not s or len(s) > 40:
        return False
    if any(p in s for p in "。！？；.,:”）’"):
        return False
    cleaned = re.sub(r"[\s\-\(\)（）]", "", s)
    cjk = count_cjk(s)
    return cjk > 0 and cjk >= max(len(cleaned), 1) * 0.8


def _is_viet_allcaps_title_line(line: str) -> bool:
    s = line.strip()
    if not s or len(s) > 70 or count_cjk(s) > 0:
        return False
    if s.endswith((".", ":", ",", ";", "!", "?", "”", "’", ")")):
        return False
    letters = [ch for ch in s if ch.isalpha()]
    return bool(letters) and s == s.upper()


def _is_paren_subtitle(line: str) -> bool:
    s = line.strip()
    return s.startswith("(") and s.endswith(")") and len(s) <= 70


def extract_trailing_title(text: str, prev_is_han: bool, next_is_han: bool) -> Tuple[str, str]:
    """
    Tách tiêu đề mở đầu của chunk kế tiếp đang nằm ở cuối chunk hiện tại.
    Chỉ tách tiêu đề Hán khi chuyển từ văn bản Việt (hoặc đầu sách) sang chunk Hán.
    """
    lines = text.splitlines()
    title_lines: List[str] = []

    while lines and not lines[-1].strip():
        lines.pop()

    if next_is_han:
        if not prev_is_han and lines and _is_cjk_title_line(lines[-1]):
            title_lines.append(lines.pop().strip())
    else:
        # Nếu có dòng chú thích trong ngoặc đơn ngay dưới tiêu đề IN HOA (vd: "(Khố ty, Đầu thủ phụ trách)")
        maybe_sub = lines[-1].strip() if lines else ""
        has_allcaps_above = len(lines) >= 2 and _is_viet_allcaps_title_line(lines[-2])
        if _is_paren_subtitle(maybe_sub) and has_allcaps_above:
            title_lines.append(lines.pop().strip())
        while lines and _is_viet_allcaps_title_line(lines[-1]):
            title_lines.append(lines.pop().strip())

    title_lines.reverse()
    body = "\n".join(lines).strip()
    title = normalize_cjk_compat(" ".join(title_lines).strip()) if next_is_han else " ".join(title_lines).strip()
    return body, title


def split_into_anchor_chunks(text: str, page_markers: List[Tuple[int, int]], volume: int) -> List[Dict[str, Any]]:
    """
    Tách toàn văn quyển thành chuỗi chunk theo mốc Anchor CBETA, đồng thời tách riêng
    tiêu đề mục nằm ngay trước mỗi Anchor.
    """
    matches = list(ANCHOR_PATTERN.finditer(text))
    if not matches:
        return []

    raw_chunks: List[Dict[str, Any]] = []
    pre_first = text[:matches[0].start()].strip()

    for idx, m in enumerate(matches):
        anc = m.group(1)
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        # Phân loại dựa trên dòng đầu tiên ngay sau Anchor (tránh bị tiêu đề cuối đoạn làm sai tỷ lệ)
        first_line = next((ln.strip() for ln in body.splitlines() if ln.strip()), "")
        is_han = (count_cjk(first_line) / max(len(first_line), 1)) > 0.3
        raw_chunks.append({
            "anchor": anc,
            "is_han": is_han,
            "body": body,
            "start_page": page_at_offset(m.start(), page_markers),
            "end_page": page_at_offset(end, page_markers),
            "volume": volume,
        })

    # Tách tiêu đề đầu của mỗi chunk từ phần cuối của chunk ngay trước nó
    _, first_title = extract_trailing_title(pre_first, prev_is_han=False, next_is_han=raw_chunks[0]["is_han"])
    raw_chunks[0]["title"] = first_title

    for idx in range(len(raw_chunks) - 1):
        cleaned_body, next_title = extract_trailing_title(
            raw_chunks[idx]["body"],
            prev_is_han=raw_chunks[idx]["is_han"],
            next_is_han=raw_chunks[idx + 1]["is_han"],
        )
        raw_chunks[idx]["body"] = cleaned_body
        raw_chunks[idx + 1]["title"] = next_title

    return raw_chunks


def group_chunks_into_sections(chunks: List[Dict[str, Any]], volume: int) -> List[SectionBlock]:
    """
    Gom các chunk thành SectionBlock theo đúng chu kỳ 3 pha của tác phẩm:
      HAN -> PHIÊN ÂM -> DỊCH VIỆT.
    Một Section mới chỉ mở khi gặp chunk HAN sau khi Section hiện tại đã đi vào pha VIỆT.
    """
    sections_raw: List[Dict[str, Any]] = []
    current: Optional[Dict[str, Any]] = None

    for ch in chunks:
        if ch["is_han"]:
            if current is None or current["phase"] == "VIET":
                if current is not None:
                    sections_raw.append(current)
                current = {
                    "main_anchor": ch["anchor"],
                    "sub_anchors": [ch["anchor"]],
                    "start_page": ch["start_page"],
                    "end_page": ch["end_page"],
                    "title_han": ch["title"],
                    "title_phienam": "",
                    "title_viet": "",
                    "han_parts": [normalize_cjk_compat(ch["body"])],
                    "pa_parts": [],
                    "vi_parts": [],
                    "phase": "HAN",
                }
            else:
                # Sub-anchor Hán nằm liên tiếp trong cùng Section
                if ch["anchor"] not in current["sub_anchors"]:
                    current["sub_anchors"].append(ch["anchor"])
                current["han_parts"].append(normalize_cjk_compat(ch["body"]))
                current["end_page"] = max(current["end_page"], ch["end_page"])
        else:
            if current is None:
                continue
            if ch["anchor"] not in current["sub_anchors"]:
                current["sub_anchors"].append(ch["anchor"])
            current["end_page"] = max(current["end_page"], ch["end_page"])

            if current["phase"] == "HAN":
                current["phase"] = "PA"
                current["title_phienam"] = ch["title"]
                current["pa_parts"].append(ch["body"])
            elif current["phase"] == "PA":
                # Khi gặp lại main_anchor lần thứ 3 -> chuyển từ Phiên âm sang Dịch nghĩa Việt
                if ch["anchor"] == current["main_anchor"]:
                    current["phase"] = "VIET"
                    current["title_viet"] = ch["title"]
                    current["vi_parts"].append(ch["body"])
                else:
                    if ch["title"]:
                        current["pa_parts"].append(ch["title"])
                    current["pa_parts"].append(ch["body"])
            else:
                # Sub-anchor lặp lại bên trong phần Dịch nghĩa Việt (như [1141a25], [1148b25])
                if ch["title"]:
                    current["vi_parts"].append(ch["title"])
                current["vi_parts"].append(ch["body"])

    if current is not None:
        sections_raw.append(current)

    blocks: List[SectionBlock] = []
    for idx, sec in enumerate(sections_raw, 1):
        blocks.append(SectionBlock(
            block_id=f"q{volume}_{idx:02d}_{sec['main_anchor'].strip('[]')}",
            main_anchor=sec["main_anchor"],
            sub_anchors=sec["sub_anchors"],
            volume=volume,
            pages=f"{sec['start_page']}-{sec['end_page']}",
            title_han=sec["title_han"],
            title_phienam=sec["title_phienam"],
            title_viet=sec["title_viet"],
            han_text="\n".join(p for p in sec["han_parts"] if p).strip(),
            phienam_text="\n".join(p for p in sec["pa_parts"] if p).strip(),
            viet_text="\n".join(p for p in sec["vi_parts"] if p).strip(),
        ))
    return blocks


def run_parsing(input_dir: Path, output_dir: Path) -> None:
    """
    Thực thi Stage 3 cho Quyển 5 và Quyển 6.
    """
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print("STAGE 3: BÓC TÁCH SECTION TRIPLET & KHÓA ANCHOR CBETA")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    all_blocks: List[SectionBlock] = []

    for vol in [5, 6]:
        file_path = input_dir / f"q{vol}_decoded.txt"
        if not file_path.exists():
            print(f"[x] Không tìm thấy file {file_path}")
            continue

        raw_text = file_path.read_text(encoding="utf-8")
        cleaned_text, page_markers = clean_volume_lines(raw_text)
        chunks = split_into_anchor_chunks(cleaned_text, page_markers, volume=vol)
        blocks = group_chunks_into_sections(chunks, volume=vol)
        all_blocks.extend(blocks)

        empty_h = sum(1 for b in blocks if not b.han_text)
        empty_p = sum(1 for b in blocks if not b.phienam_text)
        empty_v = sum(1 for b in blocks if not b.viet_text)
        covered_anchors = sorted({a for b in blocks for a in b.sub_anchors})

        json_path = output_dir / f"q{vol}_sections.json"
        json_path.write_text(
            json.dumps([asdict(b) for b in blocks], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print(f"\n[*] Quyển {vol}: {len(blocks)} Section Blocks | Phủ {len(covered_anchors)} mốc Anchor")
        print(f"    - Thiếu vế: Hán={empty_h}, Phiên âm={empty_p}, Việt={empty_v}")
        print(f"    -> Đã xuất: {json_path}")

    han_out, pa_out, vi_out = [], [], []
    for b in all_blocks:
        han_out.append(f"### {b.main_anchor} {b.title_han} (Q{b.volume}, tr.{b.pages})\n{b.han_text}\n")
        pa_out.append(f"### {b.main_anchor} {b.title_phienam} (Q{b.volume}, tr.{b.pages})\n{b.phienam_text}\n")
        vi_out.append(f"### {b.main_anchor} {b.title_viet} (Q{b.volume}, tr.{b.pages})\n{b.viet_text}\n")

    (output_dir / "han_full.txt").write_text("\n".join(han_out), encoding="utf-8")
    (output_dir / "phienam_bridge.txt").write_text("\n".join(pa_out), encoding="utf-8")
    (output_dir / "viet_dich.txt").write_text("\n".join(vi_out), encoding="utf-8")

    elapsed = time.time() - start_time
    print(f"\n[✓] Hoàn thành Stage 3 trong {elapsed:.2f}s (Tổng {len(all_blocks)} Section Blocks)")
    print(f"    - {output_dir / 'han_full.txt'}")
    print(f"    - {output_dir / 'phienam_bridge.txt'}")
    print(f"    - {output_dir / 'viet_dich.txt'}")


def main():
    parser = argparse.ArgumentParser(description="Bóc tách cấu trúc Section Triplet theo Anchor CBETA.")
    parser.add_argument("--input_dir", type=str, default="data_processed/02_decoded_txt")
    parser.add_argument("--output_dir", type=str, default="data_processed/03_sections")
    args = parser.parse_args()
    run_parsing(Path(args.input_dir), Path(args.output_dir))


if __name__ == "__main__":
    main()
