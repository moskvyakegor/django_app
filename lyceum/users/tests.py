from datetime import datetime
from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

from users.models import User


__all__ = ("RegistrationTests", "ActivateTests")


class RegistrationTests(TestCase):
    def setUp(self):
        resp = self.client.get(reverse("users:signup"))
        self.csrf_token = str(resp.context["csrf_token"])

    def test_success_signup(self):
        data = {
            "csrfmiddlewaretoken": self.csrf_token,
            "username": "test",
            "password_1": "test123456",
            "password_2": "test123456",
        }
        response = self.client.post(reverse("users:signup"), data)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_different_passwords(self):
        data = {
            "csrfmiddlewaretoken": self.csrf_token,
            "username": "test12",
            "password_1": "tes1234t",
            "password_2": "test11234",
        }
        response = self.client.post(reverse("users:signup"), data)
        self.assertTrue(response.context["errors"] is not None)

    def test_signup_with_taken_username(self):
        User.objects.create_user(username="test", password="test123456")

        data = {
            "csrfmiddlewaretoken": self.csrf_token,
            "username": "test",
            "password_1": "test123456",
            "password_2": "test123456",
        }
        response = self.client.post(reverse("users:signup"), data)
        self.assertTrue(response.context["errors"] is not None)

    def test_signup_with_empty_username(self):
        data = {
            "csrfmiddlewaretoken": self.csrf_token,
            "username": "",
            "password_1": "test123456",
            "password_2": "test123456",
        }
        response = self.client.post(reverse("users:signup"), data)
        self.assertTrue(response.context["errors"] is not None)

    def test_signup_with_empty_password(self):
        data = {
            "csrfmiddlewaretoken": self.csrf_token,
            "username": "test",
            "password_1": "",
            "password_2": "",
        }
        response = self.client.post(reverse("users:signup"), data)
        self.assertTrue(response.context["errors"] is not None)


class ActivateTests(TestCase):
    def test_success_activate(self):
        user = User.objects.create_user(username="test", password="test123")

        response = self.client.get(
            reverse("homepage:activate", args=[user.username]),
        )
        self.assertTemplateUsed(
            response,
            "users/activations/success.html",
        )

    def test_expired_activation(self):
        user = User.objects.create(username="test1", password="test1234")
        user.is_active = False
        user.date_joined = datetime(2021, 1, 1, tzinfo=user.date_joined.tzinfo)
        user.save()

        response = self.client.get(
            reverse("homepage:activate", args=[user.username]),
        )
        self.assertTemplateUsed(
            response,
            "users/activations/fail.html",
        )

    def test_unknown_user_activate(self):
        response = self.client.get(
            reverse("homepage:activate", args=["unknown"]),
        )
        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


class ProfileTests(TestCase):
    fixtures = ["users.json"]

    def test_editing_coffee_count(self):
        user = User.objects.get(pk=1)
        self.client.force_login(user)

        response = self.client.post(
            reverse("users:profile"),
            {"coffee_count": 10},
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)

        user.refresh_from_db()
        self.assertNotEqual(user.profile.coffee_count, 10)
