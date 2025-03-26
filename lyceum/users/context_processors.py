from datetime import timedelta

from django.utils import timezone

from users.models import Profile, User


__all__ = ["birthday_context_processor"]


def birthday_context_processor(request):
    user = request.user.id
    user_timezone = Profile.objects.filter(user_id=user).values(
        Profile.timezone.field.name,
    )
    if user_timezone:
        time = int(user_timezone[0][Profile.timezone.field.name])
    else:
        time = 0

    today = timezone.now() + timedelta(hours=3) + timedelta(hours=time)
    birthdays_today = (
        User.objects.filter(
            is_active=True,
        )
        .select_related("profile")
        .only()
    )

    birthdays_today = birthdays_today.filter(
        profile__birthday__month=today.month,
        profile__birthday__day=today.day,
    ).values(
        User.username.field.name,
        User.email.field.name,
    )

    return {"birthdays_today": list(birthdays_today)}
