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

    def save(self, *args, **kwargs):
        self.normalized_name = normalize_name(self.name)
        self.full_clean()
        return super().save(*args, **kwargs)

    class Meta:
        abstract = True
