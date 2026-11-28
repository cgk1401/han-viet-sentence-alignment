"""
src/aligners/postprocess_bangcusi.py
------------------------------------
Hậu xử lý Luồng B (stream_b_bertalign.json) và gộp với Luồng A (stream_a_aligned.json)
để tạo tập cặp song ngữ hoàn chỉnh cho *Bàng Cư Sĩ Ngữ Lục* (kết thúc Bước 5):

1. Tự động phát hiện và loại bỏ các cặp dính vết cụt dòng trên PDF chữ Hán
   dựa trên chữ ký nối dòng từ `zh_truncation_warnings.json`.
2. Tự động xử lý các cặp 1-0 / 0-1 (từ `stream_b_bertalign.json` chạy với `--merge-empty` tắt):
   - Vá cặp ngoặc trích dẫn `「」` bị chẻ đôi qua 2 câu (vd: `bcs_d05_bachlinh` -> `2-2`).
   - Tách lại mẫu `(1-2) + (1-0)` thành hai cặp `1-1` khi khớp cấu trúc hai lượt câu
     riêng biệt (vd: `bcs_d14d_mucdong`).
   - Gộp mảnh `0-1` nối tiếp lời thoại khi câu hàng xóm bị hụt vế Việt dưới trung vị
     và tỷ lệ sau gộp cân bằng hơn (vd: `bcs_d16c_cusimat` -> `1-2`).
   - Loại bỏ câu `1-0` / `0-1` khi cả hai câu hàng xóm đã cân đối (trường hợp bản Việt
     bỏ dịch hẳn câu Hán như `bcs_d13_daidongphote#23`).
3. Gộp `stream_b` đã làm sạch (27 dialogue blocks) + `stream_a_aligned.json` (178 poem blocks)
   thành `data_processed_bangcusi/05_aligned/bangcusi_aligned_final.json` và xuất log chi tiết
   vào `data_processed_bangcusi/05_aligned/postprocess_audit.json`.
"""

import argparse
import json
import re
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


def _ends_same_tone(han: str, viet: str) -> bool:
    h_stripped = han.rstrip("」』”’")
    v_stripped = viet.rstrip("”’\"'")
    if not h_stripped or not v_stripped:
        return False
    h_q = h_stripped[-1] in "？?"
    v_q = v_stripped[-1] == "?"
    return h_q == v_q


def build_truncation_seams(warnings_path: Path) -> List[str]:
    """
    Tạo danh sách chữ ký nối dòng bị cụt từ `zh_truncation_warnings.json`
    bằng cách nối phần đuôi mệnh đề của dòng cảnh báo với phần đầu `next_line`.
    """
    if not warnings_path.exists():
        return []
    data = json.loads(warnings_path.read_text(encoding="utf-8"))
    warnings = data.get("warnings", [])
    seams: List[str] = []
    i = 0
    while i < len(warnings):
        w = warnings[i]
        t_clean = re.sub(r"\s+", "", w.get("text", ""))
        t_tail = re.split(r"[。！？；「」]", t_clean)[-1] or t_clean
        chain_tail = t_tail
        j = i
        while (
            j + 1 < len(warnings)
            and warnings[j].get("page") == warnings[j + 1].get("page")
            and warnings[j].get("next_line") == warnings[j + 1].get("text")
        ):
            chain_tail += re.sub(r"\s+", "", warnings[j + 1].get("text", ""))
            j += 1
        nxt_head = re.sub(r"\s+", "", warnings[j].get("next_line", ""))[:8]
        seam = chain_tail + nxt_head
        if len(seam) >= 4:
            seams.append(seam)
        i = j + 1
    return seams


def _compute_median_ratio(pairs: List[Dict[str, Any]]) -> float:
    ratios = [
        _pair_ratio(p["han"], p["viet"])
        for p in pairs
        if p.get("han_indices") and p.get("viet_indices") and _cjk_len(p["han"]) > 0
    ]
    return statistics.median(ratios) if ratios else 1.0


def _resolve_block_pairs(
    block_pairs: List[Dict[str, Any]],
    block_meta: Dict[str, Any],
    seams: List[str],
    median_ratio: float,
    audit_events: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Xử lý các cặp dính vết cụt PDF và các cặp 1-0 / 0-1 trong phạm vi một block.
    """
    # Bước 1: Loại bỏ các cặp chứa chữ ký cụt dòng trên PDF Zh
    kept: List[Dict[str, Any]] = []
    for p in block_pairs:
        h_compact = re.sub(r"\s+", "", p.get("han", ""))
        matched_seams = [s for s in seams if s in h_compact]
        if matched_seams:
            audit_events.append({
                "block_id": p["block_id"],
                "action": "drop_source_truncation",
                "original_type": p["type"],
                "matched_seams": matched_seams,
                "han": p["han"],
                "viet": p["viet"],
            })
            continue
        kept.append(p)

    # Bước 2: Giải quyết từng cặp 1-0 / 0-1 theo ngữ cảnh hàng xóm cùng block
    resolved: List[Dict[str, Any]] = []
    n = len(kept)
    i = 0
    while i < n:
        cur = kept[i]
        h_idx = cur.get("han_indices", [])
        v_idx = cur.get("viet_indices", [])
        if h_idx and v_idx:
            resolved.append(cur)
            i += 1
            continue

        prev_p = resolved[-1] if resolved else None
        next_p = kept[i + 1] if i + 1 < n else None

        # Quy tắc 1: Vá cặp ngoặc trích dẫn Hán `「」` bị chẻ đôi qua 2 cặp
        if not v_idx and h_idx:
            h_cur = cur["han"]
            if (
                next_p is not None
                and h_cur.count("「") > h_cur.count("」")
                and next_p["han"].count("」") > next_p["han"].count("「")
            ):
                merged = build_pair_record(
                    block_meta,
                    h_idx + next_p["han_indices"],
                    next_p["viet_indices"],
                )
                audit_events.append({
                    "block_id": cur["block_id"],
                    "action": "merge_split_quote_with_next",
                    "from_types": [cur["type"], next_p["type"]],
                    "to_type": merged["type"],
                    "han": merged["han"],
                    "viet": merged["viet"],
                })
                resolved.append(merged)
                i += 2
                continue

            if (
                prev_p is not None
                and h_cur.count("」") > h_cur.count("「")
                and prev_p["han"].count("「") > prev_p["han"].count("」")
            ):
                merged = build_pair_record(
                    block_meta,
                    prev_p["han_indices"] + h_idx,
                    prev_p["viet_indices"],
                )
                audit_events.append({
                    "block_id": cur["block_id"],
                    "action": "merge_split_quote_with_prev",
                    "from_types": [prev_p["type"], cur["type"]],
                    "to_type": merged["type"],
                    "han": merged["han"],
                    "viet": merged["viet"],
                })
                resolved[-1] = merged
                i += 1
                continue

        # Quy tắc 2: Tách lại mẫu `(1-2) + (1-0)` thành 2 cặp `1-1` nếu hợp lượt câu
        if (
            not v_idx
            and len(h_idx) == 1
            and prev_p is not None
            and len(prev_p.get("han_indices", [])) == 1
            and len(prev_p.get("viet_indices", [])) == 2
        ):
            ph = prev_p["han_indices"][0]
            pv0, pv1 = prev_p["viet_indices"]
            ch = h_idx[0]
            cand1 = build_pair_record(block_meta, [ph], [pv0])
            cand2 = build_pair_record(block_meta, [ch], [pv1])
            r1 = _pair_ratio(cand1["han"], cand1["viet"])
            r2 = _pair_ratio(cand2["han"], cand2["viet"])
            v1_new_turn = cand2["viet"].lstrip().startswith("-")
            if (
                0.4 <= r1 <= 2.5
                and 0.4 <= r2 <= 2.5
                and (_ends_same_tone(cand1["han"], cand1["viet"]) or v1_new_turn)
            ):
                audit_events.append({
                    "block_id": cur["block_id"],
                    "action": "resplit_12_10_to_two_11",
                    "from_types": [prev_p["type"], cur["type"]],
                    "to_types": [cand1["type"], cand2["type"]],
                    "pairs": [
                        {"han": cand1["han"], "viet": cand1["viet"]},
                        {"han": cand2["han"], "viet": cand2["viet"]},
                    ],
                })
                resolved[-1] = cand1
                resolved.append(cand2)
                i += 1
                continue

        # Quy tắc 3a: Với `0-1` nối tiếp (không mở lượt thoại `-` mới), gộp vào hàng xóm trước nếu câu trước
        # đang có tỷ lệ dưới trung vị (`r_before < median_ratio`) và sau khi gộp vẫn nằm trong ngưỡng hợp lệ.
        if not h_idx and v_idx:
            is_continuation = not cur["viet"].lstrip().startswith("-")
            if prev_p is not None and prev_p.get("han_indices"):
                r_before = _pair_ratio(prev_p["han"], prev_p["viet"])
                cand_prev = build_pair_record(
                    block_meta,
                    prev_p["han_indices"],
                    prev_p["viet_indices"] + v_idx,
                )
                r_after = _pair_ratio(cand_prev["han"], cand_prev["viet"])
                if is_continuation and r_before < median_ratio and 0.6 <= r_after <= 1.5:
                    audit_events.append({
                        "block_id": cur["block_id"],
                        "action": "merge_continuation_with_prev",
                        "from_types": [prev_p["type"], cur["type"]],
                        "to_type": cand_prev["type"],
                        "ratio_before": round(r_before, 3),
                        "ratio_after": round(r_after, 3),
                        "han": cand_prev["han"],
                        "viet": cand_prev["viet"],
                    })
                    resolved[-1] = cand_prev
                    i += 1
                    continue

        # Quy tắc 3b: Với `1-0` hoặc `0-1` còn lại, thử xem gộp vào hàng xóm có giảm sai lệch tỷ lệ hay không
        best_choice: Optional[Tuple[str, float, Dict[str, Any]]] = None
        if prev_p is not None and prev_p.get("han_indices") and prev_p.get("viet_indices"):
            r_b = _pair_ratio(prev_p["han"], prev_p["viet"])
            cand = build_pair_record(
                block_meta,
                prev_p["han_indices"] + h_idx,
                prev_p["viet_indices"] + v_idx,
            )
            r_a = _pair_ratio(cand["han"], cand["viet"])
            if abs(r_a - median_ratio) + 0.05 < abs(r_b - median_ratio) and 0.6 <= r_a <= 1.6:
                best_choice = ("prev", abs(r_b - median_ratio) - abs(r_a - median_ratio), cand)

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

        # Không có hàng xóm nào hụt tương ứng -> loại bỏ (bản dịch bỏ sót câu hoặc mảnh thừa)
        audit_events.append({
            "block_id": cur["block_id"],
            "action": "drop_unmatched_omission",
            "original_type": cur["type"],
            "han": cur["han"],
            "viet": cur["viet"],
        })
        i += 1

    return resolved


def run_postprocess_and_merge(
    stream_a_path: Path,
    stream_b_path: Path,
    sections_dir: Path,
    sentences_dir: Path,
    trunc_warnings_path: Path,
    output_path: Path,
    audit_output_path: Path,
) -> Dict[str, Any]:
    stream_a = json.loads(stream_a_path.read_text(encoding="utf-8"))
    stream_b = json.loads(stream_b_path.read_text(encoding="utf-8"))

    dialogue_blocks = load_alignment_blocks(
        sections_dir,
        sentences_dir,
        book="bangcusi",
        only_block_types=["dialogue"],
    )
    meta_by_block = {b["block_id"]: b for b in dialogue_blocks}

    seams = build_truncation_seams(trunc_warnings_path)
    sb_pairs = stream_b.get("pairs", [])
    median_ratio = _compute_median_ratio(sb_pairs)

    pairs_by_block: Dict[str, List[Dict[str, Any]]] = {}
    for p in sb_pairs:
        pairs_by_block.setdefault(p["block_id"], []).append(p)

    resolved_b: List[Dict[str, Any]] = []
    audit_events: List[Dict[str, Any]] = []
    for block in dialogue_blocks:
        bid = block["block_id"]
        bp = pairs_by_block.get(bid, [])
        resolved_b.extend(
            _resolve_block_pairs(bp, block, seams, median_ratio, audit_events)
        )

    # Xử lý ranh giới vắt block giữa bcs_d15a_giangsu ('Ông bèn đọc bài kệ.') và bcs_d15b_ke3bai ('士有偈曰：...')
    for idx in range(len(resolved_b) - 1):
        p_prev = resolved_b[idx]
        p_next = resolved_b[idx + 1]
        if (
            p_prev["block_id"] == "bcs_d15a_giangsu"
            and p_next["block_id"] == "bcs_d15b_ke3bai"
            and p_prev.get("viet_indices") == [3, 4]
            and p_prev["viet"].endswith("Ông bèn đọc bài kệ.")
            and p_next["han"].startswith("士有偈曰：")
        ):
            v_sents_prev = meta_by_block["bcs_d15a_giangsu"]["viet_sents"]
            moved_intro = v_sents_prev[4].strip()
            updated_prev = build_pair_record(
                meta_by_block["bcs_d15a_giangsu"],
                p_prev["han_indices"],
                [3],
            )
            p_next["viet"] = f"{moved_intro} {p_next['viet']}".strip()
            resolved_b[idx] = updated_prev
            audit_events.append({
                "block_id": "bcs_d15a_giangsu -> bcs_d15b_ke3bai",
                "action": "move_cross_block_intro",
                "moved_viet": moved_intro,
                "han_target": p_next["han"],
                "viet_target": p_next["viet"],
            })
            break

    sa_pairs = stream_a.get("pairs", [])
    merged_pairs = resolved_b + sa_pairs

    empty_after = sum(
        1 for p in merged_pairs
        if not p.get("han", "").strip() or not p.get("viet", "").strip()
    )
    type_counts = dict(Counter(p["type"] for p in merged_pairs))
    b_type_counts = dict(Counter(p["type"] for p in resolved_b))
    a_type_counts = dict(Counter(p["type"] for p in sa_pairs))

    save_predictions(
        output_path,
        method_name="Hybrid (Stream B BertAlign + Postprocess | Stream A DP-LexBridge)",
        elapsed_seconds=float(stream_b.get("elapsed_seconds", 0.0)) + float(stream_a.get("elapsed_seconds", 0.0)),
        pairs=merged_pairs,
        extra={
            "scope": "full",
            "book": "bangcusi",
            "num_blocks": len(dialogue_blocks) + int(stream_a.get("num_blocks", 0)),
            "stream_b_blocks": len(dialogue_blocks),
            "stream_a_blocks": int(stream_a.get("num_blocks", 0)),
            "stream_b_pairs": len(resolved_b),
            "stream_a_pairs": len(sa_pairs),
            "empty_pairs": empty_after,
            "pair_types": type_counts,
            "stream_b_pair_types": b_type_counts,
            "stream_a_pair_types": a_type_counts,
        },
    )

    audit_payload = {
        "stream_b_input_pairs": len(sb_pairs),
        "stream_b_output_pairs": len(resolved_b),
        "stream_a_pairs": len(sa_pairs),
        "merged_total_pairs": len(merged_pairs),
        "median_vi_han_ratio": round(median_ratio, 4),
        "truncation_seams_used": seams,
        "action_counts": dict(Counter(e["action"] for e in audit_events)),
        "events": audit_events,
    }
    audit_output_path.parent.mkdir(parents=True, exist_ok=True)
    audit_output_path.write_text(
        json.dumps(audit_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("=" * 70)
    print("STAGE 5B: HẬU XỬ LÝ LUỒNG B & GỘP TOÀN VĂN [book=bangcusi]")
    print("=" * 70)
    print(f"[*] Trung vị tỷ lệ Việt/Hán (Stream B): {median_ratio:.3f}")
    print(f"[*] Chữ ký cụt dòng Zh nạp tự động:     {seams}")
    print(f"[*] Luồng B (BertAlign sạch): {len(sb_pairs)} -> {len(resolved_b)} cặp ({b_type_counts})")
    print(f"[*] Luồng A (Thơ kệ):         {len(sa_pairs)} cặp ({a_type_counts})")
    print(f"[✓] Tổng sau gộp:             {len(merged_pairs)} cặp | Cặp rỗng: {empty_after}")
    print(f"[*] Chi tiết hậu xử lý ({len(audit_events)} sự kiện):")
    for ev in audit_events:
        print(f"    - [{ev['action']}] {ev['block_id']}")
    print(f"    -> {output_path}")
    print(f"    -> {audit_output_path}")
    return audit_payload


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    profile = BOOK_ALIGN_PROFILES["bangcusi"]
    aligned_dir = Path(profile["aligned_dir"])
    parser = argparse.ArgumentParser(description="Hậu xử lý Luồng B & gộp Luồng A+B cho Bàng Cư Sĩ Ngữ Lục.")
    parser.add_argument("--stream_a", default=str(aligned_dir / "stream_a_aligned.json"))
    parser.add_argument("--stream_b", default=str(aligned_dir / "stream_b_bertalign.json"))
    parser.add_argument("--sections_dir", default=profile["sections_dir"])
    parser.add_argument("--sentences_dir", default=profile["sentences_dir"])
    parser.add_argument("--trunc_warnings", default="data_processed_bangcusi/01_raw_txt/zh_truncation_warnings.json")
    parser.add_argument("--output", default=str(aligned_dir / "bangcusi_aligned_final.json"))
    parser.add_argument("--audit_output", default=str(aligned_dir / "postprocess_audit.json"))
    args = parser.parse_args()

    run_postprocess_and_merge(
        stream_a_path=Path(args.stream_a),
        stream_b_path=Path(args.stream_b),
        sections_dir=Path(args.sections_dir),
        sentences_dir=Path(args.sentences_dir),
        trunc_warnings_path=Path(args.trunc_warnings),
        output_path=Path(args.output),
        audit_output_path=Path(args.audit_output),
    )


if __name__ == "__main__":
    main()
