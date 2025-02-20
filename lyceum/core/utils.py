import re

from django.conf import settings


def normalize_name(name: str) -> str:
    lower_name = name.lower()
    converted = []
    for ch in lower_name:
        if ch in settings.CHAR_MAP:
            converted.append(settings.CHAR_MAP[ch])
        else:
            converted.append(ch)
    converted_str = "".join(converted)
    converted_str = re.sub(r"[^а-я0-9]", "", converted_str)
    return converted_str
