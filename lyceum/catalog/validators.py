import re

from django.core.exceptions import ValidationError


def have_word_validate(word: str, value: str) -> bool:
    tokens = re.split(r"[^а-яёА-ЯЁ]+", value.lower())
    tokens = [token for token in tokens if token]

    if not any(token in ("превосходно", "роскошно") for token in tokens):
        raise ValidationError(
            'Поле должно содержать слово "превосходно" или "роскошно"',
        )

    return value


def validate_brilliant_words(value: str):
    first = have_word_validate("роскошно", value)
    second = have_word_validate("превосходно", value)

    if not first and not second:
        raise ValidationError(
            'Данное поле должно содержать слово "роскошно" или "превосходно"',
        )

    return value
