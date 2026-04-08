import re
from rapidfuzz import fuzz


def normalize_title(title: str) -> str:
    return re.sub(r'\s+', ' ', re.sub(r'[^a-zA-Z0-9 ]', ' ', title.lower())).strip()


def parse_unit(title: str) -> tuple[float | None, str]:
    lower = title.lower()
    if 'kg' in lower:
        return 1.0, 'kg'
    if ' g' in lower:
        return 500.0, 'g'
    if 'l' in lower:
        return 1.0, 'l'
    return None, ''


def confidence(a: str, b: str) -> float:
    return fuzz.token_set_ratio(a, b) / 100.0
