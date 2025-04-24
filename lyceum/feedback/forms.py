from django.forms import EmailInput, ModelForm, Textarea, TextInput
from django.utils.translation import gettext_lazy as _

from feedback.models import Feedback


__all__ = ()


class FeedbackForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super(FeedbackForm, self).__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

        self.fields[Feedback.name.field.name].required = False

    class Meta:
        model = Feedback
        exclude = (
            Feedback.id.field.name,
            Feedback.status.field.name,
        )

        labels = {
            Feedback.name.field.name: _("Имя"),
            Feedback.mail.field.name: _("Почта"),
            Feedback.text.field.name: _("Сообщение"),
        }

        widgets = {
            Feedback.name.field.name: TextInput(
                attrs={"placeholder": _("Ваше имя"), "required": False},
            ),
            Feedback.mail.field.name: EmailInput(
                attrs={"placeholder": _("Ваша почта")},
            ),
            Feedback.text.field.name: Textarea(
                attrs={"placeholder": _("Ваше сообщение")},
            ),
        }
