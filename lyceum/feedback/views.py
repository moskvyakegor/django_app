from django.shortcuts import render

from feedback.models import Feedback
from feedback.forms import FeedbackForm


def feedback(request):
    form = FeedbackForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
    return render(request, "feedback/feedback.html", context={"form": form})
