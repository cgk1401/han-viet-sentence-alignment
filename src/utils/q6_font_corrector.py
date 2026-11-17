"""
src/utils/q6_font_corrector.py
------------------------------
Module sửa lỗi phông chữ CMap hoán đổi ký tự đặc thù của Quyển 6
(ó->ĩ, ô->ơ, ò->ị, oa+thanh->ô+thanh) và chuẩn hóa Unicode NFC.
"""

import re
import unicodedata
from typing import Dict, List, Tuple

# 1. BẢNG TỪ ĐIỂN SỬA LỖI CMAP ĐƠN NGHĨA ĐẶC TRÙ QUYỂN 6
# Tự động hỗ trợ các biến thể chữ thường / Viết hoa đầu / IN HOA.
_UNAMBIGUOUS_CMAP_WORDS: Dict[str, str] = {
    # Lỗi ó -> ĩ
    "đĩ": "đó", "cĩ": "có", "nĩi": "nói", "ngĩn": "ngón", "khĩ": "khó",
    "giĩ": "gió", "phĩ": "phó", "phĩng": "phóng", "nĩng": "nóng", "hĩa": "hóa",
    "tĩc": "tóc", "gĩc": "góc", "bĩng": "bóng", "chĩng": "chóng", "đĩng": "đóng",
    "đĩn": "đón", "thĩi": "thói", "gĩt": "gót", "mĩn": "món", "mĩng": "móng",
    "sĩc": "sóc", "sĩng": "sóng", "ngĩ": "ngó", "khĩa": "khóa",

    # Lỗi ô -> ơ
    "vơ": "vô", "khơng": "không", "thơng": "thông", "cơng": "công",
    "mơn": "môn", "tơn": "tôn", "chuơng": "chuông", "đơng": "đông",
    "hơm": "hôm", "tơi": "tôi", "ngơi": "ngôi", "muơn": "muôn",
    "nuơi": "nuôi", "hơng": "hông", "phơ": "phô", "tơng": "tông",
    "ngơn": "ngôn", "đơi": "đôi", "bơng": "bông", "khuơn": "khuôn",
    "trơng": "trông", "thơ": "thô", "đơ": "đô", "thơn": "thôn",
    "cơn": "côn", "vuơng": "vuông", "sơng": "sông", "xuơi": "xuôi",
    "bơi": "bôi", "lơng": "lông", "trơi": "trôi", "suơn": "suôn",
    "khơ": "khô", "mơ": "mô", "lơ": "lô", "bơ": "bô",
    "tơ": "tô", "ơ": "ô", "khơi": "khôi",

    # Lỗi ò -> ị
    "cịn": "còn", "trịn": "tròn", "phịng": "phòng", "vịng": "vòng",
    "lịng": "lòng", "hịm": "hòm", "thịng": "thòng", "dịm": "dòm",
    "hịa": "hòa", "đị": "đò", "địi": "đòi", "tịa": "tòa",

    # Lỗi oa + thanh -> ô + thanh
    "hố": "hóa", "hốn": "hoán", "hồnh": "hoành", "nỗn": "noãn",
    "thốt": "thoát", "xốt": "xoát", "lốt": "loát", "lồi": "loài",
    "đồn": "đoàn",
}

Q6_CMAP_REPLACEMENTS: Dict[str, str] = {}
for _src, _dst in _UNAMBIGUOUS_CMAP_WORDS.items():
    Q6_CMAP_REPLACEMENTS[_src] = _dst
    Q6_CMAP_REPLACEMENTS[_src.capitalize()] = _dst.capitalize()
    Q6_CMAP_REPLACEMENTS[_src.upper()] = _dst.upper()

_WORD_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in sorted(Q6_CMAP_REPLACEMENTS, key=len, reverse=True)) + r")\b"
)

# 2. QUY TẮC THEO NGỮ CẢNH CHO CÁC TỪ ĐỒNG DẠNG VỚI TỪ ĐÚNG
_CONTEXT_RULES: List[Tuple[re.Pattern, object]] = [
    (re.compile(r"\bTHIỀÂN\b"), "THIỀN"),
    (re.compile(r"\bthiềân\b"), "thiền"),
    (re.compile(r"\bHồ\b"), "Hòa"),
    (re.compile(r"\b([Gg]iang\s+hồ|[Tt]ựa\s+hồ)\b|\bhồ\b"), lambda m: m.group(1) or "hòa"),
    (re.compile(r"\bHơn\b"), "Hôn"),
    (re.compile(r"\b(thảnh\s+thơi)\b|\bthơi\b"), lambda m: m.group(1) or "thôi"),
    (re.compile(r"\bdặn(\s+)dị\b"), r"dặn\1dò"),
    (re.compile(r"\bchìa(\s+)khố\b"), r"chìa\1khóa"),
    (re.compile(r"\bkhố(\s+)tụng\b"), r"khóa\1tụng"),
    (re.compile(r"\bthái(\s+)hỗn\b"), r"thái\1hoãn"),
    (re.compile(r"\bhỗn(\s+)bộ\b"), r"hoãn\1bộ"),
    (re.compile(r"\b(cao\s+thanh|xưng|huyên)(\s+)hơ\b"), r"\1\2hô"),
    (re.compile(r"\b(bảo\s+tồn|dĩ\s+tồn\s+cổ\s+ý)\b|\btồn\b"), lambda m: m.group(1) or "toàn"),
    (re.compile(r"\bNgồi(\s+)ra\b"), r"Ngoài\1ra"),
    (re.compile(r"\bngồi(\s+)ra\b"), r"ngoài\1ra"),
    (re.compile(r"\b(bên|ra|trong|người|hàng)(\s+)ngồi\b", re.IGNORECASE), r"\1\2ngoài"),
    (re.compile(r"\blị(\s+sưởi)\b", re.IGNORECASE), lambda m: ("Lò" if m.group(0)[0].isupper() else "lò") + m.group(1)),
    (re.compile(r"\b(đốt\s+một)(\s+)lị\b", re.IGNORECASE), r"\1\2lò"),
]


def correct_q6_text(text: str) -> str:
    """
    Sửa toàn bộ lỗi CMap hoán đổi ký tự đã nhận diện trong Quyển 6 và chuẩn hóa NFC.
    """
    if not text:
        return ""
    text = _WORD_PATTERN.sub(lambda m: Q6_CMAP_REPLACEMENTS[m.group(0)], text)
    for pattern, replacement in _CONTEXT_RULES:
        text = pattern.sub(replacement, text)
    return unicodedata.normalize("NFC", text)


if __name__ == "__main__":
    sample = "Tương vơ thời, Tăng đường nội trang hương, điểm thọ cho người đĩ..."
    print("Test Q6 Corrector:")
    print("  Input: ", sample)
    print("  Output:", correct_q6_text(sample))
