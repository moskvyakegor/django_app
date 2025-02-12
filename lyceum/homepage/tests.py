from http import HTTPStatus
from threading import Thread

from django.test import Client, TestCase
from django.test import override_settings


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


class TestCoffeeReverse(TestCase):
    def setUp(self):
        self.__client = Client()

    def run_test_in_thread(self, test_method):
        for i in range(1, 10):
            thread = Thread(target=test_method)
            thread.start()
        thread.join()

    def test_default_state_middleware(self):
        client = Client()
        for i in range(1, 99):
            response = client.get("/coffee/")
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            if i % 10 == 0:
                self.assertEqual(
                    first=response.content.decode(),
                    second="Я кинйач",
                    msg="Content on 10th request is not reversed",
                )
            else:
                self.assertEqual(
                    response.content.decode(),
                    "Я чайник",
                    "Content on non-10th request maybe reversed",
                )

    def test_default_state_middleware_multithreaded(self):
        self.run_test_in_thread(self.test_default_state_middleware)

    @override_settings(ALLOW_REVERSE=True)
    def test_enabled_middleware(self):
        for i in range(1, 99):
            response = self.__client.get("/coffee/")
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            if i % 10 == 0:
                self.assertEqual(
                    first=response.content.decode(),
                    second="Я кинйач",
                    msg="Content on 10th request is not reversed",
                )
            else:
                self.assertEqual(
                    response.content.decode(),
                    "Я чайник",
                    "Content on non-10th request maybe reversed",
                )

    @override_settings(ALLOW_REVERSE=False)
    def test_disabled_middleware(self):
        for i in range(1, 99):
            response = self.__client.get("/coffee/")
            self.assertEqual(
                first=response.status_code,
                second=HTTPStatus.IM_A_TEAPOT,
                msg="Status code is not 418",
            )
            self.assertEqual(
                first=response.content.decode(),
                second="Я чайник",
                msg="Content on non-10th request maybe reversed",
            )
