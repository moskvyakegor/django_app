from django.contrib import admin

from feedback.models import Feedback


__all__ = ["FeedbackAdmin"]


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ["name", "mail", "text"]
    search_fields = ["name", "mail", "text"]
    readonly_fields = ["name", "mail", "text"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
