from http import HTTPStatus

from django.test import Client, TestCase

from parameterized import parameterized


class TestCatalog(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_get_items(self):
        response = self.__client.get("/catalog/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>Список элементов</body>",
            "Text is incorrect",
        )

    def test_success_get_single_item(self):
        response = self.__client.get("/catalog/1/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>Подробно элемент</body>",
            "Text is incorrect",
        )

    def test_get_item_with_string_id(self):
        response = self.__client.get("/catalog/asd/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )


class TestRegularEndpoint(TestCase):
    def setUp(self):
        self.__client = Client()

    @parameterized.expand(
        [
            ("1"),
            ("100"),
            ("001"),
            ("01"),
        ],
    )
    def test_correct_number(self, number):
        response = self.__client.get(f"/catalog/re/{number}/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        if number.startswith("1"):
            self.assertEqual(
                response.content.decode(),
                f"<body>{number}</body>",
                "Returned number is not correct",
            )
        else:
            self.assertEqual(
                response.content.decode(),
                "<body>1</body>",
                "Returned number is not correct",
            )

    @parameterized.expand(
        [
            ("asd"),
            (""),
            ("0"),
        ],
    )
    def test_incorrect_number(self, number):
        response = self.__client.get(f"/catalog/re/{number}/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )


class TestConverterEndpoint(TestCase):
    def setUp(self):
        self.__client = Client()

    @parameterized.expand(
        [
            ("1"),
            ("100"),
            ("001"),
            ("01"),
        ],
    )
    def test_correct_number(self, number):
        response = self.__client.get(f"/catalog/converter/{number}/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        if number.startswith("1"):
            self.assertEqual(
                response.content.decode(),
                f"<body>{number}</body>",
                "Returned number is not correct",
            )
        else:
            self.assertEqual(
                response.content.decode(),
                "<body>1</body>",
                "Returned number is not correct",
            )

    @parameterized.expand(
        [
            ("asd"),
            (""),
            ("0"),
        ],
    )
    def test_incorrect_number(self, number):
        response = self.__client.get(f"/catalog/converter/{number}/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )
