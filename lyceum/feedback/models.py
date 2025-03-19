from django.db.models import (
    CharField,
    DateTimeField,
    EmailField,
    Model,
    TextField,
)


__all__ = ["Feedback"]


class Feedback(Model):
    name = CharField(
        verbose_name="имя пользователя",
        null=True,
        max_length=150,
    )
    text = TextField(
        verbose_name="текст сообщения",
    )
    created_on = DateTimeField(
        auto_now=True,
        verbose_name="дата создания",
    )
    mail = EmailField(
        verbose_name="почта пользователя",
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "фидбек"
        verbose_name_plural = "фидбеки"
