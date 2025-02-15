from core.models import Core

from django.db import models


class Item(Core):
    text = models.TextField(
        verbose_name="Текст",
        validators=[lambda val: "превосходно" in val or "роскошно" in val],
    )
