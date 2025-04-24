from django.test import TestCase
from django.urls import reverse

from catalog.models import Item
from rating.models import UserRate
from users.models import User


__all__ = ()


class RatingTests(TestCase):
    fixtures = ["data.json", "users.json"]

    def setUp(self):
        user = User.objects.get(pk=1)
        self.client.force_login(user)

        resp = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.csrf_token = str(resp.context["csrf_token"])

    def test_success_rating(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": 5, "csrfmiddlewaretoken": self.csrf_token},
            follow=True,
        )
        self.assertIn(
            "success",
            response.content.decode(),
            "Response should contain success key",
        )

    def test_negative_number(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": -1, "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_big_number(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": 6, "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_not_integer(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": "a", "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_form_if_not_authentificated(self):
        self.client.logout()
        response = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.assertIsNone(
            response.context["form"],
            "Rating form should null in context",
        )

    def test_form_if_authentificated(self):
        response = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.assertIn(
            "form",
            response.context,
            "Rating form should be in context",
        )

    def test_feedback_deletion(self):
        rate = UserRate.objects.create(
            user=User.objects.get(pk=1),
            item=Item.objects.get(pk=1),
            rate=5,
        )
        self.client.post(
            reverse("catalog:delete-rate", args=[rate.item.pk]),
        )
        self.assertFalse(
            UserRate.objects.filter(pk=rate.pk).exists(),
            "Rate should be deleted",
        )
