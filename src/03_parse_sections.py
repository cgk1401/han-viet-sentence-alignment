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
    print(f"    -> {output_dir / 'han_full.txt'}")
    print(f"    -> {output_dir / 'phienam_bridge.txt'}")
    print(f"    -> {output_dir / 'viet_dich.txt'}")

    if zh_path.exists():
        zh_text = zh_path.read_text(encoding="utf-8")
        diff_report = build_han_diff_warnings(poem_blocks, zh_text)
        diff_path = output_dir / "han_diff_warnings.json"
        diff_path.write_text(json.dumps(diff_report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"\n[*] Đối chiếu chữ Hán Vi vs Zh (chỉ xuất log kiểm tra, không sửa text): "
            f"khớp 100%={diff_report['exact_match_count']}, "
            f"có khác biệt={diff_report['diff_count']}, "
            f"không tìm thấy ở Zh={diff_report['not_found_count']}"
        )
        print(f"    -> Đã xuất log: {diff_path}")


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
    else:
        _run_bangcusi_parsing(input_dir, output_dir)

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
