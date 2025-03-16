from http import HTTPStatus

from django.test import Client, TestCase
from django.test import override_settings
from django.urls import reverse


__all__ = ["TestHomepage", "TestCoffee"]


class TestHomepage(TestCase):
    fixtures = ["data.json"]

    def setUp(self):
        self.__client = Client()

    @override_settings(ALLOW_REVERSE=False)
    def test_correct_request(self):
        response = self.__client.get(reverse("homepage:index"))
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertTemplateUsed(response, "homepage/main.html")
        self.assertIn("items", response.context)
        items = response.context["items"]
        self.assertEqual(
            first=len(items),
            second=2,
            msg=f"Expected 2 items in context, " f"got {len(items)}",
        )


class TestCoffee(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get(reverse("homepage:coffee"))
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.IM_A_TEAPOT,
            msg="Status code is not 418",
        )
        self.assertEqual(
            response.content.decode(),
            "Я чайник",
            "Content in about page is not correct",
        )


class TestEcho(TestCase):
    def get_csrf_token(self):
        response = self.client.get(reverse("homepage:echo"))
        return response.context["csrf_token"]

    def test_correct_form(self):
        csrf_token = self.get_csrf_token()
        response = self.client.post(
            reverse("homepage:submit_echo"),
            data={"text": "Hello, world!", "csrfmiddlewaretoken": csrf_token},
        )
        self.assertEqual(
            response.status_code,
            HTTPStatus.OK,
            "Status code is not 200",
        )

    def test_get_request_to_submit(self):
        csrf_token = self.get_csrf_token()
        response = self.client.get(
            reverse("homepage:submit_echo"),
            data={"text": "Hello, world!", "csrfmiddlewaretoken": csrf_token},
        )
        self.assertEqual(
            response.status_code,
            HTTPStatus.METHOD_NOT_ALLOWED,
            "Status code is not 405",
        )

    def test_empty_form(self):
        csrf_token = self.get_csrf_token()
        response = self.client.post(
            reverse("homepage:submit_echo"),
            data={"csrfmiddlewaretoken": csrf_token},
        )
        self.assertEqual(
            response.status_code,
            HTTPStatus.BAD_REQUEST,
            "Status code is not 400",
        )
