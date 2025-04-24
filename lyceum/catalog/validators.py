import re

from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from django.utils.translation import gettext_lazy as _


__all__ = ()


@deconstructible
class ValidateMustContain:
    def __init__(self, *args, **kwargs):
        self.words = args

    def have_word_validate(self, word, value) -> bool:
        pattern = rf"(?<![a-zA-Z0-9а-яА-ЯёЁ_]){word}(?![a-zA-Z0-9а-яА-ЯёЁ_])"
        if not re.search(pattern, value, flags=re.IGNORECASE):
            return False

        return True

    def __call__(self, value):
        cnt_found = 0
        for word in self.words:
            result = self.have_word_validate(word, value)
            cnt_found += int(result)

        if cnt_found == 0:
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
