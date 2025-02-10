from http import HTTPStatus

from django.test import Client, TestCase


class TestHomepage(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get("")
        self.assertEqual(
            response.status_code, HTTPStatus.OK, "Status code is not 200"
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
            response.status_code, HTTPStatus.IM_A_TEAPOT, "Status code is not 418"
        )
        self.assertEqual(
            response.content.decode(),
            "Я чайник",
            "Content in about page is not correct",
        )
