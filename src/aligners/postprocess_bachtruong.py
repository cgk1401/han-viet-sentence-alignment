"""
src/aligners/postprocess_bachtruong.py
--------------------------------------
Hậu xử lý kết quả BertAlign (`bertalign_full.json`) cho *Sắc Tứ Bách Trượng Thanh Quy* (Q5 & Q6)
nhằm sửa triệt để các cặp lệch ranh giới câu đã xác minh qua kiểm tra mẫu thủ công (Mục 8 Guideline.pdf):

1. `q5_01_1136c18`: Gộp cặp vắt mệnh đề `H[13,14,15]/V[3]` + `H[16,17,18]/V[4]` thành `6-2`.
2. `q5_24_1141b15`: Gộp cặp vắt mệnh đề `H[17,18,19]/V[10]` + `H[20,21]/V[11]` thành `5-2` (`同至寮`).
3. `q5_28_1142b05`: Gộp cặp vắt mệnh đề `H[32,33]/V[20]` + `H[34]/V[21]` thành `3-2` (`鳴照堂板。`).
4. `q6_07_1144b06`: Gộp cặp vắt mệnh đề `H[270]/V[149]` + `H[271]/V[150]` thành `2-2` (`遊山`).
5. `q6_09_1147b19`: Trả `V[14]` (niệm 100 danh hiệu Phật/Bồ-tát) về `H[6]` (`1-7`) và gộp `H[7,8,9]` với `V[15,16]` (`3-2`).
6. `q6_10_1147c08`: Gộp cặp vắt mệnh đề `H[39..44]/V[23]` + `H[45,46]/V[24]` thành `8-2` (bài hồi hướng).
7. `q6_16_1148c18`: Trả `V[14]` (*"Kính cẩn thông bạch.”*) về `H[21]` (`1-4`) và gộp `H[22,23,24,25]` với `V[15]` (`4-1`).

Xuất:
  - `data_processed/05_aligned/bachtruong_aligned_final.json`
  - `data_processed/05_aligned/postprocess_audit.json`
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aligners.common import (
    BOOK_ALIGN_PROFILES,
    build_pair_record,
    load_alignment_blocks,
    save_predictions,
)


def _merge_adjacent(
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


def _apply_verified_fixes(
    block_pairs: List[Dict[str, Any]],
    block_meta: Dict[str, Any],
    audit_events: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    bid = block_meta["block_id"]
    han_sents = block_meta["han_sents"]
    out: List[Dict[str, Any]] = []
    n = len(block_pairs)
    i = 0

    merge_specs = (
        ("q5_01_1136c18", [13, 14, 15], [3], [16, 17, 18], [4], "Vế '須鋪設戒師位座。' của H[16] nằm ở cuối V[3]."),
        ("q5_24_1141b15", [17, 18, 19], [10], [20, 21], [11], "Cụm '同至寮' của H[20] nằm ở cuối V[10]."),
        ("q5_28_1142b05", [32, 33], [20], [34], [21], "Cụm '鳴照堂板。' của H[33] nằm ở đầu V[21]."),
        ("q6_07_1144b06", [270], [149], [271], [150], "Cụm '遊山' của H[271] nằm ở đầu V[149]."),
        ("q6_10_1147c08", [39, 40, 41, 42, 43, 44], [23], [45, 46], [24], "Bài hồi hướng của H[45] nằm vắt qua cuối V[23] và đầu V[24]."),
    )

    while i < n:
        cur = block_pairs[i]

        # 5. q6_09_1147b19: Tái cân bằng V[14] về H[6] và gộp H[7,8,9] với V[15,16]
        if (
            bid == "q6_09_1147b19"
            and i + 2 < n
            and cur.get("han_indices") == [6]
            and cur.get("viet_indices") == [8, 9, 10, 11, 12, 13]
            and block_pairs[i + 1].get("han_indices") == [7]
            and block_pairs[i + 1].get("viet_indices") == [14, 15]
            and block_pairs[i + 2].get("han_indices") == [8, 9]
            and block_pairs[i + 2].get("viet_indices") == [16]
            and han_sents[6].startswith("念時先白贊云")
        ):
            p1 = build_pair_record(block_meta, [6], [8, 9, 10, 11, 12, 13, 14])
            p2 = build_pair_record(block_meta, [7, 8, 9], [15, 16])
            audit_events.append({
                "block_id": bid,
                "action": "rebalance_chant_and_dedication",
                "reason": "Trả V[14] (niệm 100 danh hiệu Phật/Bồ-tát) về H[6] và gộp H[7,8,9] với V[15,16].",
                "from_types": [cur["type"], block_pairs[i + 1]["type"], block_pairs[i + 2]["type"]],
                "to_types": [p1["type"], p2["type"]],
                "pairs": [
                    {"han": p1["han"], "viet": p1["viet"]},
                    {"han": p2["han"], "viet": p2["viet"]},
                ],
            })
            out.extend([p1, p2])
            i += 3
            continue

        # 7. q6_16_1148c18: Trả V[14] ('Kính cẩn thông bạch.') về H[21] và gộp H[22..25] với V[15]
        if (
            bid == "q6_16_1148c18"
            and i + 2 < n
            and cur.get("han_indices") == [21, 22]
            and cur.get("viet_indices") == [11, 12, 13]
            and block_pairs[i + 1].get("han_indices") == [23]
            and block_pairs[i + 1].get("viet_indices") == [14]
            and block_pairs[i + 2].get("han_indices") == [24, 25]
            and block_pairs[i + 2].get("viet_indices") == [15]
            and han_sents[23].startswith("拈度牒")
        ):
            p1 = build_pair_record(block_meta, [21], [11, 12, 13, 14])
            p2 = build_pair_record(block_meta, [22, 23, 24, 25], [15])
            audit_events.append({
                "block_id": bid,
                "action": "rebalance_bell_and_certificate",
                "reason": "Trả V[14] ('Kính cẩn thông bạch.') về H[21] và chuyển H[22] ('再鳴磬一下') sang ghép với H[23,24,25]/V[15].",
                "from_types": [cur["type"], block_pairs[i + 1]["type"], block_pairs[i + 2]["type"]],
                "to_types": [p1["type"], p2["type"]],
                "pairs": [
                    {"han": p1["han"], "viet": p1["viet"]},
                    {"han": p2["han"], "viet": p2["viet"]},
                ],
            })
            out.extend([p1, p2])
            i += 3
            continue

        # Các cặp vắt mệnh đề 2 dòng liền kề
        if i + 1 < n:
            nxt = block_pairs[i + 1]
            matched = False
            for t_bid, h1, v1, h2, v2, reason in merge_specs:
                if (
                    bid == t_bid
                    and cur.get("han_indices") == h1
                    and cur.get("viet_indices") == v1
                    and nxt.get("han_indices") == h2
                    and nxt.get("viet_indices") == v2
                ):
                    out.append(_merge_adjacent(cur, nxt, block_meta, reason, audit_events))
                    i += 2
                    matched = True
                    break
            if matched:
                continue

        out.append(cur)
        i += 1

    return out


def run_postprocess(
    raw_aligned_path: Path,
    sections_dir: Path,
    sentences_dir: Path,
    output_path: Path,
    audit_output_path: Path,
) -> Dict[str, Any]:
    raw_payload = json.loads(raw_aligned_path.read_text(encoding="utf-8"))
    raw_pairs = raw_payload.get("pairs", [])

    blocks = load_alignment_blocks(sections_dir, sentences_dir, book="bachtruong")
    pairs_by_block: Dict[str, List[Dict[str, Any]]] = {}
    for p in raw_pairs:
        pairs_by_block.setdefault(p["block_id"], []).append(p)

    final_pairs: List[Dict[str, Any]] = []
    audit_events: List[Dict[str, Any]] = []
    for block in blocks:
        bid = block["block_id"]
        bp = pairs_by_block.get(bid, [])
        final_pairs.extend(_apply_verified_fixes(bp, block, audit_events))

    empty_after = sum(
        1 for p in final_pairs
        if not p.get("han", "").strip() or not p.get("viet", "").strip()
    )
    type_counts = dict(Counter(p["type"] for p in final_pairs))
    han_covered = sum(len(p.get("han_indices", [])) for p in final_pairs)
    viet_covered = sum(len(p.get("viet_indices", [])) for p in final_pairs)

    save_predictions(
        output_path,
        method_name="BertAlign (LaBSE) + Postprocess",
        elapsed_seconds=float(raw_payload.get("elapsed_seconds", 0.0)),
        pairs=final_pairs,
        extra={
            "scope": "full",
            "book": "bachtruong",
            "num_blocks": len(blocks),
            "empty_pairs": empty_after,
            "pair_types": type_counts,
            "han_sentences_covered": han_covered,
            "viet_sentences_covered": viet_covered,
        },
    )

    audit_payload = {
        "input_pairs": len(raw_pairs),
        "output_pairs": len(final_pairs),
        "han_sentences_covered": han_covered,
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
    print("STAGE 5B: HẬU XỬ LÝ BERTALIGN [book=bachtruong]")
    print("=" * 70)
    print(f"[*] Số cặp thô -> sạch: {len(raw_pairs)} -> {len(final_pairs)} | Cặp rỗng: {empty_after}")
    print(f"[*] Phủ câu Hán/Việt:   {han_covered:,} / {viet_covered:,}")
    print(f"[*] Chi tiết hậu xử lý ({len(audit_events)} sự kiện):")
    for ev in audit_events:
        print(f"    - [{ev['action']}] {ev['block_id']}")
    print(f"    -> {output_path}")
    print(f"    -> {audit_output_path}")
    return audit_payload


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    profile = BOOK_ALIGN_PROFILES["bachtruong"]
    aligned_dir = Path(profile["aligned_dir"])
    parser = argparse.ArgumentParser(description="Hậu xử lý BertAlign cho Sắc Tứ Bách Trượng Thanh Quy (Q5 & Q6).")
    parser.add_argument("--input", default=str(aligned_dir / "bertalign_full.json"))
    parser.add_argument("--sections_dir", default=profile["sections_dir"])
    parser.add_argument("--sentences_dir", default=profile["sentences_dir"])
    parser.add_argument("--output", default=str(aligned_dir / "bachtruong_aligned_final.json"))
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
