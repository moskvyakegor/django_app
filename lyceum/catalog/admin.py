from django.contrib import admin
from django.utils.html import format_html

from catalog.models import Category, Item, ItemImage, Tag, MainImage


__all__ = ["CategoryAdmin", "ItemAdmin", "TagAdmin"]


class ItemImageAdmin(admin.TabularInline):
    model = ItemImage
    extra = 0


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = [
        Item.name.field.name,
        Item.is_published.field.name,
        "image_tag",
    ]
    list_editable = [Item.is_published.field.name]
    list_display_links = [Item.name.field.name]
    filter_horizontal = [Item.tags.field.name, Item.images.field.name]
    inlines = [ItemImageAdmin]

    def image_tag(self, obj):
        return obj.main_image.image_tmb()


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = [Category.name.field.name]
    list_display_links = [Category.name.field.name]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = [Tag.name.field.name]
    list_display_links = [Tag.name.field.name]


admin.site.register(MainImage)
