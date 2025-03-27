from django.db.models.signals import post_save
from django.dispatch import receiver

from catalog.models import Item
from site_statistics.models import ItemStatistics


__all__ = []


@receiver(post_save, sender=Item)
def create_item_statistics(sender, instance, created, **kwargs):
    if created:
        ItemStatistics.objects.create(item=instance)
    else:
        if not ItemStatistics.objects.filter(item=instance).exists():
            ItemStatistics.objects.create(item=instance)
