__all__ = ()

from os import getenv


def load_bool_value(key: str, default: bool) -> bool:
    return getenv(key, str(default)).lower() in (
        "true",
        "",
        "yes",
        "1",
        "y",
    )
