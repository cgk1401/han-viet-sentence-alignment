"""
src/aligners/bertalign_runner.py
--------------------------------
Method C: Wrapper chạy BertAlign (LaBSE) cho máy có GPU / Google Colab.
- KHÔNG tự tải model khi chỉ import hoặc chưa chạy trực tiếp.
- Truyền trực tiếp danh sách câu sạch từ Bước 4 với `is_split=True`.
- Hỗ trợ `--benchmark-only` (6 block chuẩn) hoặc chạy toàn văn (47 blocks),
  xuất đúng định dạng JSON để `benchmark/evaluate.py` chấm điểm trực tiếp.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aligners.common import BOOK_ALIGN_PROFILES, build_pair_record, run_aligner_pipeline


def _merge_empty_beads(beads: List[tuple]) -> List[tuple]:
    """
    Gộp các cặp thiếu một vế (1-0 hoặc 0-1) vào cặp kề cạnh để tuân thủ Guideline.pdf
    (không để dòng MISSING trống một vế).
    """
    merged: List[tuple] = []
    pending_h: List[int] = []
    pending_v: List[int] = []

    for h_idxs, v_idxs in beads:
        h_list = list(h_idxs)
        v_list = list(v_idxs)
        if h_list and v_list:
            if pending_h or pending_v:
                h_list = pending_h + h_list
                v_list = pending_v + v_list
                pending_h, pending_v = [], []
            merged.append((h_list, v_list))
        else:
            if merged and not (pending_h or pending_v):
                prev_h, prev_v = merged[-1]
                merged[-1] = (prev_h + h_list, prev_v + v_list)
            else:
                pending_h.extend(h_list)
                pending_v.extend(v_list)

    if pending_h or pending_v:
        if merged:
            prev_h, prev_v = merged[-1]
            merged[-1] = (prev_h + pending_h, prev_v + pending_v)
        else:
            merged.append((pending_h, pending_v))

    return merged


def make_bertalign_fn(
    max_align: int = 8,
    top_k: int = 3,
    win: int = 5,
    skip: float = -0.1,
    merge_empty: bool = False,
    bertalign_dir: Optional[str] = None,
):
    candidate_dirs = []
    if bertalign_dir:
        candidate_dirs.append(Path(bertalign_dir))
    project_root = Path(__file__).resolve().parents[2]
    candidate_dirs.extend([
        project_root / "bertalign_repo",
        project_root.parent / "bertalign_repo",
        project_root / "bertalign",
        project_root.parent / "bertalign",
    ])
    for d in candidate_dirs:
        if (d / "bertalign" / "__init__.py").is_file() and str(d) not in sys.path:
            sys.path.insert(0, str(d))

    try:
        import faiss
        import bertalign.utils as ba_utils
        import bertalign.corelib as ba_corelib
        import bertalign.aligner as ba_aligner
        from bertalign import Bertalign
    except ImportError as exc:
        raise RuntimeError(
            "Chưa cài thư viện `bertalign` trên máy này.\n"
            "Trên máy có GPU/Colab/Marimo, hãy chạy:\n"
            "  git clone https://github.com/bfsujason/bertalign.git bertalign_repo\n"
            "  pip install torch sentence-transformers faiss-cpu numba sentence-splitter googletrans\n"
            "Xem chi tiết tại README_BERTALIGN_REMOTE.md."
        ) from exc

    # googletrans>=4.0.2 chuyển detect() sang async gây AttributeError ở bertalign/utils.py.
    # Với Hán-Việt và is_split=True ta nhận diện cục bộ ('zh'/'vi'), không cần gọi mạng.
    def _local_detect_lang(text: str) -> str:
        cjk = sum(1 for ch in text[:500] if 0x4E00 <= ord(ch) <= 0x9FFF)
        return "zh" if cjk > len(text[:500]) * 0.2 else "vi"

    ba_utils.detect_lang = _local_detect_lang
    ba_aligner.detect_lang = _local_detect_lang

    # bertalign/corelib.py gọi cứng faiss.StandardGpuResources() vốn không có trong faiss-cpu.
    # Vì từng Section Block rất gọn (< vài trăm câu), IndexFlatIP trên CPU chạy tức thì và cho kết quả y hệt.
    if not hasattr(faiss, "StandardGpuResources"):
        def _cpu_find_top_k_sents(src_vecs, tgt_vecs, k=3):
            index = faiss.IndexFlatIP(tgt_vecs.shape[1])
            index.add(tgt_vecs)
            return index.search(src_vecs, k)

        ba_corelib.find_top_k_sents = _cpu_find_top_k_sents
        ba_aligner.find_top_k_sents = _cpu_find_top_k_sents

    def align_block(block: Dict[str, Any]) -> List[Dict[str, Any]]:
        h_sents = block["han_sents"]
        v_sents = block["viet_sents"]
        if not h_sents or not v_sents:
            return []
        if block.get("block_type") in ("poem", "gatha", "mantra") and len(h_sents) == len(v_sents):
            return [build_pair_record(block, [i], [i]) for i in range(len(h_sents))]

        src = "\n".join(h_sents)
        tgt = "\n".join(v_sents)

        aligner = Bertalign(
            src,
            tgt,
            max_align=max_align,
            top_k=top_k,
            win=win,
            skip=skip,
            margin=True,
            len_penalty=True,
            is_split=True,
        )
        aligner.align_sents()

        beads = list(aligner.result)
        if merge_empty:
            beads = _merge_empty_beads(beads)

        return [build_pair_record(block, list(h_idxs), list(v_idxs)) for h_idxs, v_idxs in beads]

    return align_block


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Chạy Method C: BertAlign (LaBSE) trên máy có GPU/Colab.")
    parser.add_argument(
        "--book",
        type=str,
        choices=list(BOOK_ALIGN_PROFILES.keys()),
        default="bachtruong",
        help="Chọn bộ sách cần xử lý (mặc định: bachtruong)",
    )
    parser.add_argument("--sections_dir", default=None)
    parser.add_argument("--sentences_dir", default=None)
    parser.add_argument("--benchmark_blocks", default="benchmark/benchmark_blocks.json")
    parser.add_argument("--benchmark-only", action="store_true")
    parser.add_argument("--max_align", type=int, default=8, help="Số câu tối đa gom 1 cặp (mặc định: 8)")
    parser.add_argument("--top_k", type=int, default=3)
    parser.add_argument("--win", type=int, default=5)
    parser.add_argument("--skip", type=float, default=-0.1)
    parser.add_argument(
        "--merge-empty",
        action="store_true",
        help="Gộp cặp 1-0/0-1 vào cặp kề cạnh (khuyên bật khi xuất bản cuối; nên tắt khi chấm benchmark trung thực)",
    )
    parser.add_argument(
        "--block-type",
        type=str,
        choices=["all", "dialogue", "poem", "prose", "mantra", "gatha"],
        default="all",
        help="Lọc theo block_type trước khi chạy BertAlign (vd: dialogue cho Luồng B Bàng Cư Sĩ)",
    )
    parser.add_argument("--bertalign_dir", default=None, help="Đường dẫn tới thư mục repo bertalign đã clone (tùy chọn)")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    profile = BOOK_ALIGN_PROFILES[args.book]
    sections_dir = args.sections_dir or profile["sections_dir"]
    sentences_dir = args.sentences_dir or profile["sentences_dir"]
    if args.output:
        out = args.output
    elif args.benchmark_only:
        out = "benchmark/preds/bertalign.json"
    elif args.book == "bangcusi":
        if args.block_type == "dialogue":
            out = f"{profile['aligned_dir']}/stream_b_bertalign.json"
        elif args.block_type == "poem":
            out = f"{profile['aligned_dir']}/stream_a_bertalign.json"
        else:
            out = f"{profile['aligned_dir']}/bertalign_full.json"
    elif args.book == "baovuong":
        out = f"{profile['aligned_dir']}/bertalign_raw.json"
    else:
        out = "data_processed/05_aligned/bertalign_full.json"

    align_fn = make_bertalign_fn(
        max_align=args.max_align,
        top_k=args.top_k,
        win=args.win,
        skip=args.skip,
        merge_empty=args.merge_empty,
        bertalign_dir=args.bertalign_dir,
    )
    only_block_types = None if args.block_type == "all" else [args.block_type]
    run_aligner_pipeline(
        method_name="BertAlign (LaBSE)",
        align_block_fn=align_fn,
        sections_dir=Path(sections_dir),
        sentences_dir=Path(sentences_dir),
        output_path=Path(out),
        benchmark_blocks_path=Path(args.benchmark_blocks),
        benchmark_only=args.benchmark_only,
        book=args.book,
        only_block_types=only_block_types,
    )

    if args.book in ("bangcusi", "baovuong") and not args.merge_empty:
        payload = json.loads(Path(out).read_text(encoding="utf-8"))
        all_pairs = payload.get("pairs", [])
        unmatched_0_1: List[Dict[str, Any]] = []
        unmatched_1_0: List[Dict[str, Any]] = []
        unmatched: List[Dict[str, Any]] = []
        by_block: Dict[str, Dict[str, int]] = {}
        for p in all_pairs:
            h_len = len(p.get("han_indices", []))
            v_len = len(p.get("viet_indices", []))
            if h_len == 0 or v_len == 0:
                unmatched.append(p)
                bid = p.get("block_id", "unknown")
                if bid not in by_block:
                    by_block[bid] = {"0-1": 0, "1-0": 0, "total": 0}
                if h_len == 0:
                    unmatched_0_1.append(p)
                    by_block[bid]["0-1"] += 1
                else:
                    unmatched_1_0.append(p)
                    by_block[bid]["1-0"] += 1
                by_block[bid]["total"] += 1

        matched_pairs = len(all_pairs) - len(unmatched)
        audit_payload = {
            "source_output": str(out),
            "block_type_filter": args.block_type,
            "total_pairs": len(all_pairs),
            "matched_pairs": matched_pairs,
            "total_unmatched": len(unmatched),
            "unmatched_0_1": len(unmatched_0_1),
            "unmatched_1_0": len(unmatched_1_0),
            "by_block": by_block,
            "pairs": unmatched,
        }
        audit_path = Path(out).parent / "unmatched_audit.json"
        audit_path.write_text(
            json.dumps(audit_payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(
            f"[*] Audit unmatched: {matched_pairs}/{len(all_pairs)} matched | "
            f"{len(unmatched)} unmatched (0-1={len(unmatched_0_1)}, 1-0={len(unmatched_1_0)}) -> {audit_path}"
        )
        for bid, counts in by_block.items():
            print(f"    - {bid}: 0-1={counts['0-1']}, 1-0={counts['1-0']} (tổng={counts['total']})")


if __name__ == "__main__":
    main()
