from django.contrib import admin

from catalog.models import Category, Item, Tag


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = [Item.name.field.name, Item.is_published.field.name]
    list_editable = [Item.is_published.field.name]
    list_display_links = [Item.name.field.name]
    filter_horizontal = [Item.tags.field.name]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = [Category.name.field.name]
    list_display_links = [Category.name.field.name]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = [Tag.name.field.name]
    list_display_links = [Tag.name.field.name]
