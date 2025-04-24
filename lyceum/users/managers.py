from django.contrib.auth.models import UserManager

import statistiks
import users


__all__ = ()


class CustomUserManager(UserManager):
    def create_statistics_and_profile(self, user):
        statistiks.models.UserStatistics.objects.create(user=user)
        users.models.Profile.objects.create(user=user)

    def create_user(self, username, email=None, password=None, **extra_fields):
        user = super().create_user(
            username,
            email,
            password,
            **extra_fields,
        )
        self.create_statistics_and_profile(user)

        return user

    def create_superuser(self, username, email, password, **extra_fields):
        user = super().create_superuser(
            username,
            email,
            password,
            **extra_fields,
        )
        self.create_statistics_and_profile(user)

        return user
