from http import HTTPStatus

from django.test import Client, TestCase


class TestHomepage(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get("")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>Главная</body>",
            "Content in about page is not correct",
        )


class TestCoffee(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get("/coffee/")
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
