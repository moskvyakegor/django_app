from core.models import Core

from django.db import models


def validate_perfect_word(value):
    return "превосходно" in value or "роскошно" in value


class Item(Core):
    text = models.TextField(verbose_name="Текст", validators=[validate_perfect_word])
