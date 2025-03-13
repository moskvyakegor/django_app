from django.core.files.base import ContentFile
from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db.models import (
    BooleanField,
    CASCADE,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    Model,
    SlugField,
    TextField,
)
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail
from sorl.thumbnail import ImageField
from tinymce.models import HTMLField

from catalog.validators import ValidateMustContain
from core.models import Core


__all__ = ["Category", "Item", "ItemImage", "Tag"]


class Item(Core):
    text = HTMLField(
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
        related_query_name="tag",
    )
    main_image = ForeignKey(
        "MainImage",
        verbose_name="главная картинка",
        on_delete=CASCADE,
        blank=True,
        null=True,
        related_query_name="main_image",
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
    is_on_main = BooleanField(
        verbose_name="отображать на главной",
        default=False,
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
        related_query_name="item",
    )
    image = ImageField(
        verbose_name="картинка",
        upload_to="item_subimages",
    )

    def __str__(self):
        return self.image.name

    def save(self, *args, **kwargs):
        if not self.pk:
            super(ItemImage, self).save(*args, **kwargs)
            self.item.images.add(self)
            self.item.save()
        else:
            super(ItemImage, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "картинка товара"
        verbose_name_plural = "картинки товаров"


class MainImage(Model):
    image = ImageField(verbose_name="картинка", upload_to="main_images")
    x300_image = ImageField(
        verbose_name="обрезанная картинка",
        help_text=(
            "Сюда сохраняется картинка,"
            " которая сохраняется в размере 300x300"
        ),
        blank=True,
        editable=False,
    )

    def get_image_x300(self):
        return get_thumbnail(self.image, "300", quality=51, crop="center")

    def image_tmb(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width=50')
        return "Нет картинки :("

    image_tmb.short_description = "превью"
    image_tmb.allow_tags = True

    def __str__(self):
        return self.image.name

    def save(self, *args, **kwargs):
        if not self.id:
            super(MainImage, self).save(*args, **kwargs)
            resized = self.get_image_x300()
            self.x300_image.save(
                resized.name,
                ContentFile(resized.read()),
                True,
            )
        super(MainImage, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "главная картинка"
        verbose_name_plural = "главные картинки"
