from core.models import Core

from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
    validate_slug,
)
from django.db.models import (
    CASCADE,
    CharField,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    TextField,
)

from .validators import validate_brilliant_words


class Item(Core):
    text = TextField(
        verbose_name="Текст",
        validators=[validate_brilliant_words],
        help_text=(
            "Описание должно содержать в себе слова "
            '"роскошно" или "превосходно"'
        ),
    )
    category = ForeignKey(
        "Category",
        on_delete=CASCADE,
        verbose_name="Категория",
        help_text=(
            "Выберите категорию из выпадающего списка, или "
            'создайте новую при нажатии на "плюсик" справа'
        ),
    )
    tags = ManyToManyField(
        "Tag",
        "tags",
        verbose_name="Теги",
        help_text=(
            "Выберите тег из списка, или создайте новый "
            'при нажатии на "плюсик" справа'
        ),
    )

    def __str__(self):
        return self.name[:15]

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class Tag(Core):
    slug = CharField(
        max_length=200,
        verbose_name="Слаг",
        validators=[validate_slug],
        unique=True,
        help_text=(
            "Слаг может состоять только из букв "
            "латиницы, цифр и символов - и _"
        ),
    )

    def __str__(self):
        return self.name[:15]

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"


class Category(Core):
    slug = CharField(
        max_length=200,
        unique=True,
        validators=[validate_slug],
        help_text=(
            "Слаг может состоять только из букв "
            "латиницы, цифр и символов - и _"
        ),
    )
    weight = IntegerField(
        verbose_name="Вес",
        default=100,
        validators=[MinValueValidator(1), MaxValueValidator(32767)],
        help_text="Вес должен входить в диапозон от 0 до 32767",
    )

    def __str__(self):
        return self.name[:15]

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
