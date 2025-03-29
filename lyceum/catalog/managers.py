__all__ = ()

from datetime import timedelta

from django.db.models import F, Prefetch
from django.utils import timezone

from core.models import PublishedManager


class ItemManager(PublishedManager):
    def published(self):
        from catalog.models import Category, Item, Tag

        tag_queryset = Tag.objects.filter(is_published=True).only(
            Tag.name.field.name,
        )

        queryset = (
            self.get_queryset()
            .filter(
                is_published=True,
                category__is_published=True,
            )
            .select_related(
                Item.category.field.name,
                Item.main_image.field.name,
                "statistics",
            )
        )

        return (
            queryset.prefetch_related(
                Prefetch(Item.tags.field.name, queryset=tag_queryset),
            )
            .order_by(
                f"{Item.category.field.name}__{Category.name.field.name}",
                Item.name.field.name,
            )
            .only(
                Item.id.field.name,
                Item.name.field.name,
                Item.text.field.name,
                Item.main_image.field.name,
                Item.category.field.name,
                f"{Item.category.field.name}__{Category.name.field.name}",
                f"{Item.tags.field.name}__{Tag.name.field.name}",
                "statistics",
            )
        )

    def on_main(self):
        from catalog.models import Item

        return (
            self.published()
            .filter(
                is_on_main=True,
            )
            .order_by(
                Item.name.field.name,
            )
        )

    def new(self):
        return (
            self.published()
            .filter(created_at__gte=timezone.now() - timedelta(days=7))
            .order_by("?")[:5]
        )

    def friday(self):
        from catalog.models import Item

        return (
            self.published()
            .filter(updated_at__week_day=6)
            .order_by(f"-{Item.created_at.field.name}")[:5]
        )

    def unverified(self):
        from catalog.models import Item

        return self.published().filter(
            created_at=F(Item.created_at.field.name),
        )

    def item_detail(self):
        from catalog.models import Item, ItemImage

        return self.published().prefetch_related(
            Prefetch(
                Item.images.field.related_query_name(),
                queryset=ItemImage.objects.only(
                    ItemImage.image.field.name,
                    ItemImage.item.field.name,
                ),
            ),
        )

    def rated_by_user(self, user_id):
        from catalog.models import Item
        from rating.models import UserRate

        return (
            Item.objects.published()
            .filter(
                rates__user_id=user_id,
            )
            .annotate(
                user_rate=F(f"rates__{UserRate.rate.field.name}"),
            )
            .order_by("-user_rate")
        )
