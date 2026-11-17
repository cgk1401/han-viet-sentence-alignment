"""
src/utils/text_cleaner.py
-------------------------
Module làm sạch văn bản dùng chung cho cả Hán văn và tiếng Việt:
1. Loại bỏ running header (tiêu đề đầu trang) và footer số trang in.
2. Xóa các chỉ mục chú thích biên tập [1], [2], (1).
3. Cắt lọc triệt để các khối 'LỜI BÀN' của dịch giả (không có trong nguyên tác Hán).
4. Chuẩn hóa khoảng trắng và dấu câu cho văn bản Hán và Việt.
"""

import re


# DANH SÁCH PATTERNS HEADER/FOOTER CẦN XÓA
_HEADER_PATTERNS = [
    # Tiếng Việt / VNI
    r"^\s*Sa[eé]{1,2}c\s+tu\s+Ba[aù]{1,2}ch\s+Tr[öôï]{2,3}ng\s+thanh\s+qu[iy]\s*$",
    r"^\s*Sắc\s+tu\s+Bách\s+Trượng\s+thanh\s+qu[iy]\s*$",
    r"^\s*Quye[åa]n\s+(?:th[öù]{1,2}\s+)?\d+\s*$",
    r"^\s*Quyển\s+(?:thứ\s+)?\d+\s*$",
    # Chữ Hán
    r"^\s*勅修百丈清規\s*$",
    r"^\s*卷第[五六]\s*$",
    # Dòng chỉ chứa số trang lẻ (ví dụ: 38, 45, 71, 3737...)
    r"^\s*\d{1,4}\s*$",
    # Dòng dấu sao trang trí
    r"^\s*[\*\s]{3,}\s*$",
]
_HEADER_REGEX = re.compile("|".join(f"(?:{p})" for p in _HEADER_PATTERNS), re.IGNORECASE | re.MULTILINE)


def remove_running_headers_footers(text: str) -> str:
    """
    Xóa các dòng running header và số trang in riêng lẻ khỏi trang văn bản.
    Bảo toàn các banner trang '=== TRANG X ==='.
    """
    if not text:
        return ""
    
    cleaned_lines = []
    for line in text.splitlines():
        line_strip = line.strip()
        # Giữ nguyên banner trang
        if line_strip.startswith("=== TRANG ") and line_strip.endswith(" ==="):
            cleaned_lines.append(line)
            continue
        # Bỏ qua nếu khớp mẫu header/footer
        if _HEADER_REGEX.match(line_strip):
            continue
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def strip_editorial_notes(text: str) -> str:
    """
    Xóa các chỉ mục chú thích biên tập [1], [2], [10]...
    BẢO TOÀN các mốc Anchor CBETA dạng [1136c18], [1137a14].
    """
    if not text:
        return ""
    # Chỉ xóa [chữ số] thuần túy từ 1-3 chữ số
    text = re.sub(r"\[\d{1,3}\]", "", text)
    # Xóa dạng chú thích trong ngoặc đơn số: (1), (2)
    text = re.sub(r"\(\d{1,2}\)", "", text)
    return text


def remove_commentary_blocks(text: str) -> str:
    """
    Cắt bỏ các khối 'LỜI BÀN' (lời bình của dịch giả ở Quyển 5, không có trong nguyên tác Hán).
    Xử lý xuyên qua ngắt trang nhưng vẫn bảo toàn các banner '=== TRANG X ==='.
    """
    if not text:
        return ""

    pattern = (
        r"(?:LỜI\s+BÀN|LÔØI\s+BAØN)(?:\s+CỦA\s+DỊCH\s+GIẢ)?\s*:?"
        r"[\s\S]*?"
        r"(?:\*\s*\n\s*\*(?:\s+\*)*|\Z)"
    )

    def _keep_page_banners(match: re.Match) -> str:
        banners = re.findall(r"=== TRANG \d+ ===", match.group(0))
        return ("\n" + "\n\n".join(banners) + "\n") if banners else "\n"

    return re.sub(pattern, _keep_page_banners, text, flags=re.IGNORECASE)


def normalize_cjk_text(text: str) -> str:
    """
    Chuẩn hóa khối văn bản chữ Hán:
    - Xóa khoảng trắng thừa giữa các ký tự Hán.
    - Chuẩn hóa dấu chấm thường '.' hoặc '．' thành dấu chấm tròn '。'.
    - Bảo toàn các mốc anchor CBETA [1136c18].
    """
    if not text:
        return ""

    # Đổi dấu chấm thường thành dấu tròn Hán ngữ nếu đứng sau chữ Hán
    text = re.sub(r"([\u4e00-\u9fff])\s*[\.．]", r"\1。", text)
    # Xóa khoảng trắng giữa 2 ký tự CJK
    text = re.sub(r"([\u4e00-\u9fff])\s+([\u4e00-\u9fff])", r"\1\2", text)
    # Lặp lại để gom hết các space liên tiếp
    text = re.sub(r"([\u4e00-\u9fff])\s+([\u4e00-\u9fff])", r"\1\2", text)
    return text


def normalize_vietnamese_punctuation(text: str) -> str:
    """
    Chuẩn hóa khoảng trắng và dấu câu tiếng Việt:
    - Xóa khoảng trắng trước dấu câu (, . : ; ! ?).
    - Đảm bảo đúng 1 khoảng trắng sau dấu câu.
    - Gom nhiều khoảng trắng liên tiếp thành 1.
    """
    if not text:
        return ""

    # Xóa space trước dấu câu
    text = re.sub(r"\s+([,.:;!?])", r"\1", text)
    # Đảm bảo space sau dấu câu nếu kế tiếp là chữ cái
    text = re.sub(r"([,.:;!?])([^\s0-9\"'”’\)])", r"\1 \2", text)
    # Gom khoảng trắng ngang
    text = re.sub(r"[ \t]+", " ", text)
    # Gom nhiều dòng trống thành tối đa 2 dòng trống
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
