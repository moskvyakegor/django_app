from django.contrib import admin

from rating.models import UserRate


__all__ = ("UserRateAdmin",)


@admin.register(UserRate)
class UserRateAdmin(admin.ModelAdmin):
    list_display = (
        UserRate.id.field.name,
        UserRate.item.field.name,
        UserRate.user.field.name,
        UserRate.rate.field.name,
    )
    search_fields = (
        UserRate.item.field.name,
        UserRate.user.field.name,
    )
    list_filter = (UserRate.rate.field.name,)
    ordering = (UserRate.id.field.name,)
