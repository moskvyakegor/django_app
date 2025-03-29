from django.test import TestCase
from django.urls import reverse

from feedback.forms import FeedbackForm
from feedback.models import Feedback


__all__ = ("FeedbackTests",)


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
            follow=True,
        )

        self.assertRedirects(response, reverse("feedback:feedback"))
        self.assertContains(response, "success")

        feedbacks_cnt = Feedback.objects.count()
        self.assertEqual(
            feedbacks_cnt,
            1,
            f"Expected 1 feedback, got {feedbacks_cnt}",
        )

    def test_submitting_invalid_mail(self):
        response = self.client.get(reverse("feedback:feedback"))
        csrf_token = str(response.context["csrf_token"])

        response = self.client.post(
            reverse("feedback:feedback"),
            {
                "name": "Danila Eremin",
                "mail": "goida",
                "text": "Превосходно! Роскошно!",
                "csrfmiddlewaretoken": csrf_token,
            },
        )
        self.assertTrue(response.context["form"].has_error("mail"))

    def test_long_name(self):
        response = self.client.get(reverse("feedback:feedback"))
        csrf_token = str(response.context["csrf_token"])

        response = self.client.post(
            reverse("feedback:feedback"),
            {
                "name": "Danila Eremin" * 100,
                "mail": "goida@timka.space",
                "text": "Превосходно! Роскошно!",
                "csrfmiddlewaretoken": csrf_token,
            },
            follow=True,
        )

        self.assertTrue(
            response.context["form"].has_error("name"),
            "Form has been submitted successfully",
        )

    def test_form_help_texts(self):
        response = self.client.get(reverse("feedback:feedback"))

        self.assertIn(
            "form",
            response.context,
            "Form has not passed into response context",
        )

        form = FeedbackForm(None)

        self.assertEqual(
            form.fields.get("name").help_text,
            response.context["form"].fields.get("name").help_text,
            "Help texts in response context and initial "
            "form are different (name)",
        )
        self.assertEqual(
            form.fields.get("text").help_text,
            response.context["form"].fields.get("text").help_text,
            "Help texts in response context and initial "
            "form are different (text)",
        )
        self.assertEqual(
            form.fields.get("mail").help_text,
            response.context["form"].fields.get("mail").help_text,
            "Help texts in response context and initial "
            "form are different (mail)",
        )
