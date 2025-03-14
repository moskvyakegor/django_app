from django.db.models import (
    DateTimeField,
    EmailField,
    TextField,
)

from core.models import Core


__all__ = ["Feedback"]


class Feedback(Core):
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
