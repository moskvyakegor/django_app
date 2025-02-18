from django.core.exceptions import ValidationError


def have_word_validate(word: str, value: str) -> bool:
    if word.lower() not in value.lower():
        raise ValidationError(f"{value} должен иметь слово {word}")
    return True


def validate_brilliant_words(value: str):
    first = have_word_validate("роскошно", value)
    second = have_word_validate("превосходно", value)
    return first == second
