from datetime import timedelta

from django.apps import apps
from django.db.models import F, Prefetch
from django.utils import timezone

from core.models import PublishedManager


__all__ = ("ItemManager",)


class ItemManager(PublishedManager):
    def published(self):
        tag = apps.get_model("catalog", "Tag")
        category = apps.get_model("catalog", "Category")
        item = apps.get_model("catalog", "Item")

        tag_queryset = tag.objects.filter(is_published=True).only(
            tag.name.field.name,
        )

        queryset = (
            self.get_queryset()
            .filter(
                is_published=True,
                category__is_published=True,
            )
            .select_related(
                item.category.field.name,
                item.main_image.field.name,
                "statistics",
            )
        )

        return (
            queryset.prefetch_related(
                Prefetch(item.tags.field.name, queryset=tag_queryset),
            )
            .order_by(
                f"{item.category.field.name}__{category.name.field.name}",
                item.name.field.name,
            )
            .only(
                item.id.field.name,
                item.name.field.name,
                item.text.field.name,
                item.main_image.field.name,
                item.category.field.name,
                f"{item.category.field.name}__{category.name.field.name}",
                f"{item.tags.field.name}__{tag.name.field.name}",
                "statistics",
            )
        )

    def on_main(self):
        item = apps.get_model("catalog", "Item")

        return (
            self.published()
            .filter(
                is_on_main=True,
            )
            .order_by(
                item.name.field.name,
            )
        )

    def new(self):
        return (
            self.published()
            .filter(created_at__gte=timezone.now() - timedelta(days=7))
            .order_by("?")[:5]
        )

    def friday(self):
        item = apps.get_model("catalog", "Item")

        return (
            self.published()
            .filter(updated_at__week_day=6)
            .order_by(f"-{item.created_at.field.name}")[:5]
        )

    def unverified(self):
        item = apps.get_model("catalog", "Item")

        return self.published().filter(
            created_at=F(item.created_at.field.name),
        )

    def item_detail(self):
        item = apps.get_model("catalog", "Item")
        itemimage = apps.get_model("catalog", "ItemImage")

        return self.published().prefetch_related(
            Prefetch(
                item.images.field.related_query_name(),
                queryset=itemimage.objects.only(
                    itemimage.image.field.name,
                    itemimage.item.field.name,
                ),
            ),
        )

    def rated_by_user(self, user_id):
        item = apps.get_model("catalog", "Item")
        userrate = apps.get_model("rating", "UserRate")

        return (
            item.objects.published()
            .filter(
                rates__user_id=user_id,
            )
            .annotate(
                user_rate=F(f"rates__{userrate.rate.field.name}"),
            )
            .order_by("-user_rate")
        )
