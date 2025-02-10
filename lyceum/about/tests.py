from http import HTTPStatus

from django.test import Client, TestCase


class TestAbout(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_request(self):
        response = self.__client.get("/about/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>О проекте</body>",
            "Content in about page is not correct",
        )
