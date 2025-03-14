from django.shortcuts import render

from feedback.forms import FeedbackForm


__all__ = []


def feedback(request):
    form = FeedbackForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
    return render(request, "feedback/feedback.html", context={"form": form})
