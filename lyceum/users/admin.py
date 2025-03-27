from django.contrib import admin, auth

from site_statistics.models import UserStatistics
from users.models import Profile


__all__ = ("ProfileInline", "UserAdmin")


class ProfileInline(admin.TabularInline):
    model = Profile
    extra = 1
    can_delete = False


class StatisticsInline(admin.TabularInline):
    model = UserStatistics
    extra = 1
    can_delete = False
    readonly_fields = (
        UserStatistics.rates_count.fget,
        UserStatistics.avg_rate.fget,
        UserStatistics.last_best_rate_item.fget,
        UserStatistics.last_worst_rate_item.fget,
    )


class UserAdmin(admin.ModelAdmin):
    inlines = (
        ProfileInline,
        StatisticsInline,
    )

    readonly_fields = ("date_joined", "last_login")


admin.site.unregister(auth.models.User)
admin.site.register(auth.models.User, UserAdmin)
