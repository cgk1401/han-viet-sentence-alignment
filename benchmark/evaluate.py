"""
benchmark/evaluate.py
---------------------
Bộ chấm điểm (Evaluation Harness) dùng chung cho tất cả phương pháp ở Bước 5.
Đọc đáp án chuẩn từ `benchmark/gold_set.json` và đối chiếu với các file dự đoán
trong `benchmark/preds/*.json` (bao gồm DP-Length, DP-LexBridge và BertAlign nếu có).

Xuất bảng so sánh chi tiết + phân tích các cặp sai lệch ra `benchmark/results.md`.
"""

import json
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


PairKey = Tuple[Tuple[int, ...], Tuple[int, ...]]


def _pair_to_key(p: Dict[str, Any]) -> PairKey:
    return (tuple(p["han_indices"]), tuple(p["viet_indices"]))


def _evaluate_split(
    gold_blocks: List[Dict[str, Any]],
    preds_by_anchor: Dict[str, List[Dict[str, Any]]],
) -> Dict[str, Any]:
    gold_total = 0
    pred_total = 0
    exact_hits = 0

    total_han = 0
    total_viet = 0
    covered_han = 0
    covered_viet = 0
    missing_pairs = 0
    type_counts: Counter = Counter()
    mismatches: List[Dict[str, Any]] = []

    for gblock in gold_blocks:
        anc = gblock["anchor_id"]
        g_pairs = gblock["pairs"]
        p_pairs = preds_by_anchor.get(anc, [])

        total_han += gblock["num_han_sents"]
        total_viet += gblock["num_viet_sents"]

        g_keys: Set[PairKey] = {_pair_to_key(p) for p in g_pairs}
        p_keys: Set[PairKey] = {_pair_to_key(p) for p in p_pairs}

        gold_total += len(g_pairs)
        pred_total += len(p_pairs)
        exact_hits += len(g_keys & p_keys)

        seen_h: Set[int] = set()
        seen_v: Set[int] = set()
        for p in p_pairs:
            hi, vi = p["han_indices"], p["viet_indices"]
            seen_h.update(hi)
            seen_v.update(vi)
            type_counts[p["type"]] += 1
            if not hi or not vi:
                missing_pairs += 1
            if _pair_to_key(p) not in g_keys:
                mismatches.append({
                    "anchor_id": anc,
                    "split": gblock["split"],
                    "pred_type": p["type"],
                    "han_indices": hi,
                    "viet_indices": vi,
                    "han": p["han"],
                    "viet": p["viet"],
                })

        covered_han += len(seen_h)
        covered_viet += len(seen_v)

    precision = exact_hits / pred_total if pred_total else 0.0
    recall = exact_hits / gold_total if gold_total else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    cov_h = covered_han / total_han if total_han else 0.0
    cov_v = covered_viet / total_viet if total_viet else 0.0

    return {
        "gold_pairs": gold_total,
        "pred_pairs": pred_total,
        "exact_hits": exact_hits,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "cov_han": cov_h,
        "cov_viet": cov_v,
        "missing_pairs": missing_pairs,
        "type_counts": dict(type_counts.most_common()),
        "mismatches": mismatches,
    }


def evaluate_prediction_file(pred_path: Path, gold_data: Dict[str, Any]) -> Dict[str, Any]:
    pred_payload = json.loads(pred_path.read_text(encoding="utf-8"))
    method = pred_payload.get("method", pred_path.stem)
    elapsed = pred_payload.get("elapsed_seconds", None)

    preds_by_anchor: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for p in pred_payload.get("pairs", []):
        preds_by_anchor[p["anchor_id"]].append(p)

    all_blocks = gold_data["blocks"]
    dev_blocks = [b for b in all_blocks if b["split"] == "dev"]
    test_blocks = [b for b in all_blocks if b["split"] == "test"]

    return {
        "method": method,
        "file": pred_path.name,
        "elapsed": elapsed,
        "dev": _evaluate_split(dev_blocks, preds_by_anchor),
        "test": _evaluate_split(test_blocks, preds_by_anchor),
        "all": _evaluate_split(all_blocks, preds_by_anchor),
    }


def format_markdown_report(results: List[Dict[str, Any]]) -> str:
    lines = [
        "# Kết quả Benchmark Dóng hàng Hán – Việt (`gold_set.json`)",
        "",
        "Đánh giá công bằng trên cùng đầu vào Bước 3 & Bước 4 (`2` block Dev = `13` cặp chuẩn; `4` block Blind Test = `61` cặp chuẩn; Tổng = `74` cặp chuẩn).",
        "",
        "## 1. Bảng so sánh tổng hợp (Strict Pair Exact Match)",
        "",
        "| Phương pháp | Dev F1 | Blind Test P | Blind Test R | Blind Test F1 | All F1 | Đúng/Tổng (All) | Phủ Hán/Việt | Thiếu vế (MISSING) | Thời gian |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for r in results:
        d, t, a = r["dev"], r["test"], r["all"]
        time_str = f"{r['elapsed']:.3f}s" if r["elapsed"] is not None else "N/A"
        lines.append(
            f"| **{r['method']}** | {d['f1']*100:.1f}% | "
            f"{t['precision']*100:.1f}% | {t['recall']*100:.1f}% | **{t['f1']*100:.1f}%** | "
            f"{a['f1']*100:.1f}% | {a['exact_hits']}/{a['gold_pairs']} (pred {a['pred_pairs']}) | "
            f"{a['cov_han']*100:.0f}%/{a['cov_viet']*100:.0f}% | {a['missing_pairs']} | {time_str} |"
        )

    lines.extend(["", "## 2. Phân bố kiểu ánh xạ dự đoán (All 6 blocks)", ""])
    for r in results:
        lines.append(f"- **{r['method']}**: `{r['all']['type_counts']}`")

    lines.extend(["", "## 3. Chi tiết các cặp lệch ranh giới so với Gold Standard", ""])
    for r in results:
        mismatches = r["all"]["mismatches"]
        lines.append(f"### `{r['method']}` — {len(mismatches)} cặp dự đoán chưa khớp tuyệt đối")
        lines.append("")
        if not mismatches:
            lines.append("_Khớp 100% toàn bộ cặp._")
        else:
            for idx, m in enumerate(mismatches[:25], 1):
                lines.append(
                    f"{idx}. `{m['anchor_id']}` ({m['split']}) `[{m['pred_type']}]` "
                    f"`H{m['han_indices']} <-> V{m['viet_indices']}`: "
                    f"{m['han'][:55]}... || {m['viet'][:70]}..."
                )
            if len(mismatches) > 25:
                lines.append(f"... *(còn {len(mismatches) - 25} cặp khác)*")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Chấm điểm các file dự đoán trong benchmark/preds/ theo gold_set.json.")
    parser.add_argument("--gold", default="benchmark/gold_set.json")
    parser.add_argument("--preds_dir", default="benchmark/preds")
    parser.add_argument("--report_out", default="benchmark/results.md")
    args = parser.parse_args()

    gold_data = json.loads(Path(args.gold).read_text(encoding="utf-8"))
    pred_files = sorted(Path(args.preds_dir).glob("*.json"))
    if not pred_files:
        print(f"[!] Không tìm thấy file JSON dự đoán nào trong {args.preds_dir}")
        return

    results = [evaluate_prediction_file(p, gold_data) for p in pred_files]
    results.sort(key=lambda r: r["test"]["f1"], reverse=True)

    md_text = format_markdown_report(results)
    Path(args.report_out).write_text(md_text, encoding="utf-8")

    print("=" * 88)
    print(f"{'Method':<20} | {'Dev F1':>8} | {'Test P':>8} | {'Test R':>8} | {'Test F1':>8} | {'All Hit':>10} | {'Time':>7}")
    print("-" * 88)
    for r in results:
        d, t, a = r["dev"], r["test"], r["all"]
        ts = f"{r['elapsed']:.3f}s" if r["elapsed"] is not None else "N/A"
        print(
            f"{r['method']:<20} | {d['f1']*100:7.1f}% | {t['precision']*100:7.1f}% | "
            f"{t['recall']*100:7.1f}% | {t['f1']*100:7.1f}% | "
            f"{a['exact_hits']:>2}/{a['gold_pairs']:<2} (p{a['pred_pairs']:<2}) | {ts:>7}"
        )
    print("=" * 88)
    print(f"[✓] Đã xuất báo cáo so sánh chi tiết: {args.report_out}")


if __name__ == "__main__":
    main()
