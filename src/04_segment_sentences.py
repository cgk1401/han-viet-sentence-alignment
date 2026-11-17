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
import json
import time
import argparse
from pathlib import Path
from typing import List, Dict, Any


_HAN_END_PUNCT = set("。！？；")
_PAREN_TRAIL_KEEP = set("。！？；也者之等")

_PROTECTED_PATTERNS = [
    (re.compile(r"\bv\.\s*v\.", re.IGNORECASE), lambda m: m.group(0).replace(".", "<DOT>")),
    (re.compile(r"\.\.\.|\.\."), lambda m: m.group(0).replace(".", "<DOT>")),
    # Bảo vệ số thứ tự dạng "1. ", "2. " (hoặc "a. ") đứng đầu câu/mục
    (re.compile(r"(?:(?<=^)|(?<=\s))(\d{1,2}|[a-zA-Z])\.(?=\s)"), r"\1<DOT>"),
]


def segment_han_text(text: str) -> List[str]:
    """
    Tách văn bản Hán thành từng câu, bảo vệ dấu câu bên trong ngoặc đơn (...).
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
    for i, ch in enumerate(clean):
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
            sent = "".join(buf).strip()
            if sent:
                sents.append(sent)
            buf = []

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


def _audit_segmentation(han_sentences: List[Dict[str, Any]], viet_sentences: List[Dict[str, Any]]) -> None:
    """
    In báo cáo tự kiểm tra chất lượng tách câu (Gate Bước 4).
    """
    han_broken_paren = sum(1 for s in han_sentences if s["text"].count("(") != s["text"].count(")"))
    viet_broken_paren = sum(1 for s in viet_sentences if s["text"].count("(") != s["text"].count(")"))
    short_han = [s for s in han_sentences if len(s["text"]) <= 2]
    short_viet = [s for s in viet_sentences if s["word_count"] <= 1]
    long_han = sorted(han_sentences, key=lambda s: s["char_count"], reverse=True)[:3]

    print("\n[*] Tự kiểm tra chất lượng tách câu (Gate Bước 4):")
    print(f"    - Câu vỡ cặp ngoặc `()`: Hán={han_broken_paren}, Việt={viet_broken_paren}")
    print(f"    - Mảnh quá ngắn (Hán<=2c, Việt<=1w): Hán={len(short_han)}, Việt={len(short_viet)}")
    print("    - Top 3 câu Hán dài nhất:")
    for s in long_han:
        print(f"      * {s['block_id']}#{s['sentence_idx']} ({s['char_count']}c): {s['text'][:60]}...")


def run_segmentation(input_dir: Path, output_dir: Path) -> None:
    """
    Thực thi Stage 4 trên q5_sections.json và q6_sections.json.
    """
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    start_time = time.time()
    print("=" * 70)
    print("STAGE 4: PHÂN ĐOẠN CÂU HÁN & VIỆT (SENTENCE SEGMENTATION)")
    print(f"Thư mục đầu vào: {input_dir}")
    print(f"Thư mục đầu ra:  {output_dir}")
    print("=" * 70)

    all_blocks: List[Dict[str, Any]] = []
    for vol in [5, 6]:
        json_path = input_dir / f"q{vol}_sections.json"
        if json_path.exists():
            all_blocks.extend(json.loads(json_path.read_text(encoding="utf-8")))
        else:
            print(f"[!] Cảnh báo: Không tìm thấy {json_path}")

    han_sentences: List[Dict[str, Any]] = []
    viet_sentences: List[Dict[str, Any]] = []

    for block in all_blocks:
        block_id = block["block_id"]
        anchor_id = block["main_anchor"]
        vol = block["volume"]
        pages = block["pages"]

        h_sents = segment_han_text(block.get("han_text", ""))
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

        v_sents = segment_vietnamese_text(block.get("viet_text", ""))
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

    _audit_segmentation(han_sentences, viet_sentences)

    elapsed = time.time() - start_time
    print(f"\n[✓] Hoàn thành Stage 4 trong {elapsed:.2f}s")
    print(f"    -> {output_dir / 'sentences_han.json'}")
    print(f"    -> {output_dir / 'sentences_viet.json'}")


def main():
    parser = argparse.ArgumentParser(description="Phân đoạn câu Hán và Việt cho từng Section Block.")
    parser.add_argument("--input_dir", type=str, default="data_processed/03_sections")
    parser.add_argument("--output_dir", type=str, default="data_processed/04_sentences")
    args = parser.parse_args()
    run_segmentation(Path(args.input_dir), Path(args.output_dir))


if __name__ == "__main__":
    main()
