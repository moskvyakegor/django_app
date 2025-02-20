import re

from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class ValidateMustContain:
    def __init__(self, *args, **kwargs):
        self.words = args

    @staticmethod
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

    def __call__(self, value: str):
        for word in self.words:
            self.have_word_validate(word, value)

    def __eq__(self, other):
        return self.words == other.words


def validate_brilliant_words(*args, **kwargs):
    ...
