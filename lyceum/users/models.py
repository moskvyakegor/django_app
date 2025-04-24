from django.contrib.auth.models import User
from django.db import models
from django.utils.translation import gettext_lazy as _

from users.managers import CustomUserManager


__all__ = ("User", "Profile")


class User(User):
    objects = CustomUserManager()

    class Meta:
        proxy = True


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name=_("пользователь"),
    )
    birthday = models.DateField(
        null=True,
        blank=True,
        verbose_name=_("дата рождения"),
    )
    image = models.ImageField(
        verbose_name=_("аватарка"),
        upload_to="users/",
        blank=True,
        null=True,
    )
    coffee_count = models.PositiveIntegerField(
        verbose_name=_("количество выпитого кофе"),
        default=0,
        null=False,
    )
    timezone = models.IntegerField(
        default=0,
        verbose_name=_("часовой пояс"),
        null=False,
        help_text=_("Введите числовое значение UTC вашего часового пояса"),
    )

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = _("профиль")
        verbose_name_plural = _("профили")
