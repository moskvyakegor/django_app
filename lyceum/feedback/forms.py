from django.forms import ModelForm

from feedback.models import Feedback


class FeedbackForm(ModelForm):
    class Meta:
        model = Feedback
        fields = [
            Feedback.name.field.name,
            Feedback.mail.field.name,
            Feedback.text.field.name,
        ]

        labels = {
            Feedback.name.field.name: "Имя",
            Feedback.mail.field.name: "Почта",
            Feedback.text.field.name: "Сообщение",
        }
