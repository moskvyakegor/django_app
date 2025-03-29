from datetime import datetime, timedelta
from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone as tz

from users.models import Profile, User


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


class BirthdayUsersContextProcessorTest(TestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(
            username="user1",
            email="user1@example.com",
            password="password123",
            is_active=True,
        )
        profile1 = Profile.objects.get(user=self.user1)
        profile1.birthday = tz.now().date()
        profile1.save()

        self.user2 = User.objects.create_user(
            username="user2",
            email="user2@example.com",
            password="password123",
            is_active=False,
        )
        profile2 = Profile.objects.get(user=self.user2)
        profile2.birthday = tz.now().date().replace(month=12, day=25)
        profile2.save()

        self.user1.profile.refresh_from_db()
        self.user2.profile.refresh_from_db()

    def test_birthday_users_context_processor(self):
        self.user1.profile.birthday += timedelta(self.user1.profile.timezone)
        self.user1.save()
        response = self.client.get(reverse("homepage:index"))
        self.assertIn("birthdays_today", response.context)
        self.assertEqual(
            response.context["birthdays_today"][0]["email"],
            self.user1.email,
        )

    def test_no_birthday_users(self):
        self.user1.profile.birthday = tz.now().date().replace(month=12, day=25)
        self.user1.profile.save()

        response = self.client.get(reverse("homepage:index"))
        self.assertIn("birthdays_today", response.context)
        self.assertEqual(len(response.context["birthdays_today"]), 0)

    def test_other_timezone(self):
        self.user1.profile.timezone = 12
        self.user1.profile.birthday += timedelta(self.user1.profile.timezone)
        self.user1.profile.save()
        response = self.client.get(reverse("homepage:index"))
        self.assertIn("birthdays_today", response.context)
        self.assertEqual(len(response.context["birthdays_today"]), 0)
