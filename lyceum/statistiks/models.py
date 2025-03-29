from django.db.models import (
    Avg,
    CASCADE,
    Count,
    Model,
    OneToOneField,
)
from django.utils.translation import gettext_lazy as _

from catalog import models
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

    def get_user_rates_with_items(self):
        item = UserRate.item.field.name
        return UserRate.objects.filter(user=self.user).select_related(
            item,
            f"{item}__{models.Item.category.field.name}",
            f"{item}__statistics",
            f"{item}__{models.Item.main_image.field.name}",
        )

    def get_rate_stats(self):
        result = self.get_user_rates_with_items().aggregate(
            count=Count(UserRate.id.field.name),
            avg=Avg(UserRate.rate.field.name),
        )
        return result["count"], result["avg"] or 0

    @property
    def rates_count(self):
        count, _ = self.get_rate_stats()
        return count

    @property
    def avg_rate(self):
        _, avg = self.get_rate_stats()
        return avg

    @property
    def last_worst_rate_item(self):
        try:
            updated_at = f"-{UserRate.updated_at.field.name}"
            rate_name = UserRate.rate.field.name
            rate = (
                self.get_user_rates_with_items()
                .order_by(
                    rate_name,
                    updated_at,
                )
                .first()
            )
            return rate.item if rate else None
        except AttributeError:
            return None

    @property
    def last_best_rate_item(self):
        try:
            updated_at = UserRate.updated_at.field.name
            rate_name = UserRate.rate.field.name
            rate = (
                self.get_user_rates_with_items()
                .order_by(
                    f"-{rate_name}",
                    f"-{updated_at}",
                )
                .first()
            )
            return rate.item if rate else None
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

    def get_item_rates(self):
        return UserRate.objects.filter(item=self.item).select_related(
            UserRate.user.field.name,
        )

    def get_rate_stats(self):
        result = UserRate.objects.filter(item=self.item).aggregate(
            avg=Avg(UserRate.rate.field.name),
            count=Count(UserRate.rate.field.name),
        )
        return result["count"], result["avg"] or 0

    def user_rate(self, user):
        try:
            return UserRate.objects.get(user=user, item=self.item).rate
        except UserRate.DoesNotExist:
            return None

    @property
    def rates_count(self):
        count, _ = self.get_rate_stats()
        return count

    @property
    def avg_rate(self):
        _, avg = self.get_rate_stats()
        return avg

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

    class Meta:
        verbose_name = _("статистика товара")
        verbose_name_plural = _("статистика товаров")

    def __str__(self):
        return str(_(f"Статистика {self.item}"))
