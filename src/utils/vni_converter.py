"""
src/utils/vni_converter.py
--------------------------
Bộ chuyển đổi bảng mã VNI-Windows (font VNI-Times) sang Unicode UTF-8 chuẩn NFC.
Xử lý đầy đủ các tổ hợp 1-3 ký tự (bao gồm ò->ị, ó->ĩ, ô->ơ, î->ỵ và toàn bộ chữ hoa/thường).
Đặc trị cho văn bản Quyển 5 (SacTuBachTruongThanhQuy-q5.pdf) và running header VNI của Quyển 6.
"""

import re
import unicodedata

ACUTE, GRAVE, HOOK, TILDE, DOT = "\u0301", "\u0300", "\u0309", "\u0303", "\u0323"
CIRC, BREVE = "\u0302", "\u0306"

TONE = {"ù": ACUTE, "ø": GRAVE, "û": HOOK, "õ": TILDE, "ï": DOT}
CIRC_MODS = {"â": "", "á": ACUTE, "à": GRAVE, "å": HOOK, "ã": TILDE, "ä": DOT}
BREVE_MODS = {"ê": "", "é": ACUTE, "è": GRAVE, "ú": HOOK, "ü": TILDE, "ë": DOT}
STANDALONE = {
    "ñ": "đ", "Ñ": "Đ", "ö": "ư", "Ö": "Ư", "ô": "ơ", "Ô": "Ơ",
    "í": "í", "Í": "Í", "ì": "ì", "Ì": "Ì", "æ": "ỉ", "Æ": "Ỉ",
    "ó": "ĩ", "Ó": "Ĩ", "ò": "ị", "Ò": "Ị", "î": "ỵ", "Î": "Ỵ",
}
VOWELS = set("aeouyAEOUYưƯơƠ")


def vni_to_unicode(text: str) -> str:
    """
    Chuyển chuỗi mã VNI-Windows (font VNI-Times) sang Unicode UTF-8 chuẩn NFC.
    Bảo toàn ký tự Hán CJK và ký tự ASCII chuẩn.
    """
    if not text:
        return ""

    out = []
    for ch in text:
        low = ch.lower()
        prev = out[-1] if out else ""
        nfd = unicodedata.normalize("NFD", prev) if prev else ""
        base = nfd[:1]
        has_shape = CIRC in nfd or BREVE in nfd

        if base in VOWELS:
            if base in "aA" and low in BREVE_MODS:
                if BREVE in nfd and BREVE_MODS[low] == "":
                    continue
                if not has_shape:
                    out[-1] = unicodedata.normalize("NFC", prev + BREVE + BREVE_MODS[low])
                    continue
            if base in "aeoAEO" and low in CIRC_MODS:
                if CIRC in nfd and CIRC_MODS[low] == "":
                    continue
                if not has_shape:
                    out[-1] = unicodedata.normalize("NFC", prev + CIRC + CIRC_MODS[low])
                    continue
            if low in TONE:
                out[-1] = unicodedata.normalize("NFC", prev + TONE[low])
                continue

        out.append(STANDALONE.get(ch, ch))

    result = unicodedata.normalize("NFC", "".join(out))
    # Vá lỗi gõ trật tự VNI trong bản gốc PDF (vd: manï -> mạn)
    result = re.sub(r"\b([Mm])a([nN])ï\b", lambda m: f"{m.group(1)}ạ{m.group(2)}", result)
    return result


def is_vni_encoded(text: str, threshold: float = 0.005) -> bool:
    """
    Heuristic kiểm tra xem văn bản có chứa các token đặc trưng của VNI-Windows hay không.
    """
    if not text:
        return False
    vni_chars = re.findall(r"[ñÑöøùúûüæÆåÅäÄëËïÏØîÎ]", text)
    ratio = len(vni_chars) / max(len(text), 1)
    return ratio >= threshold


if __name__ == "__main__":
    sample = "SAÉC TU BAÙCH TRÖÔÏNG THANH QUI QUYEÅN 5: Phaøm haønh giaû sô thuï ñoä ñieäp, löôõng töï, quy vò..."
    print("Test VNI Converter:")
    print("  Input: ", sample)
    print("  Output:", vni_to_unicode(sample))
