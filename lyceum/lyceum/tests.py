from http import HTTPStatus

from django.test import Client, TestCase
from django.test import override_settings

from lyceum.middleware import ReverseMiddleware
from users.models import User


__all__ = ("TestCoffeeReverse",)


class TestCoffeeReverse(TestCase):
    fixtures = ["users.json"]

    def setUp(self):
        self.__client = Client()
        self.__client.force_login(user=User.objects.get(pk=1))
        ReverseMiddleware.count = 0

    @override_settings(ALLOW_REVERSE=True)
    def test_enabled_middleware(self):
        for i in range(101):
            response = self.__client.get("/coffee/")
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
        for i in range(101):
            response = self.__client.get("/coffee/")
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
