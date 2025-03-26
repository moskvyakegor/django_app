from django.utils import timezone

from users.models import User


__all__ = ["birthday_context_processor"]


def birthday_context_processor(request):
    today = timezone.now().date()

    birthdays_today = User.objects.filter(
        is_active=True,
    ).select_related("profile")

    birthdays_today = birthdays_today.filter(
        profile__birthday__month=today.month,
        profile__birthday__day=today.day,
    ).values(
        "username",
        "email",
    )

    return {"birthdays_today": list(birthdays_today)}
