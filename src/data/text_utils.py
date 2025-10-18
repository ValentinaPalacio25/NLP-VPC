import re
import unicodedata
from typing import List, Optional


def trim_lower(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    return str(s).strip().lower()


def collapse_spaces(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    return re.sub(r"\s+", " ", str(s)).strip()


def remove_accents(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    nkfd = unicodedata.normalize("NFKD", str(s))
    return "".join([c for c in nkfd if not unicodedata.combining(c)])


# simple emoji/pictogram removal using unicode ranges
def remove_emojis(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    # remove characters outside basic multilingual plane that are often emojis
    try:
        return re.sub(r"[\U00010000-\U0010ffff]", "", str(s))
    except re.error:
        # fallback for narrow builds
        emoji_pattern = re.compile(
            "[\u2600-\u27bf]|[\u1f300-\u1f6fF]|[\u1f900-\u1f9fF]|[\u1f1e6-\u1f1fF]",
            flags=re.UNICODE,
        )
        return emoji_pattern.sub("", str(s))


def remove_punctuation(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    # Keep letters, numbers and spaces
    return re.sub(r"[^\w\s]", " ", str(s), flags=re.UNICODE)


def extract_emails(s: Optional[str]) -> List[str]:
    if s is None:
        return []
    pattern = re.compile(r"[A-Za-z0-9_.+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]+")
    return pattern.findall(str(s))


def extract_urls(s: Optional[str]) -> List[str]:
    if s is None:
        return []
    pattern = re.compile(r"https?://\S+")
    return pattern.findall(str(s))


def extract_hashtags(s: Optional[str]) -> List[str]:
    if s is None:
        return []
    return re.findall(r"#(\w+)", str(s))


def extract_mentions(s: Optional[str]) -> List[str]:
    if s is None:
        return []
    return re.findall(r"@(\w+)", str(s))


def normalize_yesno(s: Optional[str]) -> Optional[bool]:
    if s is None:
        return None
    t = remove_accents(str(s)).strip().lower()
    if t in {"si", "s", "yes", "y"}:
        return True
    if t in {"no", "n", "false", "f"}:
        return False
    return None


def parse_price(s: Optional[str]) -> Optional[float]:
    if s is None:
        return None
    txt = str(s)
    # remove currency letters and symbols except digits, dot and comma
    txt = re.sub(r"[A-Za-z$\s]+", "", txt)
    # if both dot and comma, assume dot thousands and comma decimals
    if "," in txt and "." in txt:
        txt = txt.replace(".", "").replace(",", ".")
    else:
        # if comma present and no dot, replace comma with dot
        txt = txt.replace(",", ".")
    try:
        return float(re.sub(r"[^0-9\.-]", "", txt))
    except ValueError:
        return None


def extract_size(s: Optional[str]):
    if s is None:
        return None, None
    txt = str(s).lower()
    # buscar talla letra (xs,s,m,l,xl,xxl,t.u)
    m = re.search(r"\b(xxs|xxl|xl|xs|s|m|l|tu)\b", txt)
    talla = m.group(1).upper() if m else None
    # buscar numero
    m2 = re.search(r"(\d{2})", txt)
    talla_num = int(m2.group(1)) if m2 else None
    return talla, talla_num


def normalize_id(s: Optional[str]):
    if s is None:
        return None, False
    txt = re.sub(r"[^A-Za-z0-9]", "", str(s)).upper()
    # ensure at least 3 letters then digits
    m = re.match(r"([A-Z]{3})(\d{1,4})$", txt)
    if not m:
        return None, False
    letters, nums = m.groups()
    nums = nums.zfill(4)
    return f"{letters}-{nums}", True


def clean_name(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    txt = re.sub(r"\([^)]*\)", "", str(s))  # remove parentheses content
    txt = txt.replace("-", " ")
    txt = collapse_spaces(txt)
    txt = remove_accents(txt)
    # title case but keep connectors lowercase
    connectors = {"de", "del", "la", "y", "los", "las", "el"}
    parts = [
        p.capitalize() if p.lower() not in connectors else p.lower()
        for p in txt.split()
    ]
    return " ".join(parts)


def extract_city(s: Optional[str]) -> Optional[str]:
    if s is None:
        return None
    # heuristic: city often after comma or dash, take last token with letters
    parts = re.split(r"[,-]", str(s))
    parts = [p.strip() for p in parts if p.strip()]
    if not parts:
        return None
    candidate = parts[-1]
    # keep only letters and spaces
    candidate = re.sub(r"[^A-Za-zñÑáéíóúÁÉÍÓÚüÜ\s]", "", candidate)
    candidate = collapse_spaces(candidate)
    return candidate
