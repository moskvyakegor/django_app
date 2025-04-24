from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import (
    CASCADE,
    DateTimeField,
    ForeignKey,
    IntegerField,
    Model,
)
from django.utils.translation import gettext_lazy as _

from catalog.models import Item
from rating.managers import UserRateManager
from users.models import User


__all__ = ("UserRate", "UserRateManager")


class UserRate(Model):
    objects = UserRateManager()

    user = ForeignKey(
        User,
        on_delete=CASCADE,
        verbose_name=_("пользователь"),
        related_name="rates",
    )
    item = ForeignKey(
        Item,
        on_delete=CASCADE,
        verbose_name=_("товар"),
        related_name="rates",
    )
    rate = IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name=_("оценка"),
    )
    updated_at = DateTimeField(
        verbose_name=_("дата обновления"),
        auto_now=True,
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.user.username} - {self.item.name} - {self.rate}"

    def clean(self):
        super().clean()
        if UserRate.objects.filter(user=self.user, item=self.item).exists():
            raise ValidationError(
                _("Вы уже оценили этот товар"),
            )

    class Meta:
        verbose_name = _("оценка")
        verbose_name_plural = _("оценки")
