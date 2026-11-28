"""
benchmark/manual_audit_sampler.py
---------------------------------
Tạo phiếu kiểm tra thủ công cho 3 bộ sách của thành viên 1:
1. Rút mẫu ngẫu nhiên phân tầng 50 cặp/bộ sách (tổng 150 cặp) từ thành phẩm cuối,
   xuất cả bản .md (dễ đọc) và .tsv (dễ điền nhãn trong Excel/VS Code).
2. Chọn 5 trang ngẫu nhiên phân tầng cho mỗi file PDF (6 PDF = 30 trang) kèm sẵn
   nội dung văn bản sạch trong `02_decoded_txt/` để đối chiếu nhanh với PDF gốc.
3. Hỗ trợ `--summarize` để tự động tổng hợp tỷ lệ lỗi (`OMISSION`/`ADDITION`/`MISSING`)
   sau khi người dùng điền xong cột `label`.
"""

import argparse
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Tuple


BOOK_CONFIGS = [
    {
        "key": "bachtruong",
        "title": "Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6)",
        "aligned_json": "data_processed/05_aligned/bachtruong_aligned_final.json",
        "tsv_path": "DELIVERABLES_SUBMISSION/04_dong_hang/SACTUBACHTRUONGTHANHQUY_parallel.tsv",
        "pdfs": [
            {
                "label": "Quyển 5 (Song ngữ VNI/CJK)",
                "pdf_name": "SacTuBachTruongThanhQuy-q5.pdf",
                "decoded_txt": "data_processed/02_decoded_txt/q5_decoded.txt",
            },
            {
                "label": "Quyển 6 (Song ngữ CMap/CJK)",
                "pdf_name": "SacTuBachTruongThanhQuy-q6.pdf",
                "decoded_txt": "data_processed/02_decoded_txt/q6_decoded.txt",
            },
        ],
    },
    {
        "key": "bangcusi",
        "title": "Bàng Cư Sĩ Ngữ Lục (X69n1336)",
        "aligned_json": "data_processed_bangcusi/05_aligned/bangcusi_aligned_final.json",
        "tsv_path": "DELIVERABLES_BANGCUSI/04_dong_hang/BANGCUSINGULUC_parallel.tsv",
        "pdfs": [
            {
                "label": "Bản Việt + Thơ kệ (Dương Đình Hỷ)",
                "pdf_name": "Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf",
                "decoded_txt": "data_processed_bangcusi/02_decoded_txt/vi_decoded.txt",
            },
            {
                "label": "Bản Hán (CBETA X1336)",
                "pdf_name": "Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf",
                "decoded_txt": "data_processed_bangcusi/02_decoded_txt/zh_decoded.txt",
            },
        ],
    },
    {
        "key": "baovuong",
        "title": "Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974)",
        "aligned_json": "data_processed_baovuong/05_aligned/baovuong_aligned_final.json",
        "tsv_path": "DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.tsv",
        "pdfs": [
            {
                "label": "Bản Việt (Minh Chánh)",
                "pdf_name": "Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf",
                "decoded_txt": "data_processed_baovuong/02_decoded_txt/vi_decoded.txt",
            },
            {
                "label": "Bản Hán (CBETA T1974)",
                "pdf_name": "Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf",
                "decoded_txt": "data_processed_baovuong/02_decoded_txt/zh_decoded.txt",
            },
        ],
    },
]


def _stratified_pick(indices: List[int], k: int, rng: random.Random) -> List[int]:
    """Lấy k phần tử phân tầng đều theo thứ tự xuất hiện của danh sách indices."""
    n = len(indices)
    if k >= n:
        return list(indices)
    picked: List[int] = []
    for b in range(k):
        lo = (b * n) // k
        hi = ((b + 1) * n) // k
        bucket = indices[lo:hi]
        picked.append(rng.choice(bucket))
    return picked


def _sample_book_pairs(book_key: str, pairs: List[Dict[str, Any]], rng: random.Random) -> List[Tuple[int, Dict[str, Any]]]:
    """Chọn 50 cặp phân tầng đại diện cho từng đặc thù của bộ sách."""
    if book_key == "bachtruong":
        q5_idx = [i for i, p in enumerate(pairs) if p.get("volume") == 5]
        q6_idx = [i for i, p in enumerate(pairs) if p.get("volume") == 6]
        chosen = _stratified_pick(q5_idx, 25, rng) + _stratified_pick(q6_idx, 25, rng)
    elif book_key == "bangcusi":
        # Luồng B đối thoại (395 cặp) lấy 20 mẫu; Luồng A thơ kệ (1,728 cặp) lấy 30 mẫu
        dial_idx = [i for i, p in enumerate(pairs) if str(p.get("block_id", "")).startswith("bcs_d") or str(p.get("block_id", "")).startswith("bcs_m17_cu")]
        poem_idx = [i for i in range(len(pairs)) if i not in set(dial_idx)]
        chosen = _stratified_pick(dial_idx, 20, rng) + _stratified_pick(poem_idx, 30, rng)
    else:
        chosen = _stratified_pick(list(range(len(pairs))), 50, rng)

    chosen_sorted = sorted(set(chosen))
    return [(idx + 1, pairs[idx]) for idx in chosen_sorted]


def _parse_decoded_pages(decoded_path: Path) -> Dict[int, str]:
    text = decoded_path.read_text(encoding="utf-8")
    parts = re.split(r"^=== TRANG (\d+) ===\s*$", text, flags=re.MULTILINE)
    pages: Dict[int, str] = {}
    for i in range(1, len(parts), 2):
        pno = int(parts[i])
        body = parts[i + 1].strip()
        if body:
            pages[pno] = body
    return pages


def _escape_tsv(val: str) -> str:
    return val.replace("\t", " ").replace("\r", " ").replace("\n", " ").strip()


def generate_sheets(out_dir: Path, seed: int = 42) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)

    pdf_check_lines = [
        "# Phiếu Đối chiếu Thủ công PDF Gốc vs Văn bản Sạch (`>= 5` trang/cuốn)",
        "",
        "> Hướng dẫn (`HUONG_DAN.docx`): Mở từng file PDF trong `01_raw_pdf/` tại đúng các trang gợi ý bên dưới, đối chiếu với đoạn text đã giải mã/làm sạch đi kèm xem có đủ chữ, đúng dấu tiếng Việt, đúng chữ Hán và đúng thứ tự hay không. Sau khi xem xong, điền cột **Kết quả (`Khớp` / `Lệch`)** và **Ghi chú**.",
        "",
    ]

    for cfg in BOOK_CONFIGS:
        key = cfg["key"]
        payload = json.loads(Path(cfg["aligned_json"]).read_text(encoding="utf-8"))
        pairs = payload["pairs"]
        tsv_lines = Path(cfg["tsv_path"]).read_text(encoding="utf-8").splitlines()
        assert len(pairs) == len(tsv_lines), f"{key}: JSON ({len(pairs)}) != TSV ({len(tsv_lines)})"

        sampled = _sample_book_pairs(key, pairs, rng)

        # 1. Xuất TSV chấm mẫu để mở nhanh trên Excel / VS Code
        tsv_out = out_dir / f"{key}_50_pairs.tsv"
        with open(tsv_out, "w", encoding="utf-8", newline="\n") as f:
            f.write("sample_id\ttsv_row\tblock_id\tpages\ttype\than\tviet\tlabel\tnote\n")
            for s_idx, (tsv_row, p) in enumerate(sampled, start=1):
                han_cell, viet_cell = tsv_lines[tsv_row - 1].split("\t")
                f.write(
                    f"{s_idx}\t{tsv_row}\t{_escape_tsv(p['block_id'])}\t"
                    f"{_escape_tsv(str(p.get('pages', '')))}\t{_escape_tsv(p['type'])}\t"
                    f"{_escape_tsv(han_cell)}\t{_escape_tsv(viet_cell)}\t\t\n"
                )

        # 2. Xuất Markdown dễ đọc trực tiếp
        md_out = out_dir / f"{key}_50_pairs.md"
        md_lines = [
            f"# Phiếu Chấm mẫu 50 Cặp — {cfg['title']}",
            "",
            f"- **Nguồn thành phẩm:** `{cfg['tsv_path']}` (`{len(pairs):,}` cặp)",
            f"- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed={seed}`, `n={len(sampled)}` cặp).",
            "- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**",
            "  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).",
            "  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.",
            "  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.",
            "  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).",
            "",
            f"> **Mẹo chấm nhanh:** Bạn chỉ cần mở `{tsv_out.name}` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!",
            "",
            "---",
            "",
        ]
        for s_idx, (tsv_row, p) in enumerate(sampled, start=1):
            han_cell, viet_cell = tsv_lines[tsv_row - 1].split("\t")
            md_lines.extend([
                f"### Mẫu {s_idx:02d} — Dòng TSV `{tsv_row}` | `{p['block_id']}` | Trang `{p.get('pages', '')}` | Kiểu `{p['type']}`",
                f"- **Hán:** {han_cell}",
                f"- **Việt:** {viet_cell}",
                "- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** ",
                "",
            ])
        md_out.write_text("\n".join(md_lines), encoding="utf-8")
        print(f"[✓] Đã tạo phiếu chấm 50 cặp ({key}): {md_out} & {tsv_out}")

        # 3. Xuất 5 trang ngẫu nhiên cho từng PDF của bộ sách
        pdf_check_lines.append(f"## {cfg['title']}")
        pdf_check_lines.append("")
        for pdf_cfg in cfg["pdfs"]:
            pages_map = _parse_decoded_pages(Path(pdf_cfg["decoded_txt"]))
            valid_pnos = sorted(pno for pno, txt in pages_map.items() if len(txt) >= 120)
            chosen_pnos = _stratified_pick(valid_pnos, 5, rng)

            pdf_check_lines.append(f"### File: `01_raw_pdf/{pdf_cfg['pdf_name']}` ({pdf_cfg['label']})")
            pdf_check_lines.append(f"- **5 trang ngẫu nhiên cần soi:** `{chosen_pnos}`")
            pdf_check_lines.append("")
            pdf_check_lines.append("| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |")
            pdf_check_lines.append("|---:|:---:|---|")
            for pno in chosen_pnos:
                pdf_check_lines.append(f"| Trang `{pno}` | `[ ]` | |")
            pdf_check_lines.append("")
            for pno in chosen_pnos:
                snippet_lines = [ln for ln in pages_map[pno].splitlines() if ln.strip()]
                preview = "\n".join(snippet_lines[:18])
                if len(snippet_lines) > 18:
                    preview += f"\n... *(còn {len(snippet_lines) - 18} dòng nữa trong {pdf_cfg['decoded_txt']})*"
                pdf_check_lines.extend([
                    f"<details>",
                    f"<summary>Văn bản sạch trang {pno} (từ <code>{pdf_cfg['decoded_txt']}</code>)</summary>",
                    "",
                    "```text",
                    preview,
                    "```",
                    "",
                    "</details>",
                    "",
                ])
        pdf_check_lines.append("---")
        pdf_check_lines.append("")

    pdf_out = out_dir / "pdf_5page_spotcheck.md"
    pdf_out.write_text("\n".join(pdf_check_lines), encoding="utf-8")
    print(f"[✓] Đã tạo phiếu soi 5 trang PDF: {pdf_out}")


def summarize_audits(out_dir: Path) -> None:
    print("=" * 80)
    print("TỔNG HỢP KẾT QUẢ CHẤM MẪU THỦ CÔNG (3 BỘ SÁCH)")
    print("=" * 80)
    md_rows = [
        "| Bộ sách | Cỡ mẫu | `OK` | `OMISSION` | `ADDITION` | `MISSING` | Tổng lỗi | Tỷ lệ lỗi (%) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    total_checked = 0
    total_err = 0

    for cfg in BOOK_CONFIGS:
        key = cfg["key"]
        tsv_path = out_dir / f"{key}_50_pairs.tsv"
        if not tsv_path.exists():
            print(f"[!] Chưa có file {tsv_path}")
            continue
        lines = tsv_path.read_text(encoding="utf-8").splitlines()[1:]
        counts: Counter = Counter()
        unlabeled = 0
        for line in lines:
            parts = line.split("\t")
            lbl = parts[7].strip().upper() if len(parts) > 7 else ""
            if not lbl:
                unlabeled += 1
            else:
                counts[lbl] += 1

        checked = sum(counts.values())
        ok = counts.get("OK", 0)
        om = counts.get("OMISSION", 0)
        ad = counts.get("ADDITION", 0)
        ms = counts.get("MISSING", 0)
        errs = om + ad + ms
        rate = (errs / checked * 100) if checked > 0 else 0.0
        total_checked += checked
        total_err += errs

        status_note = f" (còn {unlabeled} dòng chưa gán nhãn)" if unlabeled else ""
        print(f"- {cfg['title']}: checked={checked}{status_note} | OK={ok}, OMISSION={om}, ADDITION={ad}, MISSING={ms} | ErrorRate={rate:.2f}%")
        md_rows.append(
            f"| {cfg['title']} | {checked} | {ok} | {om} | {ad} | {ms} | {errs} | **{rate:.1f}%** |"
        )

    overall_rate = (total_err / total_checked * 100) if total_checked > 0 else 0.0
    md_rows.append(f"| **Tổng cộng** | **{total_checked}** | **{total_checked - total_err}** | — | — | — | **{total_err}** | **{overall_rate:.1f}%** |")
    print("\n--- Bảng Markdown dán vào REPORT ---")
    print("\n".join(md_rows))


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Sinh & tổng hợp phiếu kiểm tra thủ công 50 cặp + 5 trang PDF.")
    parser.add_argument("--out_dir", default="benchmark/manual_audit")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--summarize", action="store_true", help="Tổng hợp kết quả sau khi đã điền cột label trong các file *_50_pairs.tsv")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    if args.summarize:
        summarize_audits(out_dir)
    else:
        generate_sheets(out_dir, seed=args.seed)


if __name__ == "__main__":
    main()
