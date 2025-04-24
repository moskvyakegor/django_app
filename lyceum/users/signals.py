from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from statistiks.models import UserStatistics
from users.models import Profile


__all__ = ()


User = get_user_model()


@receiver(post_save, sender=User)
def create_user_statistics_and_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)
        UserStatistics.objects.get_or_create(user=instance)
