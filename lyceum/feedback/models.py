from django.contrib.auth.models import User
from django.db.models import (
    CASCADE,
    CharField,
    DateTimeField,
    EmailField,
    ForeignKey,
    Model,
    TextChoices,
    TextField,
)
from django.utils.translation import gettext_lazy as _


__all__ = ("Feedback", "StatusLog")


class FeedbackStatus(TextChoices):
    received = "received", _("получено")
    processing = "processing", _("в обработке")
    done = "done", _("ответ дан")


class Feedback(Model):
    name = CharField(
        verbose_name=_("имя пользователя"),
        null=True,
        max_length=150,
    )
    text = TextField(
        verbose_name=_("текст сообщения"),
    )
    created_on = DateTimeField(
        auto_now=True,
        verbose_name=_("дата создания"),
    )
    mail = EmailField(
        verbose_name=_("почта пользователя"),
    )
    status = CharField(
        verbose_name=_("статус"),
        null=False,
        default=FeedbackStatus.received,
        choices=FeedbackStatus.choices,
        max_length=20,
    )

    def __str__(self):
        return self.name or self.mail

    def create_status_log(self, new_object, user):
        StatusLog.objects.create(
            user=user,
            from_status=self.status,
            to_status=new_object.status,
            feedback=new_object,
        )

    class Meta:
        verbose_name = _("фидбек")
        verbose_name_plural = _("фидбеки")


class StatusLog(Model):
    user = ForeignKey(
        User,
        on_delete=CASCADE,
        verbose_name=_("кто изменил статус"),
    )
    timestamp = DateTimeField(
        auto_now=True,
        verbose_name=_("время изменения"),
    )
    from_status = CharField(
        max_length=20,
        choices=FeedbackStatus.choices,
        db_column="from",
        verbose_name=_("статус до"),
    )
    to_status = CharField(
        max_length=20,
        choices=FeedbackStatus.choices,
        db_column="to",
        verbose_name=_("статус после"),
    )
    feedback = ForeignKey(
        Feedback,
        on_delete=CASCADE,
        verbose_name=_("фидбек"),
        related_name="status_logs",
        null=True,
    )

    def __str__(self):
        return f"{self.user.username} {self.from_status} -> {self.to_status}"

    class Meta:
        verbose_name = _("лог статусов")
        verbose_name_plural = _("логи статусов")
