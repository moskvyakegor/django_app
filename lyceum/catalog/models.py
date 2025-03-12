from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db.models import (
    CASCADE,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    Model,
    SlugField,
    TextField,
)
from sorl.thumbnail import ImageField

from catalog.validators import ValidateMustContain
from core.models import Core


__all__ = ["Category", "Item", "ItemImage", "Tag"]


class Item(Core):
    text = TextField(
        verbose_name="текст",
        validators=[ValidateMustContain("превосходно", "роскошно")],
        help_text=(
            "Описание должно содержать в себе слова "
            '"роскошно" или "превосходно"'
        ),
    )
    category = ForeignKey(
        "Category",
        on_delete=CASCADE,
        verbose_name="категория",
        help_text=(
            "Выберите категорию из выпадающего списка, или "
            'создайте новую при нажатии на "плюсик" справа'
        ),
    )
    tags = ManyToManyField(
        "Tag",
        "tags",
        verbose_name="теги",
        help_text=(
            "Выберите тег из списка, или создайте новый "
            'при нажатии на "плюсик" справа'
        ),
    )
    main_image = ImageField(
        verbose_name="Главная картинка",
        null=True,
        blank=True,
        upload_to="main_images",
    )
    images = ManyToManyField(
        "ItemImage",
        verbose_name="картинки",
        help_text=(
            "Выберите картинку из списка, или создайте новую "
            'при нажатии на "плюсик" справа'
        ),
        blank=True,
        related_name="images",
        editable=False,
    )

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "товары"


class Tag(Core):
    slug = SlugField(
        help_text=(
            "Слаг может состоять только из букв "
            "латиницы, цифр и символов - и _"
        ),
        max_length=200,
        unique=True,
        null=False,
    )

    class Meta:
        verbose_name = "тег"
        verbose_name_plural = "теги"


class Category(Core):
    slug = SlugField(
        help_text=(
            "Слаг может состоять только из букв "
            "латиницы, цифр и символов - и _"
        ),
        max_length=200,
        unique=True,
        null=False,
    )
    weight = IntegerField(
        verbose_name="вес",
        default=100,
        validators=[MinValueValidator(1), MaxValueValidator(32767)],
        help_text="Вес должен входить в диапозон от 0 до 32767",
    )

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "категории"


class ItemImage(Model):
    item = ForeignKey(
        "Item",
        on_delete=CASCADE,
        verbose_name="товар",
    )
    image = ImageField(
        verbose_name="картинка",
    )

    def __str__(self):
        return self.image.name

    class Meta:
        verbose_name = "картинка товара"
        verbose_name_plural = "картинки товаров"


class MainImage(Model):
    image = ImageField(verbose_name="картинка")

    def __str__(self):
        return self.image.name

    class Meta:
        verbose_name = "главная картинка"
        verbose_name_plural = "главные картинки"
