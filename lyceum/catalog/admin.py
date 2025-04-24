from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from catalog.models import Category, Item, ItemImage, MainImage, Tag
from statistiks.models import ItemStatistics


__all__ = ("CategoryAdmin", "ItemAdmin", "TagAdmin")


class ItemImageAdmin(admin.TabularInline):
    model = ItemImage
    extra = 0


class StatisticsInline(admin.TabularInline):
    model = ItemStatistics
    extra = 1
    can_delete = False
    readonly_fields = (
        ItemStatistics.rates_count.fget,
        ItemStatistics.avg_rate.fget,
        ItemStatistics.last_best_rate_user.fget,
        ItemStatistics.last_worst_rate_user.fget,
    )


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        Item.name.field.name,
        Item.is_published.field.name,
        "image_tag",
    )
    list_editable = (Item.is_published.field.name,)
    list_display_links = (Item.name.field.name,)
    filter_horizontal = (Item.tags.field.name, Item.images.field.name)
    inlines = (
        ItemImageAdmin,
        StatisticsInline,
    )
    readonly_fields = (
        Item.created_at.field.name,
        Item.updated_at.field.name,
    )

    def image_tag(self, obj):
        if obj.main_image:
            return obj.main_image.image_tmb()

        return _("Нет изображения")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (Category.name.field.name,)
    list_display_links = (Category.name.field.name,)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (Tag.name.field.name,)
    list_display_links = (Tag.name.field.name,)


admin.site.register(MainImage)
