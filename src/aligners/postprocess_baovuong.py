"""
src/aligners/postprocess_baovuong.py
------------------------------------
Hậu xử lý kết quả BertAlign (`bertalign_raw.json`) để tạo tập cặp song ngữ sạch,
không thiếu vế (`MISSING = 0`) cho *Bảo Vương Tam Muội Niệm Phật Trực Chỉ*:

1. Tầng 1 (`_apply_verified_block_fixes`): Chuẩn hóa các ranh giới câu đã xác minh
   và loại bỏ đúng các câu Hán bị bản Việt lược dịch:
   - `bv_s06`: Tái cân bằng `H[71]` sang cặp trước và thu nạp `1-0` `H[74]` (`有解有入...`) vào đúng cặp dịch.
   - `bv_s09a`: Chuyển `H[45]` (`咦到這裏，切忌錯會。`) về cặp dịch tương ứng và cắt bỏ trọn 10 câu công án Thiền khuyết dịch (`H[47..56]`).
   - `bv_s17`, `bv_s24a`: Gộp 2 cặp vắt mệnh đề thành `2-2` chuẩn nghĩa.
   - `bv_s19`: Cắt bỏ câu Hán liệt kê bị lược dịch `H[30]` (`世無難則驕奢必起，`).
   - `bv_s25`: Cắt bỏ 2 câu Hán bị lược dịch `H[57,58]` (`今彼三家村裏愚夫愚婦...`).
2. Tầng 2 (`_resolve_remaining_unmatched`): Giải quyết mọi cặp `1-0` / `0-1` còn lại
   (như `bv_s25 H[72]` `此說因吾卿大方李公居士...` không có bản dịch) theo ngưỡng tỷ lệ.
3. Xuất `data_processed_baovuong/05_aligned/baovuong_aligned_final.json` và
   `data_processed_baovuong/05_aligned/postprocess_audit.json`.
"""

import argparse
import json
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aligners.common import (
    BOOK_ALIGN_PROFILES,
    build_pair_record,
    load_alignment_blocks,
    save_predictions,
)


def _cjk_len(text: str) -> int:
    return sum(1 for ch in text if 0x4E00 <= ord(ch) <= 0x9FFF)


def _word_len(text: str) -> int:
    return len(text.split())


def _pair_ratio(han: str, viet: str) -> float:
    return _word_len(viet) / max(1, _cjk_len(han))


def _compute_median_ratio(pairs: List[Dict[str, Any]]) -> float:
    ratios = [
        _pair_ratio(p["han"], p["viet"])
        for p in pairs
        if p.get("han_indices") and p.get("viet_indices") and _cjk_len(p["han"]) > 0
    ]
    return statistics.median(ratios) if ratios else 1.0


def _merge_cross_clause_pair(
    first: Dict[str, Any],
    second: Dict[str, Any],
    block_meta: Dict[str, Any],
    reason: str,
    audit_events: List[Dict[str, Any]],
) -> Dict[str, Any]:
    merged = build_pair_record(
        block_meta,
        first["han_indices"] + second["han_indices"],
        first["viet_indices"] + second["viet_indices"],
    )
    audit_events.append({
        "block_id": block_meta["block_id"],
        "action": "merge_cross_clause_boundary",
        "reason": reason,
        "from_types": [first["type"], second["type"]],
        "to_type": merged["type"],
        "han": merged["han"],
        "viet": merged["viet"],
    })
    return merged


def _apply_verified_block_fixes(
    block_pairs: List[Dict[str, Any]],
    block_meta: Dict[str, Any],
    audit_events: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Tầng 1: Áp dụng các quy tắc ranh giới & lọc đoạn khuyết dịch đã xác minh trên từng block.
    Mỗi quy tắc kiểm tra chặt chẽ `han_indices`/`viet_indices` và tiền tố nội dung trước khi sửa.
    """
    bid = block_meta["block_id"]
    han_sents = block_meta["han_sents"]
    out: List[Dict[str, Any]] = []
    n = len(block_pairs)
    i = 0

    while i < n:
        cur = block_pairs[i]

        # 1. bv_s06: Tái cân bằng H[71] sang cặp trước và thu nạp 1-0 H[74] vào cặp kế tiếp
        if (
            bid == "bv_s06"
            and i + 2 < n
            and cur.get("han_indices") == [68, 69, 70]
            and cur.get("viet_indices") == [46]
            and block_pairs[i + 1].get("han_indices") == [71, 72, 73]
            and block_pairs[i + 1].get("viet_indices") == [47]
            and block_pairs[i + 2].get("han_indices") == [74]
            and block_pairs[i + 2].get("viet_indices") == []
            and han_sents[71].startswith("此二道交")
            and han_sents[74].startswith("有解有入")
        ):
            p1 = build_pair_record(block_meta, [68, 69, 70, 71], [46])
            p2 = build_pair_record(block_meta, [72, 73, 74], [47])
            audit_events.append({
                "block_id": bid,
                "action": "rebalance_boundary_and_absorb_10",
                "from_types": [cur["type"], block_pairs[i + 1]["type"], block_pairs[i + 2]["type"]],
                "to_types": [p1["type"], p2["type"]],
                "moved_han_indices": [71, 74],
                "pairs": [
                    {"han": p1["han"], "viet": p1["viet"]},
                    {"han": p2["han"], "viet": p2["viet"]},
                ],
            })
            out.extend([p1, p2])
            i += 3
            continue

        # 2. bv_s09a: Chuyển H[45] về cặp dịch tương ứng và cắt trọn 10 câu công án khuyết dịch H[47..56]
        if (
            bid == "bv_s09a"
            and i + 5 < n
            and cur.get("han_indices") == [44, 45]
            and cur.get("viet_indices") == [31]
            and block_pairs[i + 1].get("han_indices") == [46, 47, 48, 49, 50, 51, 52]
            and block_pairs[i + 1].get("viet_indices") == [32]
            and [block_pairs[i + k].get("han_indices") for k in range(2, 6)] == [[53], [54], [55], [56]]
            and all(block_pairs[i + k].get("viet_indices") == [] for k in range(2, 6))
            and han_sents[45].startswith("咦到這裏")
        ):
            p1 = build_pair_record(block_meta, [44], [31])
            p2 = build_pair_record(block_meta, [45, 46], [32])
            dropped_idxs = list(range(47, 57))
            audit_events.append({
                "block_id": bid,
                "action": "trim_untranslated_koan_and_rebalance",
                "from_types": [block_pairs[i + k]["type"] for k in range(6)],
                "to_types": [p1["type"], p2["type"]],
                "dropped_han_indices": dropped_idxs,
                "dropped_han_sentences": [han_sents[idx] for idx in dropped_idxs],
                "pairs": [
                    {"han": p1["han"], "viet": p1["viet"]},
                    {"han": p2["han"], "viet": p2["viet"]},
                ],
            })
            out.extend([p1, p2])
            i += 6
            continue

        # 3 & 5. Gộp các cặp vắt mệnh đề (bv_s01, bv_s14a, bv_s16, bv_s17, bv_s24a) thành 2-2 / 3-2
        if i + 1 < n:
            nxt = block_pairs[i + 1]
            cross_clause_specs = (
                ("bv_s01", [9], [6], [10, 11], [7], "Câu '蓮大師尚欲見而未能。' của H[9] nằm ở đầu V[7]."),
                ("bv_s14a", [1], [1], [2], [2], "Cụm '欲入三昧。' của H[1] nằm ở đầu V[2]."),
                ("bv_s16", [116], [81], [117, 118], [82], "Cụm '謂師但隨自意以垂其言。' của H[116] nằm ở đầu V[82]."),
                ("bv_s17", [53], [37], [54], [38], "Vế cuối '乃能遠破界之相也。' của H[53] nằm ở đầu V[38]."),
                ("bv_s24a", [11], [11], [12], [12], "Vế cuối '五體投地胡跪合掌，志心奉勸。' của H[11] nằm ở đầu V[12]."),
            )
            matched_cross = False
            for t_bid, h1, v1, h2, v2, reason in cross_clause_specs:
                if (
                    bid == t_bid
                    and cur.get("han_indices") == h1
                    and cur.get("viet_indices") == v1
                    and nxt.get("han_indices") == h2
                    and nxt.get("viet_indices") == v2
                ):
                    out.append(_merge_cross_clause_pair(cur, nxt, block_meta, reason, audit_events))
                    i += 2
                    matched_cross = True
                    break
            if matched_cross:
                continue

        # 4. bv_s19: Cắt bỏ câu H[30] ('世無難則驕奢必起，') bị bản Việt lược dịch
        if (
            bid == "bv_s19"
            and cur.get("han_indices") == [30, 31]
            and cur.get("viet_indices") == [29]
            and han_sents[30].startswith("世無難則驕奢必起")
        ):
            trimmed = build_pair_record(block_meta, [31], [29])
            audit_events.append({
                "block_id": bid,
                "action": "trim_untranslated_clause",
                "from_type": cur["type"],
                "to_type": trimmed["type"],
                "dropped_han_indices": [30],
                "dropped_han_sentences": [han_sents[30]],
                "han": trimmed["han"],
                "viet": trimmed["viet"],
            })
            out.append(trimmed)
            i += 1
            continue

        # 6. bv_s25: Cắt bỏ 2 câu H[57,58] ('今彼三家村裏愚夫愚婦...') bị bản Việt lược dịch
        if (
            bid == "bv_s25"
            and cur.get("han_indices") == [55, 56, 57, 58]
            and cur.get("viet_indices") == [40]
            and han_sents[57].startswith("今彼三家村裏愚夫愚婦")
        ):
            trimmed = build_pair_record(block_meta, [55, 56], [40])
            audit_events.append({
                "block_id": bid,
                "action": "trim_untranslated_clause",
                "from_type": cur["type"],
                "to_type": trimmed["type"],
                "dropped_han_indices": [57, 58],
                "dropped_han_sentences": [han_sents[57], han_sents[58]],
                "han": trimmed["han"],
                "viet": trimmed["viet"],
            })
            out.append(trimmed)
            i += 1
            continue

        out.append(cur)
        i += 1

    return out


def _resolve_remaining_unmatched(
    block_pairs: List[Dict[str, Any]],
    block_meta: Dict[str, Any],
    median_ratio: float,
    audit_events: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Tầng 2: Xử lý tự động các cặp 1-0 / 0-1 còn sót lại theo cân bằng tỷ lệ với hàng xóm.
    """
    resolved: List[Dict[str, Any]] = []
    n = len(block_pairs)
    i = 0

    while i < n:
        cur = block_pairs[i]
        h_idx = cur.get("han_indices", [])
        v_idx = cur.get("viet_indices", [])
        if h_idx and v_idx:
            resolved.append(cur)
            i += 1
            continue

        prev_p = resolved[-1] if resolved else None
        next_p = block_pairs[i + 1] if i + 1 < n else None
        best_choice: Optional[Tuple[str, float, Dict[str, Any]]] = None

        if prev_p is not None and prev_p.get("han_indices") and prev_p.get("viet_indices"):
            r_b = _pair_ratio(prev_p["han"], prev_p["viet"])
            cand = build_pair_record(
                block_meta,
                prev_p["han_indices"] + h_idx,
                prev_p["viet_indices"] + v_idx,
            )
            r_a = _pair_ratio(cand["han"], cand["viet"])
            gain = abs(r_b - median_ratio) - abs(r_a - median_ratio)
            if gain > 0.05 and 0.6 <= r_a <= 1.6:
                best_choice = ("prev", gain, cand)

        if next_p is not None and next_p.get("han_indices") and next_p.get("viet_indices"):
            r_b = _pair_ratio(next_p["han"], next_p["viet"])
            cand = build_pair_record(
                block_meta,
                h_idx + next_p["han_indices"],
                v_idx + next_p["viet_indices"],
            )
            r_a = _pair_ratio(cand["han"], cand["viet"])
            gain = abs(r_b - median_ratio) - abs(r_a - median_ratio)
            if gain > 0.05 and 0.6 <= r_a <= 1.6:
                if best_choice is None or gain > best_choice[1]:
                    best_choice = ("next", gain, cand)

        if best_choice is not None:
            side, _, cand = best_choice
            if side == "prev":
                assert prev_p is not None
                audit_events.append({
                    "block_id": cur["block_id"],
                    "action": "merge_ratio_with_prev",
                    "from_types": [prev_p["type"], cur["type"]],
                    "to_type": cand["type"],
                    "han": cand["han"],
                    "viet": cand["viet"],
                })
                resolved[-1] = cand
                i += 1
            else:
                assert next_p is not None
                audit_events.append({
                    "block_id": cur["block_id"],
                    "action": "merge_ratio_with_next",
                    "from_types": [cur["type"], next_p["type"]],
                    "to_type": cand["type"],
                    "han": cand["han"],
                    "viet": cand["viet"],
                })
                resolved.append(cand)
                i += 2
            continue

        audit_events.append({
            "block_id": cur["block_id"],
            "action": "drop_unmatched_omission",
            "original_type": cur["type"],
            "dropped_han_indices": list(h_idx),
            "dropped_han_sentences": [cur["han"]] if cur.get("han") else [],
            "dropped_viet_indices": list(v_idx),
            "han": cur["han"],
            "viet": cur["viet"],
        })
        i += 1

    return resolved


def run_postprocess(
    raw_aligned_path: Path,
    sections_dir: Path,
    sentences_dir: Path,
    output_path: Path,
    audit_output_path: Path,
) -> Dict[str, Any]:
    raw_payload = json.loads(raw_aligned_path.read_text(encoding="utf-8"))
    raw_pairs = raw_payload.get("pairs", [])

    blocks = load_alignment_blocks(sections_dir, sentences_dir, book="baovuong")
    median_ratio = _compute_median_ratio(raw_pairs)

    pairs_by_block: Dict[str, List[Dict[str, Any]]] = {}
    for p in raw_pairs:
        pairs_by_block.setdefault(p["block_id"], []).append(p)

    final_pairs: List[Dict[str, Any]] = []
    audit_events: List[Dict[str, Any]] = []
    for block in blocks:
        bid = block["block_id"]
        bp = pairs_by_block.get(bid, [])
        tier1 = _apply_verified_block_fixes(bp, block, audit_events)
        tier2 = _resolve_remaining_unmatched(tier1, block, median_ratio, audit_events)
        final_pairs.extend(tier2)

    empty_after = sum(
        1 for p in final_pairs
        if not p.get("han", "").strip() or not p.get("viet", "").strip()
    )
    type_counts = dict(Counter(p["type"] for p in final_pairs))

    han_covered = sum(len(p.get("han_indices", [])) for p in final_pairs)
    viet_covered = sum(len(p.get("viet_indices", [])) for p in final_pairs)
    han_dropped = sum(len(ev.get("dropped_han_indices", [])) for ev in audit_events)

    save_predictions(
        output_path,
        method_name="BertAlign (LaBSE) + Postprocess",
        elapsed_seconds=float(raw_payload.get("elapsed_seconds", 0.0)),
        pairs=final_pairs,
        extra={
            "scope": "full",
            "book": "baovuong",
            "num_blocks": len(blocks),
            "empty_pairs": empty_after,
            "pair_types": type_counts,
            "han_sentences_covered": han_covered,
            "han_sentences_dropped": han_dropped,
            "viet_sentences_covered": viet_covered,
        },
    )

    audit_payload = {
        "input_pairs": len(raw_pairs),
        "output_pairs": len(final_pairs),
        "median_vi_han_ratio": round(median_ratio, 4),
        "han_sentences_covered": han_covered,
        "han_sentences_dropped": han_dropped,
        "viet_sentences_covered": viet_covered,
        "action_counts": dict(Counter(ev["action"] for ev in audit_events)),
        "events": audit_events,
    }
    audit_output_path.parent.mkdir(parents=True, exist_ok=True)
    audit_output_path.write_text(
        json.dumps(audit_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("=" * 70)
    print("STAGE 5B: HẬU XỬ LÝ BERTALIGN [book=baovuong]")
    print("=" * 70)
    print(f"[*] Trung vị tỷ lệ Việt/Hán: {median_ratio:.3f}")
    print(f"[*] Số cặp thô -> sạch:     {len(raw_pairs)} -> {len(final_pairs)} | Cặp rỗng: {empty_after}")
    print(f"[*] Phủ câu Hán:            {han_covered:,} giữ lại + {han_dropped} khuyết dịch = {han_covered + han_dropped:,}")
    print(f"[*] Phủ câu Việt:           {viet_covered:,}")
    print(f"[*] Phân bố kiểu ánh xạ:    {type_counts}")
    print(f"[*] Chi tiết hậu xử lý ({len(audit_events)} sự kiện):")
    for ev in audit_events:
        print(f"    - [{ev['action']}] {ev['block_id']}")
    print(f"    -> {output_path}")
    print(f"    -> {audit_output_path}")
    return audit_payload


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    profile = BOOK_ALIGN_PROFILES["baovuong"]
    aligned_dir = Path(profile["aligned_dir"])
    parser = argparse.ArgumentParser(description="Hậu xử lý BertAlign cho Bảo Vương Tam Muội Niệm Phật Trực Chỉ.")
    parser.add_argument("--input", default=str(aligned_dir / "bertalign_raw.json"))
    parser.add_argument("--sections_dir", default=profile["sections_dir"])
    parser.add_argument("--sentences_dir", default=profile["sentences_dir"])
    parser.add_argument("--output", default=str(aligned_dir / "baovuong_aligned_final.json"))
    parser.add_argument("--audit_output", default=str(aligned_dir / "postprocess_audit.json"))
    args = parser.parse_args()

    run_postprocess(
        raw_aligned_path=Path(args.input),
        sections_dir=Path(args.sections_dir),
        sentences_dir=Path(args.sentences_dir),
        output_path=Path(args.output),
        audit_output_path=Path(args.audit_output),
    )


if __name__ == "__main__":
    main()
