"""
src/aligners/dp_length.py
-------------------------
Method A: Quy hoạch động thuần độ dài & vị trí tương đối (DP-Length Baseline).
- Tối ưu tỷ lệ số từ tiếng Việt / số chữ Hán quanh tỷ lệ vàng (opt_ratio).
- Mở rộng biên bước nhảy (1-1 đến 7-1, 1-2, 1-3, 2-2, 3-2, 4-2, 5-2) để phù hợp
  với đặc thù 2,158 câu Hán ngắn vs 1,133 câu Việt của bộ Thanh Quy.
"""

import math
import argparse
from pathlib import Path
from typing import Dict, Any, List

if __package__ is None:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aligners.common import Transition, dp_align_block, run_aligner_pipeline


# Tỷ lệ tự nhiên toàn văn (~1.85 từ Việt / 1 chữ Hán bỏ dấu câu)
OPT_WORD_CHAR_RATIO = 1.85

# Tập bước chuyển (di câu Hán, dj câu Việt, penalty ưu tiên đơn vị gọn)
DEFAULT_TRANSITIONS: List[Transition] = [
    (1, 1, 0.00),
    (2, 1, 0.15),
    (1, 2, 0.35),
    (3, 1, 0.40),
    (2, 2, 0.65),
    (4, 1, 0.70),
    (1, 3, 0.85),
    (5, 1, 1.00),
    (3, 2, 1.05),
    (6, 1, 1.35),
    (4, 2, 1.40),
    (7, 1, 1.70),
    (5, 2, 1.75),
    (8, 1, 2.10),
    (1, 4, 1.80),
]


def _han_content_len(text: str) -> int:
    return max(sum(1 for ch in text if 0x4E00 <= ord(ch) <= 0x9FFF), 1)


def align_block_dp_length(block: Dict[str, Any]) -> List[Dict[str, Any]]:
    h_sents = block["han_sents"]
    v_sents = block["viet_sents"]
    M, N = len(h_sents), len(v_sents)

    h_lens = [_han_content_len(s) for s in h_sents]
    v_lens = [max(len(s.split()), 1) for s in v_sents]

    def step_cost(i: int, ni: int, j: int, nj: int, penalty: float) -> float:
        len_h = sum(h_lens[i:ni])
        len_v = sum(v_lens[j:nj])
        ratio = len_v / max(len_h, 1)
        len_cost = abs(math.log(max(ratio, 1e-4) / OPT_WORD_CHAR_RATIO))

        rel_h = (i + ni) / (2.0 * max(M, 1))
        rel_v = (j + nj) / (2.0 * max(N, 1))
        pos_cost = abs(rel_h - rel_v) * 2.0
        return len_cost + pos_cost + penalty

    return dp_align_block(block, DEFAULT_TRANSITIONS, step_cost)


def main():
    parser = argparse.ArgumentParser(description="Chạy Method A: DP-Length.")
    parser.add_argument("--sections_dir", default="data_processed/03_sections")
    parser.add_argument("--sentences_dir", default="data_processed/04_sentences")
    parser.add_argument("--benchmark_blocks", default="benchmark/benchmark_blocks.json")
    parser.add_argument("--benchmark-only", action="store_true")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    out = args.output or ("benchmark/preds/dp_length.json" if args.benchmark_only else "data_processed/05_aligned/dp_length_full.json")
    run_aligner_pipeline(
        method_name="DP-Length",
        align_block_fn=align_block_dp_length,
        sections_dir=Path(args.sections_dir),
        sentences_dir=Path(args.sentences_dir),
        output_path=Path(out),
        benchmark_blocks_path=Path(args.benchmark_blocks),
        benchmark_only=args.benchmark_only,
    )


if __name__ == "__main__":
    main()
