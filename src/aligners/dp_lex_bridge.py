"""
src/aligners/dp_lex_bridge.py
-----------------------------
Method B: Quy hoạch động nâng cao dùng cầu nối Phiên âm Hán-Việt (0 MB model).
Tận dụng dữ liệu Phiên âm của chính sách:
1. Chiếu tuyến tính từng câu Hán sang lát cắt Phiên âm tương ứng trong block.
2. Trích cụm từ/tên riêng/chức danh Hán-Việt (1-gram và 2-gram) từ lát Phiên âm đó
   để tính độ trùng từ vựng với câu Dịch nghĩa tiếng Việt.
3. Kết hợp tín hiệu khớp chữ số Hán <-> số đếm Việt và dấu ngoặc chú thích (...).
"""

import math
import re
import argparse
from pathlib import Path
from typing import Dict, Any, List, Set, Tuple

if __package__ is None:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aligners.common import dp_align_block, run_aligner_pipeline
from aligners.dp_length import DEFAULT_TRANSITIONS, OPT_WORD_CHAR_RATIO


# Hư từ Hán-Việt thường xuất hiện ở Phiên âm nhưng ít mang nghĩa định vị riêng
_PA_STOPWORDS = {
    "chi", "dã", "nhi", "ư", "dĩ", "vi", "tắc", "nhược", "cố", "thị", "hữu", "vô",
    "bất", "tất", "đương", "giai", "các", "tức", "vân", "viết", "thử", "kỳ", "nãi",
    "diệc", "đồng", "tiên", "thứ", "hậu", "tất", "dữ", "cập", "nhân", "toại",
}

_CN_DIGIT_MAP = {
    "一": "1", "二": "2", "三": "3", "四": "4", "五": "5",
    "六": "6", "七": "7", "八": "8", "九": "9", "十": "10",
    "百": "100", "千": "1000", "萬": "10000",
}

_VI_NUMBER_WORDS = {
    "một": "1", "nhất": "1", "hai": "2", "nhị": "2", "ba": "3", "tam": "3",
    "bốn": "4", "tứ": "4", "năm": "5", "ngũ": "5", "sáu": "6", "lục": "6",
    "bảy": "7", "thất": "7", "tám": "8", "bát": "8", "chín": "9", "cửu": "9",
    "mười": "10", "thập": "10", "trăm": "100", "ngàn": "1000", "nghìn": "1000",
    "muôn": "10000", "vạn": "10000",
}


def _tokenize_vi(text: str) -> List[str]:
    return re.findall(r"[a-zà-ỹ0-9\-]+", text.lower())


def _extract_ngrams(tokens: List[str]) -> Tuple[Set[str], Set[str]]:
    unigrams = {t for t in tokens if len(t) >= 2 and t not in _PA_STOPWORDS and not t.isdigit()}
    bigrams = {f"{tokens[k]} {tokens[k + 1]}" for k in range(len(tokens) - 1)}
    return unigrams, bigrams


def _extract_han_nums(text: str) -> Set[str]:
    nums = set()
    for ch in text:
        if ch in _CN_DIGIT_MAP:
            nums.add(_CN_DIGIT_MAP[ch])
    return nums


def _extract_viet_nums(text: str) -> Set[str]:
    nums = set(re.findall(r"\d+", text))
    # Quy đổi số ghép phổ biến như "108" thành các đơn vị cấu thành để bắt khớp 一百八 / 百八
    expanded = set(nums)
    for d in nums:
        if d == "108":
            expanded.update({"1", "100", "8"})
        elif d == "10":
            expanded.add("10")
    for tok in _tokenize_vi(text):
        if tok in _VI_NUMBER_WORDS:
            expanded.add(_VI_NUMBER_WORDS[tok])
    return expanded


def _project_han_to_phienam_slices(han_sents: List[str], phienam_text: str) -> List[List[str]]:
    """
    Ánh xạ mỗi câu Hán i sang danh sách token Phiên âm tương ứng dựa theo tỷ lệ ký tự Hán tích lũy.
    """
    pa_tokens = _tokenize_vi(phienam_text)
    total_pa = len(pa_tokens)
    if not han_sents or total_pa == 0:
        return [[] for _ in han_sents]

    han_counts = [max(sum(1 for ch in s if 0x4E00 <= ord(ch) <= 0x9FFF), 1) for s in han_sents]
    total_han = max(sum(han_counts), 1)

    slices: List[List[str]] = []
    acc = 0
    for cnt in han_counts:
        start_idx = max(0, int((acc / total_han) * total_pa) - 1)
        acc += cnt
        end_idx = min(total_pa, int((acc / total_han) * total_pa) + 1)
        slices.append(pa_tokens[start_idx:end_idx])
    return slices


def align_block_dp_lex_bridge(block: Dict[str, Any]) -> List[Dict[str, Any]]:
    h_sents = block["han_sents"]
    v_sents = block["viet_sents"]
    M, N = len(h_sents), len(v_sents)
    if M == 0 or N == 0:
        return []

    h_lens = [max(sum(1 for ch in s if 0x4E00 <= ord(ch) <= 0x9FFF), 1) for s in h_sents]
    v_tokens_list = [_tokenize_vi(s) for s in v_sents]
    v_lens = [max(len(s.split()), 1) for s in v_sents]

    pa_slices = _project_han_to_phienam_slices(h_sents, block.get("phienam_text", ""))
    h_nums_list = [_extract_han_nums(s) for s in h_sents]
    v_nums_list = [_extract_viet_nums(s) for s in v_sents]
    h_has_paren = ["(" in s and ")" in s for s in h_sents]
    v_has_paren = [("(" in s and ")" in s) or ("“" in s) for s in v_sents]

    def step_cost(i: int, ni: int, j: int, nj: int, penalty: float) -> float:
        len_h = sum(h_lens[i:ni])
        len_v = sum(v_lens[j:nj])
        ratio = len_v / max(len_h, 1)
        len_cost = abs(math.log(max(ratio, 1e-4) / OPT_WORD_CHAR_RATIO))

        rel_h = (i + ni) / (2.0 * max(M, 1))
        rel_v = (j + nj) / (2.0 * max(N, 1))
        pos_cost = abs(rel_h - rel_v) * 1.8

        # Điểm thưởng cầu nối Phiên âm <-> Dịch Việt
        pa_chunk_tokens = [tok for k in range(i, ni) for tok in pa_slices[k]]
        vi_chunk_tokens = [tok for k in range(j, nj) for tok in v_tokens_list[k]]
        pa_uni, pa_bi = _extract_ngrams(pa_chunk_tokens)
        vi_uni, vi_bi = _extract_ngrams(vi_chunk_tokens)

        uni_overlap = len(pa_uni & vi_uni) / max(len(pa_uni), 1) if pa_uni else 0.0
        bi_overlap = len(pa_bi & vi_bi) / max(len(pa_bi), 1) if pa_bi else 0.0
        lex_bonus = (0.75 * uni_overlap) + (1.10 * bi_overlap)

        # Khớp số đếm & dấu ngoặc
        h_nums = set().union(*h_nums_list[i:ni])
        v_nums = set().union(*v_nums_list[j:nj])
        num_bonus = 0.25 * (len(h_nums & v_nums) / max(len(h_nums | v_nums), 1)) if (h_nums or v_nums) else 0.0

        paren_bonus = 0.15 if (any(h_has_paren[i:ni]) and any(v_has_paren[j:nj])) else 0.0

        return len_cost + pos_cost + penalty - lex_bonus - num_bonus - paren_bonus

    return dp_align_block(block, DEFAULT_TRANSITIONS, step_cost)


def main():
    parser = argparse.ArgumentParser(description="Chạy Method B: DP-LexBridge.")
    parser.add_argument("--sections_dir", default="data_processed/03_sections")
    parser.add_argument("--sentences_dir", default="data_processed/04_sentences")
    parser.add_argument("--benchmark_blocks", default="benchmark/benchmark_blocks.json")
    parser.add_argument("--benchmark-only", action="store_true")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    out = args.output or ("benchmark/preds/dp_lex_bridge.json" if args.benchmark_only else "data_processed/05_aligned/dp_lex_bridge_full.json")
    run_aligner_pipeline(
        method_name="DP-LexBridge",
        align_block_fn=align_block_dp_lex_bridge,
        sections_dir=Path(args.sections_dir),
        sentences_dir=Path(args.sentences_dir),
        output_path=Path(out),
        benchmark_blocks_path=Path(args.benchmark_blocks),
        benchmark_only=args.benchmark_only,
    )


if __name__ == "__main__":
    main()
