from django.db.models import BooleanField, CharField, Model


class Core(Model):
    name = CharField(
        max_length=150,
        verbose_name="Название",
        help_text="Название должно быть до 150 символов",
        unique=True,
    )
    is_published = BooleanField(
        default=True,
        verbose_name="Опубликовано",
        help_text=(
            "Если данный чекбокс выключен - то "
            "элемент не будет показан на сайте"
        ),
    )

    class Meta:
        abstract = True
