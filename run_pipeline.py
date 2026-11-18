"""
run_pipeline.py
---------------
Script điều phối trung tâm (Master Pipeline Runner) cho toàn bộ Đồ án Dóng hàng Hán - Việt.
Chạy toàn bộ quy trình từ PDF thô -> File TSV/XLSX nghiệm thu hoàn chỉnh:
  Bước 1: src/01_extract_raw.py
  Bước 2: src/02_decode_and_clean.py
  Bước 3: src/03_parse_sections.py
  Bước 4: src/04_segment_sentences.py
  Bước 5: src/05_align_pairs.py
  Bước 6: src/06_export_deliverables.py
"""

import sys
import time
import subprocess
import argparse
from pathlib import Path

STEPS = [
    (1, "src/01_extract_raw.py", "Trích xuất Raw Text từ 2 file PDF gốc"),
    (2, "src/02_decode_and_clean.py", "Giải mã VNI (Q5), sửa CMap (Q6) và làm sạch"),
    (3, "src/03_parse_sections.py", "Bóc tách Section Triplet (Hán - Phiên âm - Việt) & khóa Anchor"),
    (4, "src/04_segment_sentences.py", "Phân đoạn câu Hán & Việt chuẩn hóa"),
    (5, "src/aligners/bertalign_runner.py", "Dóng hàng câu Hán - Việt bằng BertAlign (LaBSE)"),
    (6, "src/06_export_deliverables.py", "Đóng gói bàn giao (TSV, XLSX, REPORT.md) & kiểm định định dạng"),
]

BERTALIGN_FULL_PATH = Path("data_processed/05_aligned/bertalign_full.json")


def run_single_step(step_num: int, total_steps: int, script_path: str, description: str, realign: bool = False) -> bool:
    print("\n" + "=" * 75)
    print(f"BƯỚC {step_num}/{total_steps}: {description}")
    print(f"Script: {script_path}")
    print("=" * 75)

    if step_num == 5 and not realign and BERTALIGN_FULL_PATH.exists():
        print(f"[✓] Sử dụng kết quả BertAlign đã chạy sẵn từ GPU: {BERTALIGN_FULL_PATH}")
        print("    (Truyền thêm `--realign` nếu muốn chạy lại Step 5 trên máy có cài bertalign.)")
        return True

    start_t = time.time()
    cmd = [sys.executable, script_path]
    if step_num == 5:
        cmd.extend(["--max_align", "8", "--merge-empty"])

    try:
        res = subprocess.run(cmd, check=True)
        elapsed = time.time() - start_t
        print(f"[✓] Bước {step_num} thành công ({elapsed:.2f}s)")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[x] LỖI ở Bước {step_num}: Mã thoát {e.returncode}")
        return False
    except Exception as e:
        print(f"[x] LỖI ngoại lệ ở Bước {step_num}: {e}")
        return False


def main():
    total_steps = len(STEPS)
    parser = argparse.ArgumentParser(description="Chạy Pipeline Dóng hàng Hán - Việt.")
    parser.add_argument("--step", type=int, default=None, help=f"Chạy riêng một bước cụ thể (1-{total_steps})")
    parser.add_argument("--from-step", type=int, default=1, help="Bắt đầu chạy từ bước X (mặc định: 1)")
    parser.add_argument("--realign", action="store_true", help="Chạy lại Bước 5 (cần máy có cài bertalign)")
    args = parser.parse_args()

    total_start = time.time()
    print("*" * 75)
    print("  KHỞI ĐỘNG PIPELINE DÓNG HÀNG HÁN - VIỆT (Q5 & Q6)")
    print("  Tác phẩm: Sắc Tứ Bách Trượng Thanh Quy (勅修百丈清規)")
    print("*" * 75)

    if args.step:
        # Chạy riêng 1 bước
        target = [s for s in STEPS if s[0] == args.step]
        if not target:
            print(f"Bước {args.step} chưa có trong STEPS. Chọn từ 1 đến {total_steps}.")
            return
        num, path, desc = target[0]
        run_single_step(num, total_steps, path, desc, realign=args.realign)
    else:
        # Chạy từ from-step đến hết
        for num, path, desc in STEPS:
            if num < args.from_step:
                continue
            success = run_single_step(num, total_steps, path, desc, realign=args.realign)
            if not success:
                print(f"\n[!] Pipeline dừng lại do lỗi ở Bước {num}.")
                sys.exit(1)

    total_elapsed = time.time() - total_start
    print("\n" + "*" * 75)
    print(f"  ĐÃ HOÀN TẤT TOÀN BỘ PIPELINE (1-{total_steps}) TRONG {total_elapsed:.2f} GIÂY!")
    print("  Sản phẩm nộp bài đã sẵn sàng tại: DELIVERABLES_SUBMISSION/")
    print("*" * 75)


if __name__ == "__main__":
    main()
