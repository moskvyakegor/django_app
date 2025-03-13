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
        self.assertEqual(
            len(response.context["items"]),
            2,
            "Count of elements on catalog page is not 2",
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
