import re


__all__ = ["normalize_name"]


CHAR_MAP = {
    "a": "а",
    "c": "с",
    "e": "е",
    "k": "к",
    "m": "м",
    "o": "о",
    "p": "р",
    "x": "х",
    "y": "у",
    "b": "в",
    "h": "н",
    "t": "т",
}


def normalize_name(name: str) -> str:
    lower_name = name.lower()
    converted = []
    for ch in lower_name:
        if ch in CHAR_MAP:
            converted.append(CHAR_MAP[ch])
        else:
            converted.append(ch)
    converted_str = "".join(converted)
    converted_str = re.sub(r"[^а-я0-9]", "", converted_str)
    return converted_str
