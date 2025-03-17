from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackForm


__all__ = []


def feedback(request):
    form = FeedbackForm(request.POST or None)
    success = False
    if request.method == "POST":
        if form.is_valid():
            messages.add_message(request, messages.SUCCESS, "Спасибо!")
            send_mail(
                "Feedback",
                form.cleaned_data["text"],
                settings.SENDER_MAIL,
                [form.cleaned_data["mail"]],
                fail_silently=False,
            )
        else:
            messages.add_message(request, messages.ERROR, form.errors)

        return redirect("feedback:feedback")

    return render(
        request,
        "feedback/feedback.html",
        context={"form": form, "success": success},
    )
