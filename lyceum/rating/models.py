from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import (
    CASCADE,
    ForeignKey,
    IntegerField,
    Model,
)


__all__ = ("UserRate",)


class UserRate(Model):
    user = ForeignKey(
        "users.User",
        on_delete=CASCADE,
        verbose_name="пользователь",
    )
    item = ForeignKey(
        "catalog.Item",
        on_delete=CASCADE,
        verbose_name="товар",
    )
    rate = IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name="оценка",
    )

    def __str__(self):
        return f"{self.user.username} - {self.item.name} - {self.rate}"

    def clean(self):
        super().clean()
        if UserRate.objects.filter(user=self.user, item=self.item).exists():
            raise ValidationError(
                "Вы уже оценили этот товар",
            )

    class Meta:
        verbose_name = "оценка"
        verbose_name_plural = "оценки"
