from django.contrib import admin, auth

from users.models import Profile


__all__ = ("ProfileInline", "UserAdmin")


class ProfileInline(admin.TabularInline):
    model = Profile
    extra = 1
    can_delete = False


class UserAdmin(admin.ModelAdmin):
    inlines = (ProfileInline,)

    readonly_fields = ("date_joined", "last_login")


admin.site.unregister(auth.models.User)
admin.site.register(auth.models.User, UserAdmin)
