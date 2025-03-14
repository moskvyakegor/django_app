from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

from feedback.forms import FeedbackForm


__all__ = ["FeedbackTests"]


class FeedbackTests(TestCase):
    def test_feedback_get_page(self):
        response = self.client.get(reverse("feedback:feedback"))

        self.assertIn(
            "form",
            response.context,
            "Form has not passed into response context",
        )

        form = FeedbackForm(None)

        self.assertEqual(
            form.fields.get("name").label,
            response.context["form"].fields.get("name").label,
            "Labels in response context and initial form are different (name)",
        )
        self.assertEqual(
            form.fields.get("text").label,
            response.context["form"].fields.get("text").label,
            "Labels in response context and initial form are different (text)",
        )
        self.assertEqual(
            form.fields.get("mail").label,
            response.context["form"].fields.get("mail").label,
            "Labels in response context and initial form are different (mail)",
        )

    def test_submitting_form(self):
        response = self.client.get(reverse("feedback:feedback"))
        csrf_token = str(response.context["csrf_token"])

        response = self.client.post(
            reverse("feedback:feedback"),
            {
                "name": "Danila Eremin",
                "mail": "goida@timka.space",
                "text": "Превосходно! Роскошно!",
                "csrfmiddlewaretoken": csrf_token,
            },
        )

        self.assertEqual(
            HTTPStatus.OK,
            response.status_code,
            "Status code is not 200",
        )
        self.assertContains(
            response,
            text="success",
        )
        self.assertTemplateUsed(
            response,
            "feedback/feedback.html",
            "Feedback template not used...",
        )
