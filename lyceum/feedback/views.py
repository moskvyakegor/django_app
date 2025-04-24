from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views.generic import FormView

from feedback.forms import FeedbackForm


__all__ = ()


class FeedbackView(FormView):
    form_class = FeedbackForm
    template_name = "feedback/feedback.html"
    context_object_name = "form"
    success_url = reverse_lazy("feedback:feedback")

    def form_valid(self, form):
        messages.success(self.request, _("Спасибо!"))
        send_mail(
            "Feedback",
            form.cleaned_data["text"],
            settings.SENDER_MAIL,
            [form.cleaned_data["mail"]],
            fail_silently=False,
        )
        form.save()
        return super().form_valid(form)
