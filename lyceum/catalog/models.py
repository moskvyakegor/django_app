from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db.models import (
    BooleanField,
    CASCADE,
    DateTimeField,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    OneToOneField,
    SlugField,
)
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _
from sorl.thumbnail import get_thumbnail
from tinymce.models import HTMLField

from catalog.managers import ItemManager
from catalog.validators import ValidateMustContain
from core.models import Core, ImageModel


__all__ = ("Category", "Item", "ItemImage", "Tag")


class Tag(Core):
    slug = SlugField(
        help_text=(
            _(
                "Слаг может состоять только из букв "
                "латиницы, цифр и символов - и _",
            )
        ),
        max_length=200,
        unique=True,
        null=False,
    )

    class Meta:
        verbose_name = _("тег")
        verbose_name_plural = _("теги")
        ordering = ("slug",)


class Category(Core):
    slug = SlugField(
        help_text=(
            _(
                "Слаг может состоять только из букв "
                "латиницы, цифр и символов - и _",
            )
        ),
        max_length=200,
        unique=True,
        null=False,
    )
    weight = IntegerField(
        verbose_name=_("вес"),
        default=100,
        validators=[MinValueValidator(1), MaxValueValidator(32767)],
        help_text=_("Вес должен входить в диапозон от 0 до 32767"),
    )

    class Meta:
        verbose_name = _("категория")
        verbose_name_plural = _("категории")
        ordering = ("weight", "id")


class ItemImage(ImageModel):
    item = ForeignKey(
        "Item",
        on_delete=CASCADE,
        verbose_name=_("товар"),
        related_query_name="item",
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
        verbose_name = _("картинка товара")
        verbose_name_plural = _("картинки товаров")


class MainImage(ImageModel):
    @property
    def x300_image(self):
        return get_thumbnail(self.image, "300", quality=51, crop="center")

    def image_tmb(self):
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width=50')

        return _("Нет картинки :(")

    image_tmb.short_description = _("превью")
    image_tmb.allow_tags = True

    def __str__(self):
        return self.image.name

    class Meta:
        verbose_name = _("главная картинка")
        verbose_name_plural = _("главные картинки")


class Item(Core):
    objects = ItemManager()

    text = HTMLField(
        verbose_name=_("текст"),
        validators=[ValidateMustContain("превосходно", "роскошно")],
        help_text=(
            _(
                "Описание должно содержать в себе слова "
                '"роскошно" или "превосходно"',
            )
        ),
    )
    category = ForeignKey(
        Category,
        on_delete=CASCADE,
        verbose_name=_("категория"),
        help_text=(
            _(
                "Выберите категорию из выпадающего списка, или "
                'создайте новую при нажатии на "плюсик" справа',
            )
        ),
    )
    tags = ManyToManyField(
        Tag,
        "tags",
        verbose_name=_("теги"),
        help_text=(
            _(
                "Выберите тег из списка, или создайте новый "
                'при нажатии на "плюсик" справа',
            )
        ),
        related_query_name="tag",
    )
    main_image = OneToOneField(
        MainImage,
        verbose_name=_("главная картинка"),
        on_delete=CASCADE,
        blank=True,
        null=True,
        related_query_name="main_image",
    )
    images = ManyToManyField(
        ItemImage,
        verbose_name=_("картинки"),
        help_text=(
            _(
                "Выберите картинку из списка, или создайте новую "
                'при нажатии на "плюсик" справа',
            )
        ),
        blank=True,
        related_name="images",
        editable=False,
    )
    is_on_main = BooleanField(
        verbose_name=_("отображать на главной"),
        default=False,
    )
    created_at = DateTimeField(
        verbose_name=_("дата создания"),
        auto_now_add=True,
        null=True,
        blank=True,
    )
    updated_at = DateTimeField(
        verbose_name=_("дата обновления"),
        auto_now=True,
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = _("товар")
        verbose_name_plural = _("товары")
        default_related_name = "items"
