from http import HTTPStatus

from django.test import Client, TestCase
from django.test import override_settings
from django.urls import reverse

from lyceum.middleware import ReverseMiddleware


class TestHomepage(TestCase):
    def setUp(self):
        self.__client = Client()

    @override_settings(ALLOW_REVERSE=False)
    def test_correct_request(self):
        response = self.__client.get(reverse("homepage"))
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertIn(
            "Главная",
            response.content.decode(),
            "Content in about page is not correct",
        )


class TestCoffee(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get(reverse("coffee"))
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


class TestCoffeeReverse(TestCase):
    def setUp(self):
        self.__client = Client()
        ReverseMiddleware.COUNT = 0

    def test_default_state_middleware(self):
        client = Client()
        for i in range(101):
            response = client.get(reverse("coffee"))
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            if (i + 1) % 10 == 0:
                self.assertEqual(
                    first=response.content.decode(),
                    second="Я кинйач",
                    msg=f"Content on 10th request is not reversed: {i}",
                )
            else:
                self.assertEqual(
                    response.content.decode(),
                    "Я чайник",
                    f"Content on non-10th request maybe reversed: {i}",
                )

    @override_settings(ALLOW_REVERSE=True)
    def test_enabled_middleware(self):
        client = Client()
        for i in range(101):
            response = client.get(reverse("coffee"))
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            if (i + 1) % 10 == 0:
                self.assertEqual(
                    first=response.content.decode(),
                    second="Я кинйач",
                    msg=f"Content on 10th request is not reversed: {i}",
                )
            else:
                self.assertEqual(
                    response.content.decode(),
                    "Я чайник",
                    f"Content on non-10th request maybe reversed: {i}",
                )

    @override_settings(ALLOW_REVERSE=False)
    def test_disabled_middleware(self):
        client = Client()
        for i in range(101):
            response = client.get(reverse("coffee"))
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            self.assertEqual(
                first=response.content.decode(),
                second="Я чайник",
                msg=f"Content on non-10th request maybe reversed: {i}",
            )
