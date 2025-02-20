from django.core.exceptions import ValidationError
from django.db.models import BooleanField, CharField, Model

from core.utils import normalize_name


class Core(Model):
    name = CharField(
        max_length=150,
        verbose_name="название",
        help_text="Название должно быть до 150 символов",
        unique=True,
    )
    normalized_name = CharField(
        max_length=150,
        verbose_name="техническое имя",
        unique=True,
        editable=False,
        null=True,
    )
    is_published = BooleanField(
        default=True,
        verbose_name="опубликовано",
        help_text=(
            "Если данный чекбокс выключен - то "
            "элемент не будет показан на сайте"
        ),
    )

    def clean(self):
        super().clean()
        self.normalized_name = normalize_name(self.name)
        field = self.__class__.objects.filter(
            normalized_name=self.normalized_name,
        )
        if self.pk:
            field = field.exclude(pk=self.pk)
        if field.exists():
            raise ValidationError(
                {"name": "Элемент с таким названием уже существует"},
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    class Meta:
        abstract = True
