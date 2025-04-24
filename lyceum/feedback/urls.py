from django.urls import path

from feedback.views import FeedbackView


__all__ = ()


app_name = "feedback"

urlpatterns = [
    path(
        "",
        FeedbackView.as_view(),
        name="feedback",
    ),
]
