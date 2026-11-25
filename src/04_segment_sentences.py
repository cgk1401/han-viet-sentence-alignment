"""
src/04_segment_sentences.py
---------------------------
Bước 4 trong Pipeline Dóng hàng Hán - Việt:
Phân đoạn câu chuẩn từ dữ liệu sạch của Bước 3 (q5_sections.json, q6_sections.json):
- Hán văn: Tách theo dấu câu Hán (。！？；), bảo vệ các cụm chú thích/kệ tụng trong ngoặc (...),
  đồng thời ngắt hợp lý sau ')' nếu trong ngoặc chứa câu hoàn chỉnh và sau ')' không có '。'.
- Tiếng Việt: Tách theo ranh giới câu tự nhiên (. ? ! ;) với bảo vệ dấu ngoặc (...),
  viết tắt (v.v., v. v.), chấm lửng (...), và số thứ tự (1., 2.). Không chặt vụn theo dấu phẩy.

Xuất kết quả ra data_processed/04_sentences/:
  - sentences_han.json
  - sentences_viet.json
"""

import re
import sys
import json
import time
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple


BOOK_SEGMENT_PROFILES: Dict[str, Dict[str, str]] = {
    "bachtruong": {
        "default_input_dir": "data_processed/03_sections",
        "default_output_dir": "data_processed/04_sentences",
    },
    "bangcusi": {
        "default_input_dir": "data_processed_bangcusi/03_sections",
        "default_output_dir": "data_processed_bangcusi/04_sentences",
    },
    "baovuong": {
        "default_input_dir": "data_processed_baovuong/03_sections",
        "default_output_dir": "data_processed_baovuong/04_sentences",
    },
}


_HAN_END_PUNCT = set("。！？；")
_HAN_CLOSING_QUOTES = set("」』”’")
_PAREN_TRAIL_KEEP = set("。！？；也者之等」』”’")

_PROTECTED_PATTERNS = [
    (re.compile(r"\bv\.\s*v\.", re.IGNORECASE), lambda m: m.group(0).replace(".", "<DOT>")),
    (re.compile(r"\.\.\.|\.\."), lambda m: m.group(0).replace(".", "<DOT>")),
    # Bảo vệ số thứ tự dạng "1. ", "2. " (hoặc "a. ") đứng đầu câu/mục
    (re.compile(r"(?:(?<=^)|(?<=\s))(\d{1,2}|[a-zA-Z])\.(?=\s)"), r"\1<DOT>"),
]


def segment_han_text(text: str) -> List[str]:
    """
    Tách văn bản Hán thành từng câu, bảo vệ dấu câu bên trong ngoặc đơn (...),
    đồng thời nuốt các dấu đóng ngoặc trích dẫn (」』”’) đứng ngay sau dấu ngắt câu.
    """
    if not text:
        return []

    clean = re.sub(r"\s+", "", text)
    if not clean:
        return []

    sents: List[str] = []
    buf: List[str] = []
    paren_depth = 0
    paren_start_buf_idx = -1

    n = len(clean)
    i = 0
    while i < n:
        ch = clean[i]
        buf.append(ch)
        if ch == "(":
            if paren_depth == 0:
                paren_start_buf_idx = len(buf) - 1
            paren_depth += 1
        elif ch == ")":
            if paren_depth > 0:
                paren_depth -= 1
                if paren_depth == 0 and paren_start_buf_idx >= 0:
                    inner = "".join(buf[paren_start_buf_idx:])
                    next_ch = clean[i + 1] if i + 1 < n else ""
                    has_inner_punct = any(p in inner for p in _HAN_END_PUNCT)
                    if has_inner_punct and next_ch and next_ch not in _PAREN_TRAIL_KEEP:
                        sent = "".join(buf).strip()
                        if sent:
                            sents.append(sent)
                        buf = []
                    paren_start_buf_idx = -1
        elif ch in _HAN_END_PUNCT and paren_depth == 0:
            j = i + 1
            while j < n and clean[j] in _HAN_CLOSING_QUOTES:
                buf.append(clean[j])
                j += 1
            sent = "".join(buf).strip()
            if sent:
                sents.append(sent)
            buf = []
            i = j
            continue

        i += 1

    tail = "".join(buf).strip()
    if tail:
        sents.append(tail)

    return sents


def _protect_viet_dots(text: str) -> str:
    for pattern, repl in _PROTECTED_PATTERNS:
        text = pattern.sub(repl, text)
    return text


def _restore_viet_dots(text: str) -> str:
    return text.replace("<DOT>", ".")


def segment_vietnamese_text(text: str) -> List[str]:
    """
    Tách văn bản tiếng Việt thành câu tự nhiên (. ? ! ;), bảo vệ ngoặc đơn (...),
    viết tắt, chấm lửng và số thứ tự. Không chặt vụn theo dấu phẩy.
    """
    if not text:
        return []

    norm = " ".join(line.strip() for line in text.splitlines() if line.strip())
    if not norm:
        return []

    protected = _protect_viet_dots(norm)
    sents: List[str] = []
    buf: List[str] = []
    paren_depth = 0
    n = len(protected)
    i = 0

    while i < n:
        ch = protected[i]
        buf.append(ch)

        if ch == "(":
            paren_depth += 1
            i += 1
            continue
        if ch == ")":
            if paren_depth > 0:
                paren_depth -= 1
            i += 1
            continue

        if paren_depth == 0:
            if ch == ";":
                # Ngắt mệnh đề tại ';' nếu phía sau có khoảng trắng + chữ cái/số/ngoặc kép
                if i + 1 < n and protected[i + 1].isspace():
                    sents.append(_restore_viet_dots("".join(buf).strip()))
                    buf = []
                    i += 1
                    while i < n and protected[i].isspace():
                        i += 1
                    continue

            elif ch in ".?!":
                # Nuốt các dấu đóng ngoặc kép/đơn đi kèm sau dấu ngắt câu (vd: .” hoặc ?”)
                j = i + 1
                while j < n and protected[j] in "”’\"')":
                    buf.append(protected[j])
                    if protected[j] == ")" and paren_depth > 0:
                        paren_depth -= 1
                    j += 1

                # Có thể có thêm dấu '.' ngay sau dấu đóng ngoặc kép (vd: ‘... dạy!’”.)
                if j < n and protected[j] == ".":
                    buf.append(protected[j])
                    j += 1

                # Kiểm tra ký tự mở đầu phần tiếp theo: chỉ tách nếu sau khoảng trắng là chữ hoa/số/ngoặc mở
                k = j
                while k < n and protected[k].isspace():
                    k += 1

                is_boundary = False
                if k == n:
                    is_boundary = True
                elif k > j and (protected[k].isupper() or protected[k].isdigit() or protected[k] in "“‘\"'("):
                    is_boundary = True

                if is_boundary:
                    sent = _restore_viet_dots("".join(buf).strip())
                    if sent:
                        sents.append(sent)
                    buf = []
                    i = k
                    continue

                i = j
                continue

        i += 1

    tail = _restore_viet_dots("".join(buf).strip())
    if tail:
        sents.append(tail)

    return sents


def segment_poem_lines(text: str) -> List[str]:
    """
    Tách văn bản thơ kệ theo từng dòng thơ không rỗng (mỗi dòng 1 đơn vị câu).
    """
    if not text:
        return []
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def segment_dialogue_vietnamese(text: str) -> List[str]:
    """
    Tách văn bản đối thoại tiếng Việt: giữ nguyên ranh giới lượt thoại bắt đầu
    bằng '-' hoặc '1. -', giữ dòng dẫn thoại kết thúc bằng ':' gắn với lời thoại
    '-' ngay sau, rồi tách câu tự nhiên bên trong mỗi lượt thoại.
    """
    if not text:
        return []

    turns: List[str] = []
    cur_turn: List[str] = []

    def _flush_turn() -> None:
        if cur_turn:
            turns.append(" ".join(cur_turn))
            cur_turn.clear()

    for line in text.splitlines():
        s = line.strip()
        if not s:
            _flush_turn()
            continue
        if cur_turn:
            prev_ends_colon = cur_turn[-1].endswith(":")
            is_numbered_turn = bool(re.match(r"^\d{1,2}\.\s*-", s))
            is_dash_turn = s.startswith("-")
            if is_numbered_turn or (is_dash_turn and not prev_ends_colon):
                _flush_turn()
        cur_turn.append(s)

    _flush_turn()

    sents: List[str] = []
    for turn in turns:
        sents.extend(segment_vietnamese_text(turn))
    return sents


def segment_baovuong_mantra(han_text: str, viet_text: str) -> Tuple[List[str], List[str]]:
    """
    Tách khối Đà-la-ni Vãng Sanh (bv_s14b_mantra) thành đúng 2 vế khớp 1-1:
    - Hán: tách ngay trước '唵', bảo toàn khoảng trắng fullwidth '\\u3000'.
    - Việt: nối gạch ngang ngắt dòng rồi tách ngay trước 'Án!'.
    """
    han_clean = han_text.strip(" \t\r\n")
    h_sents = [p.strip(" \t\r\n") for p in re.split(r"(?=唵)", han_clean) if p.strip(" \t\r\n")]

    viet_joined = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "-", viet_text)
    viet_norm = " ".join(ln.strip() for ln in viet_joined.splitlines() if ln.strip())
    v_sents = [p.strip() for p in re.split(r"(?=Án!)", viet_norm) if p.strip()]
    return h_sents, v_sents


def segment_baovuong_gatha(han_text: str, viet_text: str) -> Tuple[List[str], List[str]]:
    """
    Tách bài kệ Hồi hướng (bv_s24b_gatha):
    - Hán: mỗi dòng đôi tách theo '\\u3000' thành 16 câu 7 chữ.
    - Việt: tách từng dòng thơ thành 16 câu tương ứng 1-1.
    """
    h_sents: List[str] = []
    for line in han_text.splitlines():
        s = line.strip(" \t\r\n")
        if not s:
            continue
        for part in s.split("\u3000"):
            p = part.strip(" \t\r\n")
            if p:
                h_sents.append(p)
    v_sents = segment_poem_lines(viet_text)
    return h_sents, v_sents


def _expand_baovuong_s19_han_lists(sents: List[str]) -> List[str]:
    """
    Tách 4 câu liệt kê 10 điều dài trong bv_s19 (十大礙行第十七) thành các vế con
    để đồng bộ với cách ngắt từng câu ngắn ở bản dịch tiếng Việt (tránh vượt --max_align 8).
    """
    expanded: List[str] = []
    for s in sents:
        if s.startswith("一念身不求無病、"):
            expanded.extend(p for p in re.split(r"(?<=、)", s) if p)
        elif s.startswith("身無病則貪欲乃生，") or s.startswith("貪欲生必破戒退道，"):
            expanded.extend(p for p in re.split(r"(?<=，)", s) if p)
        elif s.startswith("是故大聖化人，以病苦為良藥、"):
            parts = re.split(r"(?<=、)(?=以)|(?<=以受抑為行門，)", s)
            expanded.extend(p for p in parts if p)
        else:
            expanded.append(s)
    return expanded


def segment_baovuong_vietnamese_prose(text: str) -> List[str]:
    """
    Tách văn xuôi tiếng Việt cho Bảo Vương Tam Muội:
    - Nối lại các từ phiên âm/ghép bị ngắt dòng sau gạch nối (vd: 'tam-\\nmuội' -> 'tam-muội').
    - Tách câu chuẩn và bảo toàn ranh giới lượt thoại bắt đầu bằng '-'.
    """
    if not text:
        return []
    joined = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "-", text)
    return segment_dialogue_vietnamese(joined)


def _audit_segmentation(
    han_sentences: List[Dict[str, Any]],
    viet_sentences: List[Dict[str, Any]],
    block_types: Optional[Dict[str, str]] = None,
    show_all_blocks: bool = False,
) -> None:
    """
    In báo cáo tự kiểm tra chất lượng tách câu (Gate Bước 4).
    """
    han_empty = sum(1 for s in han_sentences if not s["text"].strip())
    viet_empty = sum(1 for s in viet_sentences if not s["text"].strip())
    han_broken_paren = sum(1 for s in han_sentences if s["text"].count("(") != s["text"].count(")"))
    viet_broken_paren = sum(1 for s in viet_sentences if s["text"].count("(") != s["text"].count(")"))
    han_leading_quote = sum(1 for s in han_sentences if s["text"] and s["text"][0] in _HAN_CLOSING_QUOTES)
    short_han = [s for s in han_sentences if len(s["text"]) <= 2]
    short_viet = [s for s in viet_sentences if s["word_count"] <= 1]
    long_han = sorted(han_sentences, key=lambda s: s["char_count"], reverse=True)[:3]

    print("\n[*] Tự kiểm tra chất lượng tách câu (Gate Bước 4):")
    print(f"    - Câu rỗng: Hán={han_empty}, Việt={viet_empty}")
    print(f"    - Câu vỡ cặp ngoặc `()`: Hán={han_broken_paren}, Việt={viet_broken_paren}")
    print(f"    - Câu Hán mở đầu bằng dấu đóng ngoặc (」』”’): {han_leading_quote}")
    print(f"    - Mảnh quá ngắn (Hán<=2c, Việt<=1w): Hán={len(short_han)}, Việt={len(short_viet)}")
    print("    - Top 3 câu Hán dài nhất:")
    for s in long_han:
        print(f"      * {s['block_id']}#{s['sentence_idx']} ({s['char_count']}c): {s['text'][:60]}...")

    if block_types:
        han_by_block: Dict[str, int] = {}
        viet_by_block: Dict[str, int] = {}
        for s in han_sentences:
            han_by_block[s["block_id"]] = han_by_block.get(s["block_id"], 0) + 1
        for s in viet_sentences:
            viet_by_block[s["block_id"]] = viet_by_block.get(s["block_id"], 0) + 1

        distinct_types = list(dict.fromkeys(block_types.values()))
        if len(distinct_types) > 1:
            print("    - Thống kê theo block_type:")
            for bt in distinct_types:
                bids = [bid for bid, t in block_types.items() if t == bt]
                h_cnt = sum(han_by_block.get(bid, 0) for bid in bids)
                v_cnt = sum(viet_by_block.get(bid, 0) for bid in bids)
                print(f"      * {bt:<10}: {len(bids):>3} blocks | Hán={h_cnt:,} | Việt={v_cnt:,}")

        table_bids = list(block_types.keys()) if show_all_blocks else [
            bid for bid, t in block_types.items() if t == "dialogue"
        ]
        if table_bids:
            label = "tất cả các" if show_all_blocks else "từng Dialogue"
            print(f"\n[*] Bảng số câu theo {label} block ({len(table_bids)} blocks):")
            print(f"    {'block_id':<24} {'Hán':>6} {'Việt':>6} {'Chênh':>7}")
            print("    " + "-" * 47)
            for bid in table_bids:
                hc = han_by_block.get(bid, 0)
                vc = viet_by_block.get(bid, 0)
                print(f"    {bid:<24} {hc:>6} {vc:>6} {vc - hc:>+7}")


def run_segmentation(input_dir: Path, output_dir: Path, book: str = "bachtruong") -> None:
    """
    Thực thi Stage 4 theo bộ sách đã chọn.
    """
    if book not in BOOK_SEGMENT_PROFILES:
        raise ValueError(f"Book profile không hợp lệ: {book}. Chọn từ: {list(BOOK_SEGMENT_PROFILES)}")

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print(f"STAGE 4: PHÂN ĐOẠN CÂU HÁN & VIỆT [book={book}]")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    all_blocks: List[Dict[str, Any]] = []
    if book == "bachtruong":
        for vol in [5, 6]:
            json_path = input_dir / f"q{vol}_sections.json"
            if json_path.exists():
                all_blocks.extend(json.loads(json_path.read_text(encoding="utf-8")))
            else:
                print(f"[!] Cảnh báo: Không tìm thấy {json_path}")
    else:
        section_files = sorted(input_dir.glob("*_sections.json"))
        if not section_files:
            print(f"[!] Cảnh báo: Không tìm thấy file *_sections.json trong {input_dir}")
        for json_path in section_files:
            print(f"[*] Nạp section blocks từ: {json_path.name}")
            all_blocks.extend(json.loads(json_path.read_text(encoding="utf-8")))

    han_sentences: List[Dict[str, Any]] = []
    viet_sentences: List[Dict[str, Any]] = []
    block_types: Dict[str, str] = {}

    for block in all_blocks:
        block_id = block["block_id"]
        anchor_id = block["main_anchor"]
        vol = block["volume"]
        pages = block["pages"]
        btype = block.get("block_type", "prose")
        block_types[block_id] = btype

        if btype == "poem":
            h_sents = segment_poem_lines(block.get("han_text", ""))
            v_sents = segment_poem_lines(block.get("viet_text", ""))
        elif btype == "mantra":
            h_sents, v_sents = segment_baovuong_mantra(
                block.get("han_text", ""), block.get("viet_text", "")
            )
        elif btype == "gatha":
            h_sents, v_sents = segment_baovuong_gatha(
                block.get("han_text", ""), block.get("viet_text", "")
            )
        elif btype == "dialogue":
            h_sents = segment_han_text(block.get("han_text", ""))
            v_sents = segment_dialogue_vietnamese(block.get("viet_text", ""))
        elif book == "baovuong":
            h_sents = segment_han_text(block.get("han_text", ""))
            if block_id == "bv_s19":
                h_sents = _expand_baovuong_s19_han_lists(h_sents)
            v_sents = segment_baovuong_vietnamese_prose(block.get("viet_text", ""))
        else:
            h_sents = segment_han_text(block.get("han_text", ""))
            v_sents = segment_vietnamese_text(block.get("viet_text", ""))

        for idx, s in enumerate(h_sents, 1):
            han_sentences.append({
                "block_id": block_id,
                "anchor_id": anchor_id,
                "volume": vol,
                "pages": pages,
                "sentence_idx": idx,
                "text": s,
                "char_count": len(s),
            })

        for idx, s in enumerate(v_sents, 1):
            viet_sentences.append({
                "block_id": block_id,
                "anchor_id": anchor_id,
                "volume": vol,
                "pages": pages,
                "sentence_idx": idx,
                "text": s,
                "word_count": len(s.split()),
            })

    (output_dir / "sentences_han.json").write_text(
        json.dumps(han_sentences, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (output_dir / "sentences_viet.json").write_text(
        json.dumps(viet_sentences, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print(f"\n[✓] Đã tách câu cho {len(all_blocks)} Section Blocks:")
    print(f"    - Tổng số câu Hán:        {len(han_sentences):,}")
    print(f"    - Tổng số câu tiếng Việt: {len(viet_sentences):,}")

    _audit_segmentation(
        han_sentences,
        viet_sentences,
        block_types=block_types,
        show_all_blocks=(book == "baovuong"),
    )

    elapsed = time.time() - start_time
    print(f"\n[✓] Hoàn thành Stage 4 trong {elapsed:.2f}s")
    print(f"    -> {output_dir / 'sentences_han.json'}")
    print(f"    -> {output_dir / 'sentences_viet.json'}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Phân đoạn câu Hán và Việt cho từng Section Block.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_SEGMENT_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần xử lý (mặc định: bachtruong)",
    )
    parser.add_argument("--input_dir", type=str, default=None)
    parser.add_argument("--output_dir", type=str, default=None)
    args = parser.parse_args()
    profile = BOOK_SEGMENT_PROFILES[args.book]
    input_dir = args.input_dir or profile["default_input_dir"]
    output_dir = args.output_dir or profile["default_output_dir"]
    run_segmentation(Path(input_dir), Path(output_dir), book=args.book)


if __name__ == "__main__":
    main()
