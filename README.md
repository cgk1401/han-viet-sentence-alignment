# Classical Sino-Vietnamese Sentence Alignment (`han-viet-sentence-alignment`)

An end-to-end automated pipeline for building a high-quality Classical Chinese (*Hán*) – Vietnamese (*Việt*) parallel corpus at the sentence/passage level from text-layer Buddhist PDFs, producing standardized `.tsv` / `.xlsx` (`DONG_HANG`) deliverables and clean monolingual corpora (`han.txt`, `viet.txt`).

---

## Results Overview

The current corpus covers **3 classical Buddhist works** (`6` source PDFs, `650` pages total), yielding **`4,109` validated parallel sentence pairs** with **`0` missing-side pairs (`MISSING = 0`)** and **`100% PASS`** on automated `.tsv` / `.xlsx` format validation:

| Work | Deliverable Directory | Blocks | Hán Sentences (`han.txt`) | Việt Sentences (`viet.txt`) | Valid Pairs (`parallel`) | CJK Chars | Vietnamese Words | `MISSING` | Validation |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| *Sắc Tứ Bách Trượng Thanh Quy* (Vol. 5–6) | [`DELIVERABLES_SUBMISSION/`](DELIVERABLES_SUBMISSION/) | `47` | `2,157` | `1,133` | **`957`** | `19,215` | `28,086` | `0` | **PASS** |
| *Bàng Cư Sĩ Ngữ Lục* (`X69n1336`) | [`DELIVERABLES_BANGCUSI/`](DELIVERABLES_BANGCUSI/) | `205` (`178` verse + `27` dialogue) | `2,195` | `2,220` | **`2,123`** | `13,549` | `13,373` | `0` | **PASS** |
| *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (`T47n1974`) | [`DELIVERABLES_BAOVUONG/`](DELIVERABLES_BAOVUONG/) | `30` (`28` prose + `1` mantra + `1` gatha) | `1,612` | `1,160` | **`1,029`** | `35,870` | `37,743` | `0` | **PASS** |
| **Total** | **3 works (6 PDFs)** | **`282`** | **`5,964`** | **`4,513`** | **`4,109`** | **`68,634`** | **`79,202`** | **`0`** | **PASS** |

---

## 6-Step Pipeline Architecture

The pipeline is parameterized across works via the `--book {bachtruong, bangcusi, baovuong}` flag:

```text
01_raw_pdf/ (6 source PDFs)
   │
   ▼  [Step 1: src/01_extract_raw.py]
   │  Extract text layer via PyMuPDF + Tukey IQR bbox scan for right-margin truncation
   ▼  data_processed*/01_raw_txt/ (+ zh_truncation_warnings.json)
   │
   ▼  [Step 2: src/02_decode_and_clean.py]
   │  Decode VNI-Windows -> Unicode NFC, fix Q6 CMap swaps (18 context rules), strip unilateral text
   ▼  data_processed*/02_decoded_txt/ (+ decode_stats.json)
   │
   ▼  [Step 3: src/03_parse_sections.py]
   │  Lock 1-1 section anchors, normalize U+F900-FAFF, audit CJK coverage & Vi/Zh ratios
   ▼  data_processed*/03_sections/ (+ *_audit.json, han_diff_warnings.json)
   │
   ▼  [Step 4: src/04_segment_sentences.py]
   │  Genre-aware segmentation (prose / dialogue / poem / mantra / gatha) with parenthesis protection
   ▼  data_processed*/04_sentences/ (sentences_han.json, sentences_viet.json)
   │
   ├──► [Line-matched verse] DP-LexBridge (CPU, 0 MB model, Sino-Vietnamese reading bridge) ──┐
   │                                                                                        ▼
   └──► [Prose / Dialogue] BertAlign (LaBSE GPU) + Postprocess ────────────────────► *_aligned_final.json
                                                                                            │
   ▼  [Step 6: src/06_export_deliverables.py]
   │  Export 03_text_sach/, 04_dong_hang/*.{tsv,xlsx} (pure-Python OpenXML), REPORT.md & validate
   ▼  DELIVERABLES_*/
```

### Key Technical Highlights

- **Legacy Encoding & PDF Extraction Fixes:**
  - Uses `PyMuPDF (fitz)` instead of `pypdf` to prevent character-splitting artifacts in Vietnamese text.
  - Decodes `VNI-Windows` to Unicode NFC (`src/utils/vni_converter.py`) for *Bách Trượng* Vol. 5.
  - Repairs `CMap` character-swap corruption in *Bách Trượng* Vol. 6 (`đĩ→đó`, `vơ→vô`, `cịn→còn`, etc.) using a deterministic mapping table combined with **18 context-sensitive disambiguation rules** (`src/utils/q6_font_corrector.py`).
- **Right-Margin PDF Truncation Detection (Tukey IQR):** Scans line bounding-box widths (`x1 - x0`) via `page.get_text("dict")` to automatically flag truncated Classical Chinese lines in the source PDFs (detecting all `3` truncated lines in *Bàng Cư Sĩ* `X1336` and `0` in *Bảo Vương*).
- **1–1 Structural Anchoring & Reordering Recovery:**
  - *Bàng Cư Sĩ:* Splits into **Stream A** (`178` verse blocks extracted directly from the Vietnamese-side bilingual layout, eliminating `53` verse order mismatches against the Chinese PDF) and **Stream B** (`27` dialogue blocks anchored by Zen master names to resolve the misplaced Section `13. Đại Đồng Phổ Tế`).
  - *Bảo Vương:* Locks `25` sections via `BAOVUONG_SECTION_ANCHORS` (bypassing a misprinted section number `22.` for Section `24` on page 108) and applies fine-grained sub-splits at `S09`, `S14` (mantra), and `S24` (dedication gatha).
- **Hybrid Alignment & Audited Post-Processing:**
  - Runs **BertAlign (`LaBSE`)** for prose and dialogue; disables `--merge-empty` on *Bàng Cư Sĩ* Stream B and *Bảo Vương* so untranslated or truncated source lines are isolated into `unmatched_audit.json` instead of being forced into misaligned pairs.
  - Runs **DP-LexBridge** (lexical/phonetic bridge using Sino-Vietnamese readings) on the `5` line-mismatched verse blocks in *Bàng Cư Sĩ*.
  - Applies deterministic post-processing (`postprocess_*.py`) to repair split quotation brackets, remove PDF truncation seams, isolate verified untranslated passages, and log every transformation to `postprocess_audit.json`.
- **Pure-Python OpenXML Export & Verification:** Generates `.xlsx` workbooks directly via Python's standard library (`DONG_HANG` sheet, columns `Hán` and `Việt`) and runs `validate_deliverables` to guarantee 100% line-by-line parity between `.tsv` and `.xlsx`.

---

## Repository Structure

```text
han-viet-sentence-alignment/
├── 01_raw_pdf/                     # 6 original source PDFs (kept unmodified)
├── src/
│   ├── 01_extract_raw.py           # Step 1: Raw text extraction + Tukey IQR bbox scan
│   ├── 02_decode_and_clean.py      # Step 2: VNI/CMap decoding & text cleaning
│   ├── 03_parse_sections.py        # Step 3: Section Triplet parsing & 1-1 anchor locking
│   ├── 04_segment_sentences.py     # Step 4: Genre-aware sentence segmentation
│   ├── 06_export_deliverables.py   # Step 6: Package DELIVERABLES_* & format validation
│   ├── aligners/
│   │   ├── common.py               # --book profiles & shared DP solver utilities
│   │   ├── bertalign_runner.py     # Step 5: BertAlign (LaBSE) runner wrapper
│   │   ├── dp_length.py            # Baseline: Length-based dynamic programming aligner
│   │   ├── dp_lex_bridge.py        # Baseline & Verse: Sino-Vietnamese lexical-bridge DP
│   │   ├── postprocess_bachtruong.py
│   │   ├── postprocess_bangcusi.py
│   │   └── postprocess_baovuong.py
│   └── utils/
│       ├── vni_converter.py        # VNI-Windows -> Unicode NFC converter
│       ├── q6_font_corrector.py    # Vol. 6 CMap fixer (18 context rules)
│       └── text_cleaner.py         # Text normalization & cleaning helpers
├── benchmark/
│   ├── benchmark_blocks.json       # 6 stratified blocks (2 Dev + 4 Blind Test)
│   ├── gold_set.json               # 74 Gold Standard sentence pairs
│   ├── evaluate.py                 # Strict Pair Exact Match evaluator (P/R/F1)
│   ├── results.md                  # Benchmark comparison across 3 aligners
│   ├── manual_audit_sampler.py     # Stratified manual audit & PDF spot-check sampler
│   └── manual_audit/               # Audit logs (seed=42, seed=2026) & 5-page spot-checks
├── data_processed/                 # Intermediate data: Sắc Tứ Bách Trượng Thanh Quy
├── data_processed_bangcusi/        # Intermediate data: Bàng Cư Sĩ Ngữ Lục
├── data_processed_baovuong/        # Intermediate data: Bảo Vương Tam Muội
├── DELIVERABLES_SUBMISSION/        # Final deliverables: Bách Trượng (957 pairs)
├── DELIVERABLES_BANGCUSI/          # Final deliverables: Bàng Cư Sĩ (2,123 pairs)
├── DELIVERABLES_BAOVUONG/          # Final deliverables: Bảo Vương (1,029 pairs)
├── submission_guideline/           # Remote GPU guide & group submission guidelines
└── run_pipeline.py                 # Master runner for the default book (bachtruong)
```

---

## Requirements & Setup

### 1. Local Environment (CPU — Steps 1–4, DP-LexBridge, Post-processing & Step 6)

- **Python:** `3.10+` (tested on `Python 3.14.7`, Windows 11)
- **Third-party packages:**

```bash
pip install pymupdf==2.1 numpy==2.5.4
```

> String processing, encoding conversion, OpenXML `.xlsx` generation, and format validation rely solely on the Python standard library (`re`, `unicodedata`, `difflib`, `zipfile`, `xml.etree.ElementTree`, `statistics`).

### 2. Remote GPU Environment (Step 5 BertAlign with `LaBSE`)

On Google Colab / Kaggle / any GPU machine, clone `bfsujason/bertalign` into `bertalign_repo` (to avoid shadowing the inner `bertalign` package) and install dependencies:

```bash
git clone https://github.com/bfsujason/bertalign.git bertalign_repo
pip install torch sentence-transformers faiss-cpu numba sentence-splitter googletrans
```

See [`submission_guideline/README_BERTALIGN_REMOTE.md`](submission_guideline/README_BERTALIGN_REMOTE.md) for detailed GPU execution instructions.

---

## Reproducing the Pipeline

### Option 1: Quick Run for *Sắc Tứ Bách Trượng Thanh Quy* (`run_pipeline.py`)

By default, `run_pipeline.py` reuses the pre-computed GPU output `data_processed/05_aligned/bertalign_full.json` (pass `--realign` to recompute Step 5 with `bertalign`):

```bash
python run_pipeline.py
# Or run from a specific step / single step:
python run_pipeline.py --from-step 3
python run_pipeline.py --step 6
```

If re-running from Step 5, run post-processing before exporting deliverables:

```bash
python src/aligners/postprocess_bachtruong.py
python src/06_export_deliverables.py --book bachtruong
```

### Option 2: Step-by-Step Execution per Work (`--book`)

Replace `<BOOK>` with `bachtruong`, `bangcusi`, or `baovuong`:

```bash
# Steps 1 -> 4 (Local CPU)
python src/01_extract_raw.py --book <BOOK>
python src/02_decode_and_clean.py --book <BOOK>
python src/03_parse_sections.py --book <BOOK>
python src/04_segment_sentences.py --book <BOOK>
```

Then run Step 5, post-processing, and Step 6 for the selected work:

- **1. *Sắc Tứ Bách Trượng Thanh Quy* (`bachtruong`):**

```bash
# (GPU) Run BertAlign on all 47 blocks
PYTHONPATH=bertalign_repo python src/aligners/bertalign_runner.py --book bachtruong --max_align 8 --merge-empty
# (Local) Post-process & export deliverables
python src/aligners/postprocess_bachtruong.py
python src/06_export_deliverables.py --book bachtruong
```

- **2. *Bàng Cư Sĩ Ngữ Lục* (`bangcusi`):**

```bash
# (Local) Stream A: Align 178 verse blocks via DP-LexBridge
python src/aligners/dp_lex_bridge.py --book bangcusi
# (GPU) Stream B: Run BertAlign on 27 dialogue blocks (without --merge-empty)
PYTHONPATH=bertalign_repo python src/aligners/bertalign_runner.py --book bangcusi --block-type dialogue --max_align 8
# (Local) Post-process, merge Stream A + B & export deliverables
python src/aligners/postprocess_bangcusi.py
python src/06_export_deliverables.py --book bangcusi
```

- **3. *Bảo Vương Tam Muội Niệm Phật Trực Chỉ* (`baovuong`):**

```bash
# (GPU) Run BertAlign on all 30 blocks (without --merge-empty)
PYTHONPATH=bertalign_repo python src/aligners/bertalign_runner.py --book baovuong --max_align 8
# (Local) Post-process & export deliverables
python src/aligners/postprocess_baovuong.py
python src/06_export_deliverables.py --book baovuong
```

---

## Benchmark & Quality Verification

### 1. Aligner Benchmark (`benchmark/gold_set.json`)

Evaluated using **Strict Pair Exact Match** on `6` stratified blocks (`2` Dev blocks = `13` pairs; `4` Blind Test blocks = `61` pairs; `74` pairs total):

| Method | Dev F1 | Blind Test P | Blind Test R | Blind Test F1 | All F1 | Exact Matches | `MISSING` | Runtime |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **BertAlign (LaBSE)** | `100.0%` | `72.7%` | `78.7%` | **`75.6%`** | **`79.7%`** | `61/74` | `0` | `1.843s` |
| **DP-LexBridge** | `61.5%` | `30.1%` | `36.1%` | `32.8%` | `37.5%` | `30/74` | `0` | `0.845s` |
| **DP-Length** | `30.8%` | `13.7%` | `16.4%` | `14.9%` | `17.5%` | `14/74` | `0` | `0.028s` |

Re-run benchmark scoring:

```bash
python benchmark/evaluate.py
```

### 2. Manual Audit & Source PDF Spot-Checks

- **Source PDF vs. Clean Text Spot-Check:** `5` stratified random pages per PDF × `6` PDFs = `30` pages per round (`100%` match across both rounds).
- **Stratified Random Pair Audit (`50` pairs per work = `150` pairs per round):**
  - Round 1 (`seed=42`, before post-processing fixes): `11/150` boundary errors (`7.3%`) → all `11/11` fixed (`0.0%` on the `seed=42` sample).
  - Round 2 (`seed=2026`, fresh independent sample after post-processing): `12/150` boundary errors (**`8.0%`**, `0` `MISSING`) — well within the acceptance threshold (`<= 30%`).

Generate audit sheets or summarize labeled results:

```bash
python benchmark/manual_audit_sampler.py --seed 2026 --out_dir benchmark/manual_audit/independent_after_fix
python benchmark/manual_audit_sampler.py --summarize --out_dir benchmark/manual_audit
```

---

## Related Documentation

- Deliverable Reports:
  - [`DELIVERABLES_SUBMISSION/REPORT.md`](DELIVERABLES_SUBMISSION/REPORT.md)
  - [`DELIVERABLES_BANGCUSI/REPORT.md`](DELIVERABLES_BANGCUSI/REPORT.md)
  - [`DELIVERABLES_BAOVUONG/REPORT.md`](DELIVERABLES_BAOVUONG/REPORT.md)
- Benchmark & Audit Summaries:
  - [`benchmark/results.md`](benchmark/results.md)
  - [`benchmark/manual_audit/MANUAL_AUDIT_SUMMARY.md`](benchmark/manual_audit/MANUAL_AUDIT_SUMMARY.md)
- GPU & Submission Guides:
  - [`submission_guideline/README_BERTALIGN_REMOTE.md`](submission_guideline/README_BERTALIGN_REMOTE.md)
  - [`submission_guideline/SUBMISSION_GUIDELINES.md`](submission_guideline/SUBMISSION_GUIDELINES.md)
