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
import sys
import json
import time
import difflib
import argparse
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Tuple, Optional


BOOK_SECTION_PROFILES: Dict[str, Dict[str, str]] = {
    "bachtruong": {
        "default_input_dir": "data_processed/02_decoded_txt",
        "default_output_dir": "data_processed/03_sections",
    },
    "bangcusi": {
        "default_input_dir": "data_processed_bangcusi/02_decoded_txt",
        "default_output_dir": "data_processed_bangcusi/03_sections",
    },
    "baovuong": {
        "default_input_dir": "data_processed_baovuong/02_decoded_txt",
        "default_output_dir": "data_processed_baovuong/03_sections",
    },
}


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


def _is_cjk_char_ext(ch: str) -> bool:
    code = ord(ch)
    return (
        (0x4E00 <= code <= 0x9FFF)
        or (0x3400 <= code <= 0x4DBF)
        or (0xF900 <= code <= 0xFAFF)
    )


def _is_cjk_line_bangcusi(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    cjk = sum(1 for ch in s if _is_cjk_char_ext(ch))
    return cjk > len(s) * 0.3


def _extract_page_aware_lines(text: str) -> List[Tuple[int, str]]:
    """
    Chuyển văn bản có banner '=== TRANG X ===' thành danh sách (page_num, line_text)
    để vừa loại banner khỏi nội dung vừa truy vết chính xác trang bắt đầu–kết thúc.
    """
    out: List[Tuple[int, str]] = []
    current_page = 1
    for line in text.splitlines():
        s = line.strip()
        m_page = PAGE_BANNER_PATTERN.match(s)
        if m_page:
            current_page = int(m_page.group(1))
            continue
        out.append((current_page, s))
    return out


def _format_pages(pages: List[int]) -> str:
    if not pages:
        return "1"
    min_p, max_p = min(pages), max(pages)
    return str(min_p) if min_p == max_p else f"{min_p}-{max_p}"


def _split_poem_triplet(
    lines_with_pages: List[Tuple[int, str]],
    stop_at_cu: bool = False,
) -> Tuple[List[str], List[str], List[str], str]:
    """
    Tách một block thơ kệ thành (han_lines, phienam_lines, viet_lines, pages_str).
    Nếu stop_at_cu=True (dùng cho mục 17. Lịch Đại Tản Văn), dừng thu thập vế Việt
    ngay khi gặp đoạn văn xuôi bắt đầu bằng 'Cử:'.
    """
    han_lines: List[str] = []
    phienam_lines: List[str] = []
    viet_lines: List[str] = []
    used_pages: List[int] = []
    in_dich = False

    for pno, s in lines_with_pages:
        if not s:
            continue
        if s == "---o0o---":
            if in_dich:
                break
            continue
        if stop_at_cu and re.match(r"^Cử\s*[:：]\s*$", s, re.IGNORECASE):
            break
        if re.match(r"^Dịch\s*[:：]\s*$", s, re.IGNORECASE):
            in_dich = True
            continue

        used_pages.append(pno)
        if not in_dich:
            if _is_cjk_line_bangcusi(s):
                han_lines.append(normalize_cjk_compat(s))
            else:
                phienam_lines.append(s)
        else:
            viet_lines.append(s)

    return han_lines, phienam_lines, viet_lines, _format_pages(used_pages)


def parse_bangcusi_stream_a(vi_decoded_text: str) -> List[Dict[str, Any]]:
    """
    Luồng A cho Bàng Cư Sĩ Ngữ Lục: bóc tách trực tiếp từ vi_decoded.txt toàn bộ
    6 bài thơ trong '17. Lịch Đại Tản Văn' và 172 bài trong 'Những Bài Kệ Của Bàng Uẩn'.
    """
    all_lines = _extract_page_aware_lines(vi_decoded_text)

    s17_idx: Optional[int] = None
    ke_idx: Optional[int] = None
    for idx, (_, s) in enumerate(all_lines):
        if s17_idx is None and re.match(r"^17\.\s*Lịch Đại Tản Văn\b", s):
            s17_idx = idx
        elif ke_idx is None and re.match(r"^Những Bài Kệ Của Bàng Uẩn\b", s):
            ke_idx = idx

    if s17_idx is None or ke_idx is None or s17_idx >= ke_idx:
        raise ValueError("Không tìm thấy ranh giới '17. Lịch Đại Tản Văn' và 'Những Bài Kệ Của Bàng Uẩn'.")

    blocks: List[Dict[str, Any]] = []

    # 1. Bóc tách 6 bài thơ trong mục 17. Lịch Đại Tản Văn
    s17_lines = all_lines[s17_idx + 1 : ke_idx]
    s17_starts: List[Tuple[int, int, str]] = []
    for rel_i, (_, s) in enumerate(s17_lines):
        m = re.match(r"^([1-6])\s*(?:\.\s*-?|-)\s*(.+)$", s)
        if m:
            s17_starts.append((rel_i, int(m.group(1)), m.group(2).strip()))

    for idx_pos, (start_i, num, author_title) in enumerate(s17_starts):
        end_i = s17_starts[idx_pos + 1][0] if idx_pos + 1 < len(s17_starts) else len(s17_lines)
        sub_lines = s17_lines[start_i + 1 : end_i]
        han_lines, pa_lines, vi_lines, pages_str = _split_poem_triplet(sub_lines, stop_at_cu=True)
        anchor = f"s17_{num:02d}"
        blocks.append({
            "block_id": f"bcs_{anchor}",
            "main_anchor": anchor,
            "sub_anchors": [anchor],
            "volume": 3,
            "pages": pages_str,
            "block_type": "poem",
            "title_han": "",
            "title_phienam": "",
            "title_viet": f"17.{num} {author_title}",
            "han_text": "\n".join(han_lines),
            "phienam_text": "\n".join(pa_lines),
            "viet_text": "\n".join(vi_lines),
            "han_line_count": len(han_lines),
            "viet_line_count": len(vi_lines),
            "line_matched": len(han_lines) == len(vi_lines),
        })

    # 2. Bóc tách 172 bài kệ trong Những Bài Kệ Của Bàng Uẩn
    ke_lines = all_lines[ke_idx + 1 :]
    ke_starts: List[Tuple[int, int]] = []
    for rel_i, (_, s) in enumerate(ke_lines):
        m = re.match(r"^Bài\s+[Ss]ố\s+(\d+)\s*$", s)
        if m:
            ke_starts.append((rel_i, int(m.group(1))))

    for idx_pos, (start_i, num) in enumerate(ke_starts):
        end_i = ke_starts[idx_pos + 1][0] if idx_pos + 1 < len(ke_starts) else len(ke_lines)
        sub_lines = ke_lines[start_i + 1 : end_i]
        han_lines, pa_lines, vi_lines, pages_str = _split_poem_triplet(sub_lines, stop_at_cu=False)
        anchor = f"ke_{num:03d}"
        blocks.append({
            "block_id": f"bcs_{anchor}",
            "main_anchor": anchor,
            "sub_anchors": [anchor],
            "volume": 2,
            "pages": pages_str,
            "block_type": "poem",
            "title_han": "",
            "title_phienam": "",
            "title_viet": f"Bài số {num:02d}",
            "han_text": "\n".join(han_lines),
            "phienam_text": "\n".join(pa_lines),
            "viet_text": "\n".join(vi_lines),
            "han_line_count": len(han_lines),
            "viet_line_count": len(vi_lines),
            "line_matched": len(han_lines) == len(vi_lines),
        })

    return blocks


def build_han_diff_warnings(
    poem_blocks: List[Dict[str, Any]],
    zh_decoded_text: str,
) -> Dict[str, Any]:
    """
    Đối chiếu tự động chữ Hán trong các block thơ kệ của bản Vi với zh_decoded.txt
    bằng n-gram voting + difflib.SequenceMatcher. Chỉ xuất log cảnh báo dị bản /
    nghi gõ nhầm, tuyệt đối không chỉnh sửa text trong poem_blocks.
    """
    zh_lines = [s for _, s in _extract_page_aware_lines(zh_decoded_text)]
    zh_chars: List[str] = []
    zh_end_punct: List[bool] = []
    for line in zh_lines:
        for ch in line:
            if _is_cjk_char_ext(ch):
                zh_chars.append(ch)
                zh_end_punct.append(False)
            elif ch in "。！？" and zh_end_punct:
                zh_end_punct[-1] = True
    zh_cjk = "".join(zh_chars)

    ngram_size = 5
    ngram_index: Dict[str, List[int]] = defaultdict(list)
    for i in range(max(0, len(zh_cjk) - ngram_size + 1)):
        ngram_index[zh_cjk[i : i + ngram_size]].append(i)

    exact_match_count = 0
    diff_count = 0
    not_found_count = 0
    warnings: List[Dict[str, Any]] = []

    for blk in poem_blocks:
        vi_cjk = "".join(ch for ch in blk["han_text"] if _is_cjk_char_ext(ch))
        if len(vi_cjk) < ngram_size:
            not_found_count += 1
            warnings.append({
                "block_id": blk["block_id"],
                "title": blk["title_viet"],
                "pages": blk["pages"],
                "status": "not_found_in_zh",
                "similarity": 0.0,
                "vi_han": vi_cjk,
                "zh_han": "",
                "diffs": [],
            })
            continue

        votes: Counter = Counter()
        for i in range(len(vi_cjk) - ngram_size + 1):
            gram = vi_cjk[i : i + ngram_size]
            for pos in ngram_index.get(gram, ()):
                votes[pos - i] += 1

        if not votes:
            not_found_count += 1
            warnings.append({
                "block_id": blk["block_id"],
                "title": blk["title_viet"],
                "pages": blk["pages"],
                "status": "not_found_in_zh",
                "similarity": 0.0,
                "vi_han": vi_cjk,
                "zh_han": "",
                "diffs": [],
            })
            continue

        best_ratio = -1.0
        best_zh_span = ""
        best_sm: Optional[difflib.SequenceMatcher] = None
        L = len(vi_cjk)

        for est_start, _ in votes.most_common(5):
            win_start = max(0, est_start - 15)
            win_end = min(len(zh_cjk), est_start + L + 15)
            window = zh_cjk[win_start:win_end]

            sm_win = difflib.SequenceMatcher(None, vi_cjk, window, autojunk=False)
            mblocks = [mb for mb in sm_win.get_matching_blocks() if mb.size > 0]
            if not mblocks:
                continue

            first_mb, last_mb = mblocks[0], mblocks[-1]
            span_start = max(0, first_mb.b - first_mb.a)
            span_end = min(len(window), (last_mb.b + last_mb.size) + (L - (last_mb.a + last_mb.size)))
            abs_start = win_start + span_start
            abs_end = win_start + span_end
            if abs_end > 0 and abs_end < len(zh_cjk) and not zh_end_punct[abs_end - 1]:
                for k in range(abs_end, min(len(zh_cjk), abs_end + 5)):
                    if zh_end_punct[k]:
                        abs_end = k + 1
                        break
            zh_span = zh_cjk[abs_start:abs_end]

            sm_exact = difflib.SequenceMatcher(None, vi_cjk, zh_span, autojunk=False)
            ratio = sm_exact.ratio()
            if ratio > best_ratio:
                best_ratio = ratio
                best_zh_span = zh_span
                best_sm = sm_exact

        if best_ratio < 0.70 or best_sm is None:
            not_found_count += 1
            warnings.append({
                "block_id": blk["block_id"],
                "title": blk["title_viet"],
                "pages": blk["pages"],
                "status": "not_found_in_zh",
                "similarity": round(max(best_ratio, 0.0), 4),
                "vi_han": vi_cjk,
                "zh_han": best_zh_span,
                "diffs": [],
            })
        elif vi_cjk == best_zh_span:
            exact_match_count += 1
        else:
            diff_count += 1
            diffs = [
                {
                    "op": tag,
                    "vi_pos": [i1, i2],
                    "vi_sub": vi_cjk[i1:i2],
                    "zh_pos": [j1, j2],
                    "zh_sub": best_zh_span[j1:j2],
                }
                for tag, i1, i2, j1, j2 in best_sm.get_opcodes()
                if tag != "equal"
            ]
            warnings.append({
                "block_id": blk["block_id"],
                "title": blk["title_viet"],
                "pages": blk["pages"],
                "status": "diff",
                "similarity": round(best_ratio, 4),
                "vi_han": vi_cjk,
                "zh_han": best_zh_span,
                "diffs": diffs,
            })

    return {
        "total_poems": len(poem_blocks),
        "exact_match_count": exact_match_count,
        "diff_count": diff_count,
        "not_found_count": not_found_count,
        "warning_count": len(warnings),
        "warnings": warnings,
    }


def _join_lines_with_page_map(
    lines_with_pages: List[Tuple[int, str]],
    sep: str,
) -> Tuple[str, List[Tuple[int, int]]]:
    """
    Ghép danh sách (page_num, line_text) thành một chuỗi văn bản liên tục và
    trả về bảng ánh xạ (char_offset, page_num) để truy vết trang cho từng lát cắt.
    """
    chunks: List[str] = []
    page_markers: List[Tuple[int, int]] = []
    char_offset = 0

    for pno, s in lines_with_pages:
        if sep == "" and not s:
            continue
        page_markers.append((char_offset, pno))
        chunks.append(s)
        char_offset += len(s) + len(sep)

    return sep.join(chunks), page_markers


def _slice_by_markers(
    text: str,
    start_marker: str,
    end_marker: Optional[str],
    include_start: bool = True,
    include_end: bool = False,
    search_from: int = 0,
) -> Tuple[str, int, int]:
    """
    Cắt chính xác đoạn văn bản theo cặp mốc start_marker / end_marker.
    Báo lỗi ngay nếu thiếu mốc để tránh cắt lệch âm thầm.
    """
    idx_start = text.find(start_marker, search_from)
    if idx_start < 0:
        raise ValueError(f"Không tìm thấy start_marker: {start_marker!r}")

    slice_start = idx_start if include_start else idx_start + len(start_marker)

    if end_marker is None:
        slice_end = len(text)
    else:
        idx_end = text.find(end_marker, idx_start + len(start_marker))
        if idx_end < 0:
            raise ValueError(f"Không tìm thấy end_marker: {end_marker!r} (sau {start_marker!r})")
        slice_end = idx_end + len(end_marker) if include_end else idx_end

    return text[slice_start:slice_end], slice_start, slice_end


def _clean_vi_dialogue_slice(slice_text: str, strip_first_line: bool) -> str:
    lines = slice_text.splitlines()
    if strip_first_line and lines:
        lines = lines[1:]
    cleaned = [ln.strip() for ln in lines if ln.strip() and ln.strip() != "---o0o---"]
    return "\n".join(cleaned).strip()


def _pages_for_span(start_off: int, end_off: int, page_markers: List[Tuple[int, int]]) -> str:
    if not page_markers:
        return "1"
    p1 = page_at_offset(start_off, page_markers)
    p2 = page_at_offset(max(start_off, end_off - 1), page_markers)
    return _format_pages([p1, p2])


# Bảng ánh xạ tường minh 27 block Luồng B (Đối thoại 卷上 + 2 đoạn Cử mục 17).
# Mỗi phần tử gồm: (anchor, title_viet, vi_spec, zh_spans, strip_vi_first_line)
_BANGCUSI_DIALOGUE_SPECS: List[Tuple[str, str, Tuple[str, Optional[str], bool], List[Tuple[str, Optional[str], bool]], bool]] = [
    (
        "d00_tieutruyen",
        "Tiểu truyện mở đầu",
        ("Nhượng Châu cư sĩ Bàng Uẩn", "01. Đối Thoại Với Thạch Đầu", False),
        [
            ("襄州居士龐蘊", "志求真諦。", True),
            ("居士所至之處", "非格量軌轍之可拘也。", True),
        ],
        False,
    ),
    (
        "d01_thachdau",
        "01. Đối Thoại Với Thạch Đầu",
        ("01. Đối Thoại Với Thạch Đầu", "02. Đối Thoại Với Mã Tổ", False),
        [("唐貞元初，謁石頭禪師", "居士後之江西，參馬祖大師", False)],
        True,
    ),
    (
        "d02_mato",
        "02. Đối Thoại Với Mã Tổ",
        ("02. Đối Thoại Với Mã Tổ", "Đối Thoại Với Dược Sơn", False),
        [("居士後之江西，參馬祖大師", "居士到藥山禪師", False)],
        True,
    ),
    (
        "d02b_duocson",
        "Đối Thoại Với Dược Sơn",
        ("Đối Thoại Với Dược Sơn", "03. Đối Thoại Với Tế Phong", False),
        [("居士到藥山禪師", "居士到齊峰", False)],
        True,
    ),
    (
        "d03_tephong",
        "03. Đối Thoại Với Tế Phong",
        ("03. Đối Thoại Với Tế Phong", "04. Đối Thoại Với Đơn Hà", False),
        [("居士到齊峰", "丹霞天然禪師一日來訪居士", False)],
        True,
    ),
    (
        "d04_donha",
        "04. Đối Thoại Với Đơn Hà",
        ("04. Đối Thoại Với Đơn Hà", "8. -Một hôm Đơn Hà cầm một chuỗi tràng", False),
        [("丹霞天然禪師一日來訪居士", "百靈和尚一日與居士路次相逢", False)],
        True,
    ),
    (
        "d05_bachlinh",
        "05. Đối Thoại Với Bách Linh",
        ("05. Đối Thoại Với Bách Linh", "06. Đối Thoại Với Tùng Sơn", False),
        [("百靈和尚一日與居士路次相逢", "居士一日見大同普濟禪師", False)],
        True,
    ),
    (
        "d06_tungson",
        "06. Đối Thoại Với Tùng Sơn",
        ("06. Đối Thoại Với Tùng Sơn", "07. Đối Thoại Với Bản Khê", False),
        [("居士同松山和尚喫茶次", "居士問本谿和尚", False)],
        True,
    ),
    (
        "d07_bankhe",
        "07. Đối Thoại Với Bản Khê",
        ("07. Đối Thoại Với Bản Khê", "3. -Bản Khê hỏi ông:", False),
        [("居士問本谿和尚", "居士訪大梅禪師", False)],
        True,
    ),
    (
        "d08_daimai",
        "08. Đối Thoại Với Đại Mai",
        ("08. Đối Thoại Với Đại Mai", "09. Đối Thoại Với Đại Dục", False),
        [("居士訪大梅禪師", "居士到芙蓉山大", False)],
        True,
    ),
    (
        "d09_daiduc",
        "09. Đối Thoại Với Đại Dục",
        ("09. Đối Thoại Với Đại Dục", "10. Đối Thoại Với Tắc Xuyên", False),
        [("居士到芙蓉山大", "居士相看則川和尚次", False)],
        True,
    ),
    (
        "d10_tacxuyen",
        "10. Đối Thoại Với Tắc Xuyên",
        ("10. Đối Thoại Với Tắc Xuyên", "Đối Thoại Với Lạc Phổ.", False),
        [("居士相看則川和尚次", "居士到洛浦禪師", False)],
        True,
    ),
    (
        "d10b_lacpho",
        "Đối Thoại Với Lạc Phổ",
        ("Đối Thoại Với Lạc Phổ.", "11. Đối Thoại Với Thạch Lâm", False),
        [("居士到洛浦禪師", "石林和尚見居士來", False)],
        True,
    ),
    (
        "d11_thachlam",
        "11. Đối Thoại Với Thạch Lâm",
        ("11. Đối Thoại Với Thạch Lâm", "Đối Thoại Với Ngưỡng Sơn.", False),
        [("石林和尚見居士來", "居士訪仰山禪師", False)],
        True,
    ),
    (
        "d11b_nguongson",
        "Đối Thoại Với Ngưỡng Sơn",
        ("Đối Thoại Với Ngưỡng Sơn.", "12. Đối Thoại Với Cốc Ẩn Đạo Giả", False),
        [("居士訪仰山禪師", "居士訪谷隱道者", False)],
        True,
    ),
    (
        "d12_cocan",
        "12. Đối Thoại Với Cốc Ẩn Đạo Giả",
        ("12. Đối Thoại Với Cốc Ẩn Đạo Giả", "13. Đối Thoại Với Đại Đồng Phổ Tế", False),
        [("居士訪谷隱道者", "居士因在床上臥看經", False)],
        True,
    ),
    (
        "d13_daidongphote",
        "13. Đối Thoại Với Đại Đồng Phổ Tế",
        ("13. Đối Thoại Với Đại Đồng Phổ Tế", "14. Đối Thoại Với Trương Tư", False),
        [("居士一日見大同普濟禪師", "居士到長髭禪師", False)],
        True,
    ),
    (
        "d14_truongtu",
        "14. Đối Thoại Với Trương Tư",
        ("14. Đối Thoại Với Trương Tư", "Bàng Cư Sĩ Đọc Kinh.", False),
        [("居士到長髭禪師", "居士同松山和尚喫茶次", False)],
        True,
    ),
    (
        "d14b_dockinh",
        "Bàng Cư Sĩ Đọc Kinh",
        ("Bàng Cư Sĩ Đọc Kinh.", "Gặp Một Ông Tăng Hóa Duyên.", False),
        [("居士因在床上臥看經", "居士一日在洪州市賣笊籬", False)],
        True,
    ),
    (
        "d14c_tanghoaduyen",
        "Gặp Một Ông Tăng Hóa Duyên",
        ("Gặp Một Ông Tăng Hóa Duyên.", "Gặp Mục Đồng.", False),
        [("居士一日在洪州市賣笊籬", "居士一日見牧童", False)],
        True,
    ),
    (
        "d14d_mucdong",
        "Gặp Mục Đồng",
        ("Gặp Mục Đồng.", "15. Cư Sĩ Và Giảng Sư", False),
        [("居士一日見牧童", "居士甞遊講肆", False)],
        True,
    ),
    (
        "d15a_giangsu",
        "15. Cư Sĩ Và Giảng Sư (đối thoại)",
        ("15. Cư Sĩ Và Giảng Sư", "Ông bèn đọc bài kệ.", True),
        [("居士甞遊講肆", "主曰：「祇如居士意作麼生？」", True)],
        True,
    ),
    (
        "d15b_ke3bai",
        "15. Ba bài kệ (Tâm như / Dễ lại dễ / Hộ sinh)",
        ("1. Tâm như cảnh cũng như", "16. Bà Bàng Ở Chùa", False),
        [("士有偈曰：「心如境亦如", "居士一日坐次，問靈照曰", False)],
        False,
    ),
    (
        "d16b_cusi_congai",
        "Bàng cư sĩ và con gái",
        ("Bàng cư sĩ và con gái.", "Cư sĩ mất.", False),
        [
            ("居士一日在茅廬裡坐", "元和中，居士北遊襄漢", False),
            ("元和中，居士北遊襄漢", "士有偈曰：「心如境亦如", False),
            ("居士一日坐次，問靈照曰", "居士將入滅", False),
        ],
        True,
    ),
    (
        "d16c_cusimat",
        "Cư sĩ mất",
        ("Cư sĩ mất.", None, False),
        [("居士將入滅", None, False)],
        True,
    ),
]


def audit_dialogue_block_ratios(blocks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Tính tự động tỷ lệ từ Việt / chữ Hán cho từng block đối thoại và dùng ngưỡng
    Tukey IQR [Q1 - 1.5*IQR, Q3 + 1.5*IQR] để tự phát hiện các block lệch tỷ lệ.
    """
    if not blocks:
        return {
            "q1": 0.0,
            "median": 0.0,
            "q3": 0.0,
            "iqr": 0.0,
            "lower_bound": 0.0,
            "upper_bound": 0.0,
            "anomaly_count": 0,
            "anomalies": [],
            "per_block_ratios": [],
        }

    per_block: List[Dict[str, Any]] = []
    for blk in blocks:
        ratio = round(blk["viet_word_count"] / max(blk["han_char_count"], 1), 3)
        blk["vi_han_ratio"] = ratio
        per_block.append({
            "block_id": blk["block_id"],
            "title_viet": blk["title_viet"],
            "pages": blk["pages"],
            "han_char_count": blk["han_char_count"],
            "viet_word_count": blk["viet_word_count"],
            "vi_han_ratio": ratio,
        })

    sorted_ratios = sorted(item["vi_han_ratio"] for item in per_block)
    n = len(sorted_ratios)
    q1 = sorted_ratios[n // 4]
    median = sorted_ratios[n // 2]
    q3 = sorted_ratios[(3 * n) // 4]
    iqr = round(q3 - q1, 3)
    lower_bound = round(q1 - 1.5 * iqr, 3)
    upper_bound = round(q3 + 1.5 * iqr, 3)

    anomalies: List[Dict[str, Any]] = []
    for item in per_block:
        r = item["vi_han_ratio"]
        if r < lower_bound or r > upper_bound:
            anomalies.append({
                **item,
                "direction": "too_high" if r > upper_bound else "too_low",
            })

    return {
        "q1": q1,
        "median": median,
        "q3": q3,
        "iqr": iqr,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
        "anomaly_count": len(anomalies),
        "anomalies": anomalies,
        "per_block_ratios": per_block,
    }


def parse_bangcusi_stream_b(
    vi_decoded_text: str,
    zh_decoded_text: str,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """
    Luồng B cho Bàng Cư Sĩ Ngữ Lục: bóc tách & khóa block 1-1 cho toàn bộ 25 block
    đối thoại/tiểu truyện (tr. 6-24 Vi <-> tr. 1-8 Zh) và 2 đoạn 'Cử:' (tr. 25-27 Vi <-> tr. 29 Zh).
    """
    vi_all = _extract_page_aware_lines(vi_decoded_text)
    zh_all = _extract_page_aware_lines(zh_decoded_text)

    vi_s17_idx = next(i for i, (_, s) in enumerate(vi_all) if re.match(r"^17\.\s*Lịch Đại Tản Văn\b", s))
    vi_ke_idx = next(i for i, (_, s) in enumerate(vi_all) if re.match(r"^Những Bài Kệ Của Bàng Uẩn\b", s))

    zh_poem_idx = next(i for i, (_, s) in enumerate(zh_all) if s == "詩")
    zh_zan_idx = next(i for i, (_, s) in enumerate(zh_all) if s.startswith("歷代讚文"))

    vi_diag_text, vi_diag_pages = _join_lines_with_page_map(vi_all[:vi_s17_idx], sep="\n")
    vi_s17_text, vi_s17_pages = _join_lines_with_page_map(vi_all[vi_s17_idx:vi_ke_idx], sep="\n")

    # Bỏ dòng tiêu đề '語錄' đầu trang 1 Zh nếu có
    zh_v1_lines = [item for item in zh_all[:zh_poem_idx] if item[1] != "語錄"]
    zh_v1_text, zh_v1_pages = _join_lines_with_page_map(zh_v1_lines, sep="")
    zh_s17_text, zh_s17_pages = _join_lines_with_page_map(zh_all[zh_zan_idx:], sep="")

    blocks: List[Dict[str, Any]] = []
    zh_v1_covered_cjk = 0

    for anchor, title_viet, vi_spec, zh_spans, strip_vi_first in _BANGCUSI_DIALOGUE_SPECS:
        vi_start_m, vi_end_m, vi_inc_end = vi_spec
        vi_slice_raw, v_s_off, v_e_off = _slice_by_markers(
            vi_diag_text, vi_start_m, vi_end_m, include_start=True, include_end=vi_inc_end
        )
        viet_text = _clean_vi_dialogue_slice(vi_slice_raw, strip_first_line=strip_vi_first)
        vi_pages_str = _pages_for_span(v_s_off, v_e_off, vi_diag_pages)

        zh_parts: List[str] = []
        zh_page_nums: List[int] = []
        for z_start_m, z_end_m, z_inc_end in zh_spans:
            z_slice, z_s_off, z_e_off = _slice_by_markers(
                zh_v1_text, z_start_m, z_end_m, include_start=True, include_end=z_inc_end
            )
            zh_parts.append(z_slice.strip())
            zh_page_nums.append(page_at_offset(z_s_off, zh_v1_pages))
            zh_page_nums.append(page_at_offset(max(z_s_off, z_e_off - 1), zh_v1_pages))

        han_text = normalize_cjk_compat("\n".join(p for p in zh_parts if p).strip())
        zh_pages_str = _format_pages(zh_page_nums)
        han_cjk_cnt = sum(1 for ch in han_text if _is_cjk_char_ext(ch))
        zh_v1_covered_cjk += han_cjk_cnt

        blocks.append({
            "block_id": f"bcs_{anchor}",
            "main_anchor": anchor,
            "sub_anchors": [anchor],
            "volume": 1,
            "pages": f"Vi:{vi_pages_str}|Zh:{zh_pages_str}",
            "block_type": "dialogue",
            "title_han": "",
            "title_phienam": "",
            "title_viet": title_viet,
            "han_text": han_text,
            "phienam_text": "",
            "viet_text": viet_text,
            "han_char_count": han_cjk_cnt,
            "viet_word_count": len(viet_text.split()),
        })

    # Thêm 2 đoạn 'Cử:' trong mục 17. Lịch Đại Tản Văn
    cu_specs = [
        (
            "d17_cu1_mato",
            "17.2 Cử: Cư sĩ hỏi Mã Đại sư",
            ("2. Kinh Sơn", "3-Đông Lâm Quế lão."),
            ("舉：「居士問馬大師", "東林珪老"),
        ),
        (
            "d17_cu2_nguongson",
            "17.5 Cử: Cư sĩ hỏi Ngưỡng Sơn",
            ("5-Bạch Vân Đoan", "6-Phổ Nguyện Tuấn"),
            ("舉：「居士問仰山", "兩箇八文為十六"),
        ),
    ]

    for anchor, title_viet, (vi_ctx_start, vi_ctx_end), (zh_start_m, zh_end_m) in cu_specs:
        vi_ctx, ctx_s_off, _ = _slice_by_markers(vi_s17_text, vi_ctx_start, vi_ctx_end, include_start=True, include_end=False)
        cu_rel_idx = vi_ctx.find("Cử:")
        if cu_rel_idx < 0:
            raise ValueError(f"Không tìm thấy đoạn 'Cử:' trong {anchor}")
        v_s_off = ctx_s_off + cu_rel_idx
        v_e_off = ctx_s_off + len(vi_ctx)
        viet_text = _clean_vi_dialogue_slice(vi_ctx[cu_rel_idx:], strip_first_line=True)
        vi_pages_str = _pages_for_span(v_s_off, v_e_off, vi_s17_pages)

        zh_slice, z_s_off, z_e_off = _slice_by_markers(
            zh_s17_text, zh_start_m, zh_end_m, include_start=True, include_end=False
        )
        han_text = normalize_cjk_compat(zh_slice.strip())
        zh_pages_str = _pages_for_span(z_s_off, z_e_off, zh_s17_pages)
        han_cjk_cnt = sum(1 for ch in han_text if _is_cjk_char_ext(ch))

        blocks.append({
            "block_id": f"bcs_{anchor}",
            "main_anchor": anchor,
            "sub_anchors": [anchor],
            "volume": 1,
            "pages": f"Vi:{vi_pages_str}|Zh:{zh_pages_str}",
            "block_type": "dialogue",
            "title_han": "",
            "title_phienam": "",
            "title_viet": title_viet,
            "han_text": han_text,
            "phienam_text": "",
            "viet_text": viet_text,
            "han_char_count": han_cjk_cnt,
            "viet_word_count": len(viet_text.split()),
        })

    ratio_audit = audit_dialogue_block_ratios(blocks)
    total_v1_cjk = sum(1 for ch in zh_v1_text if _is_cjk_char_ext(ch))
    coverage_pct = round(zh_v1_covered_cjk / max(total_v1_cjk, 1) * 100, 2)

    audit = {
        "total_dialogue_blocks": len(blocks),
        "zh_vol1_total_cjk": total_v1_cjk,
        "zh_vol1_covered_cjk": zh_v1_covered_cjk,
        "zh_vol1_coverage_pct": coverage_pct,
        "ratio_audit": ratio_audit,
        "unpaired_exclusions": [
            {
                "side": "Vi",
                "title": "04. Đối Thoại Với Đơn Hà (mục 8 — chuỗi tràng)",
                "pages": "Vi:12",
                "reason": "Bản Zh - X1336.pdf kết thúc mục Đơn Hà ở chuyện 7 (誰是落便宜者？), không có chuyện 8.",
            },
            {
                "side": "Vi",
                "title": "07. Đối Thoại Với Bản Khê (mục 3 — Đạt Ma Tây lai)",
                "pages": "Vi:15-16",
                "reason": "Bản Zh - X1336.pdf kết thúc mục Bản Khê ở chuyện 2 (是什麼？是什麼？), không có chuyện 3.",
            },
            {
                "side": "Vi",
                "title": "16. Bà Bàng Ở Chùa",
                "pages": "Vi:23",
                "reason": "Không tồn tại đoạn đối thoại này trong bản nguồn Zh - X1336.pdf.",
            },
            {
                "side": "Zh",
                "title": "Bài kệ đáp giảng sư (無我復無人...)",
                "pages": "Zh:7",
                "reason": "Bản Vi mục 15 thay thế bằng 3 bài kệ (d15b_ke3bai: Tâm như / Dễ lại dễ / Hộ sinh) từ cuối quyển thượng.",
            },
        ],
    }
    return blocks, audit


def _run_bachtruong_parsing(input_dir: Path, output_dir: Path) -> None:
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

    print(f"\n[✓] Tổng {len(all_blocks)} Section Blocks")
    print(f"    - {output_dir / 'han_full.txt'}")
    print(f"    - {output_dir / 'phienam_bridge.txt'}")
    print(f"    - {output_dir / 'viet_dich.txt'}")


def _run_bangcusi_parsing(input_dir: Path, output_dir: Path) -> None:
    vi_path = input_dir / "vi_decoded.txt"
    zh_path = input_dir / "zh_decoded.txt"
    if not vi_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file {vi_path}")

    vi_text = vi_path.read_text(encoding="utf-8")
    poem_blocks = parse_bangcusi_stream_a(vi_text)

    json_path = output_dir / "poems_sections.json"
    json_path.write_text(
        json.dumps(poem_blocks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    han_out, pa_out, vi_out = [], [], []
    for b in poem_blocks:
        han_out.append(f"### [{b['main_anchor']}] {b['title_viet']} (tr.{b['pages']})\n{b['han_text']}\n")
        pa_out.append(f"### [{b['main_anchor']}] {b['title_viet']} (tr.{b['pages']})\n{b['phienam_text']}\n")
        vi_out.append(f"### [{b['main_anchor']}] {b['title_viet']} (tr.{b['pages']})\n{b['viet_text']}\n")

    (output_dir / "han_full.txt").write_text("\n".join(han_out), encoding="utf-8")
    (output_dir / "phienam_bridge.txt").write_text("\n".join(pa_out), encoding="utf-8")
    (output_dir / "viet_dich.txt").write_text("\n".join(vi_out), encoding="utf-8")

    s17_count = sum(1 for b in poem_blocks if b["main_anchor"].startswith("s17_"))
    ke_count = sum(1 for b in poem_blocks if b["main_anchor"].startswith("ke_"))
    matched_blocks = [b for b in poem_blocks if b["line_matched"]]
    mismatched_blocks = [b for b in poem_blocks if not b["line_matched"]]
    empty_h = sum(1 for b in poem_blocks if not b["han_text"])
    empty_p = sum(1 for b in poem_blocks if not b["phienam_text"])
    empty_v = sum(1 for b in poem_blocks if not b["viet_text"])

    print(f"\n[*] Luồng A (Bàng Cư Sĩ): {len(poem_blocks)} block thơ ({s17_count} mục 17 + {ke_count} bài kệ)")
    print(f"    - Thiếu vế: Hán={empty_h}, Phiên âm={empty_p}, Việt={empty_v}")
    print(
        f"    - Khớp dòng 1-1: {len(matched_blocks)}/{len(poem_blocks)} bài "
        f"({sum(b['han_line_count'] for b in matched_blocks):,} dòng)"
    )
    print(
        f"    - Lệch số dòng:  {len(mismatched_blocks)} bài -> "
        f"{[(b['block_id'], b['han_line_count'], b['viet_line_count']) for b in mismatched_blocks]}"
    )
    print(f"    -> Đã xuất: {json_path}")

    if zh_path.exists():
        zh_text = zh_path.read_text(encoding="utf-8")
        diff_report = build_han_diff_warnings(poem_blocks, zh_text)
        diff_path = output_dir / "han_diff_warnings.json"
        diff_path.write_text(json.dumps(diff_report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"\n[*] Đối chiếu chữ Hán Luồng A Vi vs Zh (chỉ xuất log, không sửa text): "
            f"khớp 100%={diff_report['exact_match_count']}, "
            f"có khác biệt={diff_report['diff_count']}, "
            f"không tìm thấy ở Zh={diff_report['not_found_count']}"
        )
        print(f"    -> Đã xuất log: {diff_path}")

        # Luồng B: 27 block Đối thoại (卷上 + 2 đoạn Cử mục 17)
        diag_blocks, diag_audit = parse_bangcusi_stream_b(vi_text, zh_text)
        diag_json_path = output_dir / "dialogues_sections.json"
        diag_json_path.write_text(
            json.dumps(diag_blocks, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        diag_han_out, diag_vi_out = [], []
        for b in diag_blocks:
            diag_han_out.append(f"### [{b['main_anchor']}] {b['title_viet']} ({b['pages']})\n{b['han_text']}\n")
            diag_vi_out.append(f"### [{b['main_anchor']}] {b['title_viet']} ({b['pages']})\n{b['viet_text']}\n")

        (output_dir / "dialogues_han.txt").write_text("\n".join(diag_han_out), encoding="utf-8")
        (output_dir / "dialogues_viet.txt").write_text("\n".join(diag_vi_out), encoding="utf-8")

        diag_audit_path = output_dir / "dialogue_coverage_audit.json"
        diag_audit_path.write_text(json.dumps(diag_audit, ensure_ascii=False, indent=2), encoding="utf-8")

        d_empty_h = sum(1 for b in diag_blocks if not b["han_text"])
        d_empty_v = sum(1 for b in diag_blocks if not b["viet_text"])
        print(f"\n[*] Luồng B (Đối thoại & 2 đoạn Cử): {len(diag_blocks)} blocks")
        print(f"    - Thiếu vế: Hán={d_empty_h}, Việt={d_empty_v}")
        print(
            f"    - Độ phủ chữ Hán 卷上: {diag_audit['zh_vol1_covered_cjk']:,}/{diag_audit['zh_vol1_total_cjk']:,} "
            f"({diag_audit['zh_vol1_coverage_pct']}%)"
        )
        ratio_audit = diag_audit["ratio_audit"]
        print(
            f"    - Kiểm định tỷ lệ Việt/Hán (Tukey IQR): khoảng chuẩn "
            f"[{ratio_audit['lower_bound']}, {ratio_audit['upper_bound']}] "
            f"(median={ratio_audit['median']}), ngoại lai={ratio_audit['anomaly_count']}"
        )
        for anom in ratio_audit["anomalies"]:
            print(
                f"      * [!] {anom['block_id']} ({anom['pages']}): "
                f"ratio={anom['vi_han_ratio']} ({anom['direction']})"
            )
        print(f"    -> Đã xuất: {diag_json_path}")
        print(f"    -> {output_dir / 'dialogues_han.txt'}")
        print(f"    -> {output_dir / 'dialogues_viet.txt'}")
        print(f"    -> {diag_audit_path}")


_BAOVUONG_SECTION_SPECS: List[
    Tuple[str, int, str, str, str, str, Optional[str], bool, str, Optional[str], bool]
] = [
    ("s01", 1, "prose", "刻寶王三昧念佛直指序", "1. Lời giới thiệu của Đại sư Ngẫu Ích",
     "1. Lời giới thiệu của Đại sư Ngẫu Ích", "2. Lời tựa", False,
     "刻寶王三昧念佛直指序", "寶王三昧念佛直指卷上(并序)", False),
    ("s02", 1, "prose", "寶王三昧念佛直指卷上(并序)", "2. Lời tựa",
     "2. Lời tựa", "3. Y, Chánh cõi Cực-Lạc", False,
     "寶王三昧念佛直指卷上(并序)", "極樂依正第一", False),
    ("s03", 1, "prose", "極樂依正第一", "3. Y, Chánh cõi Cực-Lạc",
     "3. Y, Chánh cõi Cực-Lạc", "4. Phá vọng hiển chơn", False,
     "極樂依正第一", "斥妄顯真第二", False),
    ("s04", 1, "prose", "斥妄顯真第二", "4. Phá vọng hiển chơn",
     "4. Phá vọng hiển chơn", "5. Trách cứ nhận thức sai lầm", False,
     "斥妄顯真第二", "呵謬解第三", False),
    ("s05", 1, "prose", "呵謬解第三", "5. Trách cứ nhận thức sai lầm",
     "5. Trách cứ nhận thức sai lầm", "6. Phân tích tâm Phật, quán huệ", False,
     "呵謬解第三", "正明心佛觀慧第四", False),
    ("s06", 1, "prose", "正明心佛觀慧第四", "6. Phân tích tâm Phật, quán huệ",
     "6. Phân tích tâm Phật, quán huệ", "7. Tôn tượng Phật tại Đạo tràng", False,
     "正明心佛觀慧第四", "道場尊像念佛正觀第五", False),
    ("s07", 1, "prose", "道場尊像念佛正觀第五", "7. Tôn tượng Phật tại Đạo tràng",
     "7. Tôn tượng Phật tại Đạo tràng", "8. Phá thuyết chấp không", False,
     "道場尊像念佛正觀第五", "闢斷空邪說第六", False),
    ("s08", 1, "prose", "闢斷空邪說第六", "8. Phá thuyết chấp không",
     "8. Phá thuyết chấp không", "9. Khai thị thiền tịnh không hai", False,
     "闢斷空邪說第六", "開示禪佛不二法門第七", False),
    ("s09a", 1, "prose", "開示禪佛不二法門第七 (phần 1)", "9. Khai thị thiền tịnh không hai (phần 1)",
     "9. Khai thị thiền tịnh không hai", "Hỏi: Pháp môn niệm Phật đặc biệt như vậy", False,
     "開示禪佛不二法門第七", "問：此念佛法門若如此奇特", False),
    ("s09b", 1, "prose", "開示禪佛不二法門第七 (phần 2)", "9. Khai thị thiền tịnh không hai (phần 2)",
     "Hỏi: Pháp môn niệm Phật đặc biệt như vậy", "10. Giải thích tâm chán Ta bà vui về Cực-Lạc", True,
     "問：此念佛法門若如此奇特", "示諸佛二土折攝法門第八", True),
    ("s10", 1, "prose", "示諸佛二土折攝法門第八", "10. Giải thích tâm chán Ta bà vui về Cực-Lạc",
     "10. Giải thích tâm chán Ta bà vui về Cực-Lạc", "11. Khuyến tu.", False,
     "示諸佛二土折攝法門第八", "勸修第九", False),
    ("s11", 1, "prose", "勸修第九", "11. Khuyến tu.",
     "11. Khuyến tu.", "12. Khuyên giữ giới sát sanh", False,
     "勸修第九", "勸戒殺第十", False),
    ("s12", 2, "prose", "勸戒殺第十", "12. Khuyên giữ giới sát sanh",
     "12. Khuyên giữ giới sát sanh", "13. Khuyên giữ các giới", False,
     "勸戒殺第十", "勸持眾戒第十一", False),
    ("s13", 2, "prose", "勸持眾戒第十一", "13. Khuyên giữ các giới",
     "13. Khuyên giữ các giới", "14. Khuyên nỗ lực tinh tấn", False,
     "勸持眾戒第十一", "勉起精進力第十二", False),
    ("s14a", 2, "prose", "勉起精進力第十二 (phần đầu)", "14. Khuyên nỗ lực tinh tấn (phần đầu)",
     "14. Khuyên nỗ lực tinh tấn", "Nại ma lạt đát nạp", False,
     "勉起精進力第十二", "奈麻辣怛納", False),
    ("s14b_mantra", 2, "mantra", "拔一切輕重業障得生淨土陀羅尼", "14. Đà-la-ni Vãng Sanh",
     "Nại ma lạt đát nạp", "Cũng có tên là “Vô-Lượng-Thọ Như-Lai căn bổn” chơn ngôn", True,
     "奈麻辣怛納", "亦名無量壽如來根本真言。", True),
    ("s14c", 2, "prose", "勉起精進力第十二 (kết)", "14. Khuyên nỗ lực tinh tấn (kết)",
     "Cũng có tên là “Vô-Lượng-Thọ Như-Lai căn bổn” chơn ngôn", "15. Chánh hạnh", True,
     "亦名無量壽如來根本真言。", "正行第十三", True),
    ("s15", 2, "prose", "正行第十三", "15. Chánh hạnh",
     "15. Chánh hạnh", "16. Biện minh phương cách tu tam muội", False,
     "正行第十三", "別明客途所修三昧第十四", False),
    ("s16", 2, "prose", "別明客途所修三昧第十四", "16. Biện minh phương cách tu tam muội",
     "16. Biện minh phương cách tu tam muội", "17. Nghi thức tu Tam muội", False,
     "別明客途所修三昧第十四", "三昧儀式第十五", False),
    ("s17", 2, "prose", "三昧儀式第十五", "17. Nghi thức tu Tam muội",
     "17. Nghi thức tu Tam muội", "18. Tán thán đức hóa độ của Phật", False,
     "三昧儀式第十五", "揚佛下化之力第十六", False),
    ("s18", 2, "prose", "揚佛下化之力第十六", "18. Tán thán đức hóa độ của Phật",
     "18. Tán thán đức hóa độ của Phật", "19. Mười điều chướng ngại", False,
     "揚佛下化之力第十六", "十大礙行第十七", False),
    ("s19", 2, "prose", "十大礙行第十七", "19. Mười điều chướng ngại",
     "19. Mười điều chướng ngại", "20. Nghĩa nhứt hạnh Tam muội.", False,
     "十大礙行第十七", "羅顯眾義第十八", False),
    ("s20", 2, "prose", "羅顯眾義第十八", "20. Nghĩa nhứt hạnh Tam muội.",
     "20. Nghĩa nhứt hạnh Tam muội.", "21. Hiển thị một nguyện gồm đủ bốn nghĩa", False,
     "羅顯眾義第十八", "獨示一願四義之門第十九", False),
    ("s21", 2, "prose", "獨示一願四義之門第十九", "21. Hiển thị một nguyện gồm đủ bốn nghĩa",
     "21. Hiển thị một nguyện gồm đủ bốn nghĩa", "22. Giải thích nghĩa niệm Phật tiêu tội", False,
     "獨示一願四義之門第十九", "示念佛滅罪義門第二十", False),
    ("s22", 2, "prose", "示念佛滅罪義門第二十", "22. Giải thích nghĩa niệm Phật tiêu tội",
     "22. Giải thích nghĩa niệm Phật tiêu tội", "23. Lược thuật chư Tổ vãng sanh", False,
     "示念佛滅罪義門第二十", "略示列祖行門第二十一", False),
    ("s23", 2, "prose", "略示列祖行門第二十一", "23. Lược thuật chư Tổ vãng sanh",
     "23. Lược thuật chư Tổ vãng sanh", "22. Hồi hướng, khuyên cầu vãng sanh", False,
     "略示列祖行門第二十一", "正示迴向普勸往生第二十二", False),
    ("s24a", 2, "prose", "正示迴向普勸往生第二十二 (phần đầu)", "24. Hồi hướng, khuyên cầu vãng sanh (phần đầu)",
     "22. Hồi hướng, khuyên cầu vãng sanh", "Thế giới Cực-Lạc rất thanh tịnh,", False,
     "正示迴向普勸往生第二十二", "極樂世界最清淨，\u3000莊嚴微妙超世間，", False),
    ("s24b_gatha", 2, "gatha", "正示迴向普勸往生第二十二 (kệ)", "24. Hồi hướng, khuyên cầu vãng sanh (kệ)",
     "Thế giới Cực-Lạc rất thanh tịnh,", "Nguyện cho tập pháp môn này", True,
     "極樂世界最清淨，\u3000莊嚴微妙超世間，", "又願此集法門常在世間", True),
    ("s24c", 2, "prose", "正示迴向普勸往生第二十二 (kết)", "24. Hồi hướng, khuyên cầu vãng sanh (kết)",
     "Nguyện cho tập pháp môn này", "Phụ Lục 1: Niệm Phật phá vọng", True,
     "又願此集法門常在世間", "附破妄念佛說(一名直指心要)", True),
    ("s25", 2, "prose", "附破妄念佛說(一名直指心要)", "Phụ Lục 1: Niệm Phật phá vọng",
     "Phụ Lục 1: Niệm Phật phá vọng", None, False,
     "附破妄念佛說(一名直指心要)", None, False),
]


def parse_baovuong_sections(
    vi_decoded_text: str,
    zh_decoded_text: str,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """
    Bóc tách & khóa block 1-1 cho toàn bộ 30 blocks của Bảo Vương Tam Muội Niệm Phật Trực Chỉ
    (25 mục chính tuyến tính, tách tinh tại s09a/b, s14a/b_mantra/c, s24a/b_gatha/c).
    """
    vi_all = _extract_page_aware_lines(vi_decoded_text)
    zh_all = [
        (pno, line.strip(" \t\r\n"))
        for pno, line in _extract_page_aware_lines(zh_decoded_text)
    ]

    vi_text_full, vi_pages = _join_lines_with_page_map(vi_all, sep="\n")
    zh_text_full, zh_pages = _join_lines_with_page_map(zh_all, sep="\n")

    blocks: List[Dict[str, Any]] = []
    vi_cursor = 0
    zh_cursor = 0
    zh_covered_cjk = 0
    seen_title_han: set = set()
    zh_titles_cjk = 0

    for (
        anchor,
        vol,
        btype,
        title_han,
        title_viet,
        vi_start,
        vi_end,
        vi_inc_start,
        zh_start,
        zh_end,
        zh_inc_start,
    ) in _BAOVUONG_SECTION_SPECS:
        vi_slice_raw, v_s_off, v_e_off = _slice_by_markers(
            vi_text_full,
            vi_start,
            vi_end,
            include_start=vi_inc_start,
            include_end=False,
            search_from=vi_cursor,
        )
        vi_cursor = v_e_off
        viet_lines = [ln.strip() for ln in vi_slice_raw.splitlines() if ln.strip()]
        viet_text = "\n".join(viet_lines)
        vi_pages_str = _pages_for_span(v_s_off, v_e_off, vi_pages)

        zh_slice_raw, z_s_off, z_e_off = _slice_by_markers(
            zh_text_full,
            zh_start,
            zh_end,
            include_start=zh_inc_start,
            include_end=False,
            search_from=zh_cursor,
        )
        zh_cursor = z_e_off
        zh_lines = [ln.strip(" \t\r\n") for ln in zh_slice_raw.splitlines() if ln.strip(" \t\r\n")]
        if btype == "gatha":
            han_text = normalize_cjk_compat("\n".join(zh_lines).strip(" \t\r\n"))
        else:
            han_text = normalize_cjk_compat("".join(zh_lines).strip(" \t\r\n"))

        zh_pages_str = _pages_for_span(z_s_off, z_e_off, zh_pages)
        han_cjk_cnt = sum(1 for ch in han_text if _is_cjk_char_ext(ch))
        zh_covered_cjk += han_cjk_cnt

        if not zh_inc_start and zh_start not in seen_title_han:
            seen_title_han.add(zh_start)
            zh_titles_cjk += sum(1 for ch in zh_start if _is_cjk_char_ext(ch))

        blocks.append({
            "block_id": f"bv_{anchor}",
            "main_anchor": anchor,
            "sub_anchors": [anchor],
            "volume": vol,
            "pages": f"Vi:{vi_pages_str}|Zh:{zh_pages_str}",
            "block_type": btype,
            "title_han": title_han,
            "title_phienam": "",
            "title_viet": title_viet,
            "han_text": han_text,
            "phienam_text": "",
            "viet_text": viet_text,
            "han_char_count": han_cjk_cnt,
            "viet_word_count": len(viet_text.split()),
        })

    ratio_audit = audit_dialogue_block_ratios(blocks)
    zh_total_cjk = sum(1 for ch in zh_text_full if _is_cjk_char_ext(ch))
    zh_body_cjk = max(1, zh_total_cjk - zh_titles_cjk)
    body_cov_pct = round(zh_covered_cjk / zh_body_cjk * 100, 2)
    total_cov_pct = round(zh_covered_cjk / max(1, zh_total_cjk) * 100, 2)

    audit = {
        "total_blocks": len(blocks),
        "zh_total_cjk": zh_total_cjk,
        "zh_titles_cjk": zh_titles_cjk,
        "zh_body_cjk": zh_body_cjk,
        "zh_covered_cjk": zh_covered_cjk,
        "zh_body_coverage_pct": body_cov_pct,
        "zh_total_coverage_pct": total_cov_pct,
        "ratio_audit": ratio_audit,
        "known_unilateral_omissions": [
            {
                "block_id": "bv_s09a",
                "side": "Zh",
                "pages": "Zh:21|Vi:43",
                "reason": "Bản Việt lược bỏ không dịch đoạn công án khẩu ngữ 11 câu (若謂此說是曹溪門下搕[打-丁+(天/韭)]堆頭... 豈可謂彼語有不同，而妄認禪佛為異行哉？).",
            },
            {
                "block_id": "bv_s25",
                "side": "Zh",
                "pages": "Zh:48|Vi:115",
                "reason": "Bản Việt giữ câu ghi ngày (Hồng Võ ngày 23 tháng chín năm Ất Hợi) nhưng lược bỏ câu duyên khởi trước đó (此說因吾卿大方李公居士作勸念佛圖，請著語於中，故述此云。).",
            },
        ],
    }
    return blocks, audit


def _run_baovuong_parsing(input_dir: Path, output_dir: Path) -> None:
    vi_path = input_dir / "vi_decoded.txt"
    zh_path = input_dir / "zh_decoded.txt"
    if not vi_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file {vi_path}")
    if not zh_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file {zh_path}")

    vi_text = vi_path.read_text(encoding="utf-8")
    zh_text = zh_path.read_text(encoding="utf-8")
    blocks, audit = parse_baovuong_sections(vi_text, zh_text)

    json_path = output_dir / "baovuong_sections.json"
    json_path.write_text(json.dumps(blocks, ensure_ascii=False, indent=2), encoding="utf-8")

    han_out, vi_out = [], []
    for b in blocks:
        han_out.append(f"### [{b['main_anchor']}] {b['title_han']} ({b['pages']})\n{b['han_text']}\n")
        vi_out.append(f"### [{b['main_anchor']}] {b['title_viet']} ({b['pages']})\n{b['viet_text']}\n")

    (output_dir / "han_full.txt").write_text("\n".join(han_out), encoding="utf-8")
    (output_dir / "viet_dich.txt").write_text("\n".join(vi_out), encoding="utf-8")

    audit_path = output_dir / "section_coverage_audit.json"
    audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")

    empty_h = sum(1 for b in blocks if not b["han_text"])
    empty_v = sum(1 for b in blocks if not b["viet_text"])
    ratio_audit = audit["ratio_audit"]
    print(f"\n[*] Bảo Vương Tam Muội: {len(blocks)} Section Blocks | Thiếu vế: Hán={empty_h}, Việt={empty_v}")
    print(
        f"    - Độ phủ thân bài chữ Hán: {audit['zh_covered_cjk']:,}/{audit['zh_body_cjk']:,} "
        f"({audit['zh_body_coverage_pct']}% thân bài; {audit['zh_total_coverage_pct']}% tổng text sạch)"
    )
    print(
        f"    - Kiểm định tỷ lệ từ Việt / chữ Hán (Tukey IQR): khoảng chuẩn "
        f"[{ratio_audit['lower_bound']}, {ratio_audit['upper_bound']}] "
        f"(median={ratio_audit['median']}), ngoại lai={ratio_audit['anomaly_count']}"
    )
    for anom in ratio_audit["anomalies"]:
        print(
            f"      * [!] {anom['block_id']} ({anom['pages']}): "
            f"ratio={anom['vi_han_ratio']} ({anom['direction']})"
        )
    print(f"    -> Đã xuất: {json_path}")
    print(f"    -> {output_dir / 'han_full.txt'}")
    print(f"    -> {output_dir / 'viet_dich.txt'}")
    print(f"    -> {audit_path}")


def run_parsing(input_dir: Path, output_dir: Path, book: str = "bachtruong") -> None:
    """
    Thực thi Stage 3 theo bộ sách đã chọn.
    """
    if book not in BOOK_SECTION_PROFILES:
        raise ValueError(f"Book profile không hợp lệ: {book}. Chọn từ: {list(BOOK_SECTION_PROFILES)}")

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print(f"STAGE 3: BÓC TÁCH SECTION BLOCKS [book={book}]")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    if book == "bachtruong":
        _run_bachtruong_parsing(input_dir, output_dir)
    elif book == "bangcusi":
        _run_bangcusi_parsing(input_dir, output_dir)
    else:
        _run_baovuong_parsing(input_dir, output_dir)

    elapsed = time.time() - start_time
    print(f"\n[✓] Hoàn thành Stage 3 trong {elapsed:.2f}s")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Bóc tách cấu trúc Section Block theo bộ sách.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_SECTION_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần xử lý (mặc định: bachtruong)",
    )
    parser.add_argument("--input_dir", type=str, default=None)
    parser.add_argument("--output_dir", type=str, default=None)
    args = parser.parse_args()
    profile = BOOK_SECTION_PROFILES[args.book]
    input_dir = args.input_dir or profile["default_input_dir"]
    output_dir = args.output_dir or profile["default_output_dir"]
    run_parsing(Path(input_dir), Path(output_dir), book=args.book)


if __name__ == "__main__":
    main()
