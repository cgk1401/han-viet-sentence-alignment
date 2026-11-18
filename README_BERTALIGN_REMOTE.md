# Hướng dẫn chạy BertAlign (Method C) trên máy có GPU / Google Colab / Marimo

Trên máy cá nhân không cần tải model `LaBSE` (`~1.88 GB`) hay `PyTorch`. Khi mang code sang máy remote có GPU (như `/marimo/han-viet-sentence-alignment` hoặc Google Colab T4), làm đúng 3 bước sau:

## 1. Clone repo `bertalign` vào `bertalign_repo` (tránh trùng tên module `bertalign`) & cài thư viện
> **Lưu ý quan trọng**: Không clone thẳng thành thư mục `./bertalign` ngay trong gốc dự án vì bên trong repo đó còn một thư mục con `bertalign/` nữa; nếu trùng tên `./bertalign`, Python sẽ hiểu nhầm là package rỗng `(unknown location)`.

Đứng trong `/marimo/han-viet-sentence-alignment`:
```bash
git clone https://github.com/bfsujason/bertalign.git bertalign_repo
pip install torch sentence-transformers faiss-cpu numba sentence-splitter googletrans
```

## 2. Chạy BertAlign xuất kết quả chuẩn hóa
### 2a. Chạy trên `6` block benchmark (chấm điểm công bằng với DP-Length & DP-LexBridge)
```bash
PYTHONPATH=bertalign_repo python src/aligners/bertalign_runner.py --benchmark-only --max_align 8
```
Đầu ra tạo tại: `benchmark/preds/bertalign.json`

### 2b. Chạy toàn văn `47` blocks (dùng cho Bước 6 nếu BertAlign thắng)
```bash
PYTHONPATH=bertalign_repo python src/aligners/bertalign_runner.py --max_align 8 --merge-empty
```
Đầu ra tạo tại: `data_processed/05_aligned/bertalign_full.json`

*(Hoặc bạn có thể chạy luôn `python benchmark/evaluate.py` ngay trên máy remote để xem kết quả `Strict F1` giữa 3 phương pháp trong `benchmark/results.md`!)*

## 3. Chép kết quả về máy cá nhân (nếu muốn làm tiếp Bước 6 trên máy local)
Copy 2 file `benchmark/preds/bertalign.json` và `data_processed/05_aligned/bertalign_full.json` về đúng thư mục trên máy cá nhân rồi chạy:
```bash
python benchmark/evaluate.py
```
