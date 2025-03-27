from django.db.models.signals import post_save
from django.dispatch import receiver

from site_statistics.models import UserStatistics
from users.models import User


__all__ = []


@receiver(post_save, sender=User)
def create_item_statistics(sender, instance, created, **kwargs):
    if created:
        UserStatistics.objects.create(user=instance)
    else:
        if not UserStatistics.objects.filter(user=instance).exists():
            UserStatistics.objects.create(user=instance)
