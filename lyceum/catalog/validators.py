from django.core.exceptions import ValidationError


def have_word_validate(word: str, value: str) -> bool:
    value = "".join(
        letter.upper() for letter in value if letter.isalnum() or letter == " "
    )
    if word.upper() not in value.split():
        return False
    return True


def validate_brilliant_words(value: str):
    first = have_word_validate("роскошно", value)
    second = have_word_validate("превосходно", value)

    if not first and not second:
        raise ValidationError(
            'Данное поле должно содержать слово "роскошно" или "превосходно"',
        )

    return value
