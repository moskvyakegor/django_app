from django.core.exceptions import ValidationError
from django.db.models import (
    BooleanField,
    CharField,
    ImageField,
    Manager,
    Model,
)
from django.utils.translation import gettext_lazy as _

from core.utils import normalize_name


__all__ = ("Core",)


class PublishedManager(Manager):
    def published(self):
        return self.get_queryset().filter(is_published=True)


class Core(Model):
    objects = PublishedManager()

    name = CharField(
        max_length=150,
        verbose_name=_("название"),
        help_text=_("Название должно быть до 150 символов"),
        unique=True,
    )
    normalized_name = CharField(
        max_length=150,
        verbose_name=_("техническое имя"),
        unique=True,
        editable=False,
        null=True,
    )
    is_published = BooleanField(
        default=True,
        verbose_name=_("опубликовано"),
        help_text=(
            _(
                "Если данный чекбокс выключен - то "
                "элемент не будет показан на сайте",
            )
        ),
    )

    def clean(self):
        super().clean()
        self.normalized_name = normalize_name(self.name.lower())
        field = self.__class__.objects.filter(
            normalized_name=self.normalized_name,
        )
        if field.exists() and field.first().pk != self.pk:
            raise ValidationError(
                {"name": _("Элемент с таким названием уже существует")},
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.name[:15]

    class Meta:
        abstract = True


class ImageModel(Model):
    image = ImageField(
        verbose_name=_("картинка"),
        help_text=_("Ссылка на картинку"),
        upload_to="images",
    )

    class Meta:
        abstract = True
