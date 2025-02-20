import re

from django.core.exceptions import ValidationError


def have_word_validate(word: str, value: str):
    pattern = (
        r"(?<![a-zA-Z0-9а-яА-ЯёЁ_])"
        r"(?:превосходно|роскошно)(?![a-zA-Z0-9а-яА-ЯёЁ_])"
    )
    if not re.search(pattern, value, flags=re.IGNORECASE):
        raise ValidationError(
            'Поле должно содержать точное слово "превосходно" или "роскошно"',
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
