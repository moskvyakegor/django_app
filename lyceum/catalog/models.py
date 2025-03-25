from datetime import timedelta

from django.core.files.base import ContentFile
from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db.models import (
    BooleanField,
    CASCADE,
    DateTimeField,
    F,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    Model,
    Prefetch,
    SlugField,
)
from django.utils import timezone
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail
from sorl.thumbnail import ImageField
from tinymce.models import HTMLField

from catalog.validators import ValidateMustContain
from core.models import Core, PublishedManager
from rating.models import UserRate


__all__ = ["Category", "Item", "ItemImage", "Tag"]


class ItemManager(PublishedManager):
    def published(self):
        queryset = self.get_queryset().filter(
            is_published=True,
            category__is_published=True,
        )

        queryset = queryset.order_by(
            f"{Item.category.field.name}__{Category.name.field.name}",
            Item.name.field.name,
        )

        queryset = queryset.select_related(
            Item.category.field.name,
            Item.main_image.field.name,
        )

        tag_queryset = Tag.objects.filter(is_published=True).only(
            Tag.name.field.name,
        )
        queryset = queryset.prefetch_related(
            Prefetch(Item.tags.field.name, queryset=tag_queryset),
        )
        queryset = queryset.select_related("category")
        queryset = queryset.order_by("category__name")

        return queryset.only(
            Item.id.field.name,
            Item.name.field.name,
            Item.text.field.name,
            Item.main_image.field.name,
            Item.category.field.name,
            f"{Item.category.field.name}__{Category.name.field.name}",
            f"{Item.tags.field.name}__{Tag.name.field.name}",
        )

    def on_main(self):
        return (
            self.published()
            .filter(
                is_on_main=True,
            )
            .order_by(
                Item.name.field.name,
            )
        )

    def new(self):
        return (
            self.published()
            .filter(created_at__gte=timezone.now() - timedelta(days=7))
            .order_by("?")[:5]
        )

    def friday(self):
        return (
            self.published()
            .filter(updated_at__week_day=6)
            .order_by("-updated_at")[:5]
        )

    def unverified(self):
        return self.published().filter(created_at=F("updated_at"))


class Item(Core):
    objects = ItemManager()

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
    created_at = DateTimeField(
        verbose_name="дата создания",
        auto_now_add=True,
        null=True,
        blank=True,
    )
    updated_at = DateTimeField(
        verbose_name="дата обновления",
        auto_now=True,
        null=True,
        blank=True,
    )

    @property
    def rates_count(self):
        return UserRate.objects.filter(item=self).count()

    @property
    def avg_rate(self):
        if self.rates_count == 0:
            return 0

        return (
            sum(rate.rate for rate in UserRate.objects.filter(item=self))
            / self.rates_count
        )

    def save(self, *args, **kwargs):
        super(Item, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "товары"
        default_related_name = "items"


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
        ordering = ("slug",)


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
        ordering = ("weight", "id")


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
