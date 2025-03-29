from django.db.models import Avg
from django.db.models import (
    CASCADE,
    Model,
    OneToOneField,
)
from django.utils.translation import gettext_lazy as _

from rating.models import UserRate
from users.models import User


__all__ = ("UserStatistics", "ItemStatistics")


class UserStatistics(Model):
    user = OneToOneField(
        User,
        on_delete=CASCADE,
        related_name="statistics",
        verbose_name=_("Пользователь"),
    )

    @property
    def rates_count(self):
        return UserRate.objects.filter(user=self.user).count()

    @property
    def avg_rate(self):
        result = UserRate.objects.filter(user=self.user).aggregate(
            avg=Avg("rate"),
        )
        return result["avg"] or 0

    @property
    def last_worst_rate_item(self):
        try:
            return UserRate.objects.worst_user_rate_for_user(self.user).item
        except AttributeError:
            return None

    @property
    def last_best_rate_item(self):
        try:
            return UserRate.objects.best_user_rate_for_user(self.user).item
        except AttributeError:
            return None

    class Meta:
        verbose_name = _("Статистика пользователя")
        verbose_name_plural = _("Статистика пользователей")

    def __str__(self):
        return f"Статистика {self.user}"


class ItemStatistics(Model):
    item = OneToOneField(
        "catalog.Item",
        on_delete=CASCADE,
        null=True,
        related_name="statistics",
        verbose_name=_("Товар"),
    )

    @property
    def rates_count(self):
        return UserRate.objects.filter(item=self.item).count()

    @property
    def avg_rate(self):
        result = UserRate.objects.filter(item=self.item).aggregate(
            avg=Avg("rate"),
        )
        return result["avg"] or 0

    @property
    def last_worst_rate_user(self):
        try:
            return UserRate.objects.worst_user_rate_for_item(self.item).user
        except AttributeError:
            return None

    @property
    def last_best_rate_user(self):
        try:
            return UserRate.objects.best_user_rate_for_item(self.item).user
        except AttributeError:
            return None

    def user_rate(self, user):
        try:
            return UserRate.objects.get(user=user, item=self.item).rate
        except UserRate.DoesNotExist:
            return None

    class Meta:
        verbose_name = _("статистика товара")
        verbose_name_plural = _("статистика товаров")

    def __str__(self):
        return f"Статистика {self.item}"
