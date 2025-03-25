from os import getenv


__all__ = ("load_bool_value",)


def load_bool_value(key: str, default: bool) -> bool:
    return getenv(key, str(default)).lower() in (
        "true",
        "",
        "yes",
        "1",
        "y",
    )
