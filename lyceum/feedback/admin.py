from django.contrib import admin

from feedback.models import Feedback, StatusLog


__all__ = ("FeedbackAdmin",)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        Feedback.name.field.name,
        Feedback.mail.field.name,
        Feedback.text.field.name,
    )
    search_fields = (
        Feedback.name.field.name,
        Feedback.mail.field.name,
        Feedback.text.field.name,
    )
    readonly_fields = (
        Feedback.name.field.name,
        Feedback.mail.field.name,
        Feedback.text.field.name,
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def save_model(self, request, obj, form, change):
        feedback = Feedback.objects.get(id=obj.id)
        feedback.create_status_log(obj, request.user)
        return super().save_model(request, obj, form, change)


@admin.register(StatusLog)
class FeedbackStatusLogAdmin(admin.ModelAdmin):
    list_display = (
        StatusLog.feedback.field.name,
        StatusLog.from_status.field.name,
        StatusLog.to_status.field.name,
        StatusLog.user.field.name,
        StatusLog.timestamp.field.name,
    )
    ordering = (f"-{StatusLog.timestamp.field.name}",)

    def has_change_permission(self, request, obj=None):
        return False
