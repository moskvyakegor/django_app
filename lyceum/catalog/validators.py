__all__ = ()

import re

from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from django.utils.translation import gettext_lazy as _


@deconstructible
class ValidateMustContain:
    def __init__(self, *args, **kwargs):
        self.words = args

    def have_word_validate(self, word: str, value: str) -> bool:
        pattern = rf"(?<![a-zA-Z0-9а-яА-ЯёЁ_]){word}(?![a-zA-Z0-9а-яА-ЯёЁ_])"
        if not re.search(pattern, value, flags=re.IGNORECASE):
            return False

        return True

    def __call__(self, value: str):
        values = set()
        for word in self.words:
            result = self.have_word_validate(word, value)
            values.add(result)

        if values == {False}:
            raise ValidationError(
                (
                    _(
                        "Поле должно содержать одно из следующих слов: "
                        + ", ".join(self.words),
                    )
                ),
            )

    def __eq__(self, other):
        return self.words == other.words
