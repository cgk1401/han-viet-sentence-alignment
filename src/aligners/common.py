"""
src/aligners/common.py
----------------------
Hàm tiện ích dùng chung cho cả 3 phương pháp dóng hàng ở Bước 5:
- Nạp section blocks (Bước 3) và danh sách câu đã tách (Bước 4).
- Bộ giải Quy hoạch động (DP) tổng quát dùng chung cho DP-Length và DP-LexBridge.
- Chuẩn hóa format JSON đầu ra để benchmark/evaluate.py chấm điểm đồng nhất.
"""

import json
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


Transition = Tuple[int, int, float]

BOOK_ALIGN_PROFILES: Dict[str, Dict[str, str]] = {
    "bachtruong": {
        "sections_dir": "data_processed/03_sections",
        "sentences_dir": "data_processed/04_sentences",
        "aligned_dir": "data_processed/05_aligned",
    },
    "bangcusi": {
        "sections_dir": "data_processed_bangcusi/03_sections",
        "sentences_dir": "data_processed_bangcusi/04_sentences",
        "aligned_dir": "data_processed_bangcusi/05_aligned",
    },
    "baovuong": {
        "sections_dir": "data_processed_baovuong/03_sections",
        "sentences_dir": "data_processed_baovuong/04_sentences",
        "aligned_dir": "data_processed_baovuong/05_aligned",
    },
}


def load_alignment_blocks(
    sections_dir: Path,
    sentences_dir: Path,
    only_anchors: Optional[Sequence[str]] = None,
    book: str = "bachtruong",
    only_block_types: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """
    Nạp danh sách Section Block kèm mảng câu Hán và Việt đã tách sẵn từ Bước 4.
    """
    sections_dir = Path(sections_dir)
    sentences_dir = Path(sentences_dir)

    sections: List[Dict[str, Any]] = []
    if book == "bachtruong":
        for vol in (5, 6):
            sec_path = sections_dir / f"q{vol}_sections.json"
            if sec_path.exists():
                sections.extend(json.loads(sec_path.read_text(encoding="utf-8")))
    else:
        for sec_path in sorted(sections_dir.glob("*_sections.json")):
            sections.extend(json.loads(sec_path.read_text(encoding="utf-8")))

    han_data = json.loads((sentences_dir / "sentences_han.json").read_text(encoding="utf-8"))
    viet_data = json.loads((sentences_dir / "sentences_viet.json").read_text(encoding="utf-8"))

    han_by_block: Dict[str, List[str]] = defaultdict(list)
    viet_by_block: Dict[str, List[str]] = defaultdict(list)
    for item in han_data:
        han_by_block[item["block_id"]].append(item["text"])
    for item in viet_data:
        viet_by_block[item["block_id"]].append(item["text"])

    anchor_filter = set(only_anchors) if only_anchors else None
    type_filter = set(only_block_types) if only_block_types else None
    blocks: List[Dict[str, Any]] = []
    for sec in sections:
        if anchor_filter and sec["main_anchor"] not in anchor_filter:
            continue
        btype = sec.get("block_type", "prose")
        if type_filter and btype not in type_filter:
            continue
        bid = sec["block_id"]
        blocks.append({
            "block_id": bid,
            "anchor_id": sec["main_anchor"],
            "volume": sec["volume"],
            "pages": sec["pages"],
            "block_type": btype,
            "line_matched": sec.get("line_matched"),
            "han_text": sec.get("han_text", ""),
            "phienam_text": sec.get("phienam_text", ""),
            "viet_text": sec.get("viet_text", ""),
            "han_sents": han_by_block.get(bid, []),
            "viet_sents": viet_by_block.get(bid, []),
        })
    return blocks


def load_benchmark_anchors(benchmark_blocks_path: Path) -> List[str]:
    data = json.loads(Path(benchmark_blocks_path).read_text(encoding="utf-8"))
    return [b["anchor_id"] for b in data]


def build_pair_record(
    block: Dict[str, Any],
    han_indices: List[int],
    viet_indices: List[int],
) -> Dict[str, Any]:
    """
    Tạo một bản ghi cặp câu chuẩn hóa phục vụ cả evaluate.py lẫn Stage 6.
    """
    h_idx_clean = [int(i) for i in han_indices]
    v_idx_clean = [int(j) for j in viet_indices]
    h_sents = block["han_sents"]
    v_sents = block["viet_sents"]

    if block.get("block_type") == "poem" and len(h_idx_clean) > 1:
        parts: List[str] = []
        for idx in h_idx_clean:
            part = h_sents[idx]
            if parts and parts[-1] and parts[-1][-1] not in "。！？；，":
                parts[-1] = parts[-1] + "，"
            parts.append(part)
        han_str = "".join(parts)
    else:
        han_str = "".join(h_sents[i] for i in h_idx_clean)

    viet_str = " ".join(v_sents[j] for j in v_idx_clean)
    return {
        "block_id": block["block_id"],
        "anchor_id": block["anchor_id"],
        "volume": int(block["volume"]),
        "pages": block["pages"],
        "han_indices": h_idx_clean,
        "viet_indices": v_idx_clean,
        "type": f"{len(h_idx_clean)}-{len(v_idx_clean)}",
        "han": han_str,
        "viet": viet_str,
    }


def dp_align_block(
    block: Dict[str, Any],
    transitions: Sequence[Transition],
    step_cost_fn: Callable[[int, int, int, int, float], float],
) -> List[Dict[str, Any]]:
    """
    Bộ giải DP tổng quát trên ma trận (M câu Hán x N câu Việt).
    Có cơ chế dự phòng gộp phần dư nếu các bước nhảy chuẩn không chạm tới (M, N).
    """
    h_sents = block["han_sents"]
    v_sents = block["viet_sents"]
    M, N = len(h_sents), len(v_sents)
    if M == 0 or N == 0:
        return []

    inf = float("inf")
    dp = [[inf] * (N + 1) for _ in range(M + 1)]
    parent: List[List[Optional[Tuple[int, int]]]] = [[None] * (N + 1) for _ in range(M + 1)]
    dp[0][0] = 0.0

    for i in range(M + 1):
        for j in range(N + 1):
            cur = dp[i][j]
            if cur == inf:
                continue
            for di, dj, penalty in transitions:
                ni, nj = i + di, j + dj
                if ni <= M and nj <= N:
                    cost = cur + step_cost_fn(i, ni, j, nj, penalty)
                    if cost < dp[ni][nj]:
                        dp[ni][nj] = cost
                        parent[ni][nj] = (i, j)

    # Nếu (M, N) vẫn không tới được do chênh lệch số câu quá cực đoan, nối nốt phần dư vào trạng thái gần nhất
    if dp[M][N] == inf:
        best_cost = inf
        best_state: Optional[Tuple[int, int]] = None
        for i in range(M):
            for j in range(N):
                if dp[i][j] < best_cost:
                    best_cost = dp[i][j]
                    best_state = (i, j)
        if best_state is None:
            return [build_pair_record(block, list(range(M)), list(range(N)))]
        parent[M][N] = best_state

    pairs: List[Dict[str, Any]] = []
    ci, cj = M, N
    while ci > 0 and cj > 0:
        prev = parent[ci][cj]
        if prev is None:
            break
        pi, pj = prev
        pairs.append(build_pair_record(block, list(range(pi, ci)), list(range(pj, cj))))
        ci, cj = pi, pj

    pairs.reverse()
    return pairs


def save_predictions(
    output_path: Path,
    method_name: str,
    elapsed_seconds: float,
    pairs: List[Dict[str, Any]],
    extra: Optional[Dict[str, Any]] = None,
) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload: Dict[str, Any] = {
        "method": method_name,
        "elapsed_seconds": round(elapsed_seconds, 4),
        "total_pairs": len(pairs),
        "pairs": pairs,
    }
    if extra:
        payload.update(extra)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_path


def run_aligner_pipeline(
    method_name: str,
    align_block_fn: Callable[[Dict[str, Any]], List[Dict[str, Any]]],
    sections_dir: Path,
    sentences_dir: Path,
    output_path: Path,
    benchmark_blocks_path: Optional[Path] = None,
    benchmark_only: bool = False,
    book: str = "bachtruong",
    only_block_types: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Hàm điều phối chung để chạy bất kỳ aligner nào trên tập Benchmark hoặc toàn văn.
    """
    only_anchors = load_benchmark_anchors(benchmark_blocks_path) if benchmark_only and benchmark_blocks_path else None
    blocks = load_alignment_blocks(
        sections_dir,
        sentences_dir,
        only_anchors=only_anchors,
        book=book,
        only_block_types=only_block_types,
    )

    t0 = time.time()
    all_pairs: List[Dict[str, Any]] = []
    for block in blocks:
        all_pairs.extend(align_block_fn(block))
    elapsed = time.time() - t0

    extra: Dict[str, Any] = {
        "scope": "benchmark" if benchmark_only else "full",
        "num_blocks": len(blocks),
    }
    if only_block_types is not None:
        extra["block_types"] = list(only_block_types)

    save_predictions(
        output_path,
        method_name=method_name,
        elapsed_seconds=elapsed,
        pairs=all_pairs,
        extra=extra,
    )
    print(f"[✓] {method_name}: {len(all_pairs)} cặp từ {len(blocks)} block trong {elapsed:.3f}s -> {output_path}")
    return {"method": method_name, "total_pairs": len(all_pairs), "elapsed": elapsed}
