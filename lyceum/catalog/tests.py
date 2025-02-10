from http import HTTPStatus

from django.test import Client, TestCase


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


# я очень хочу избежать дублирования кода, но мои попытки оказались тщетными :(
class TestRegularEndpoint(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_number(self):
        response = self.__client.get("/catalog/re/1/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>1</body>",
            "Returned number is not correct",
        )

    def test_correct_number_with_many_chars(self):
        response = self.__client.get("/catalog/re/100/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>100</body>",
            "Returned number is not correct",
        )

    def test_incorrect_number(self):
        response = self.__client.get("/catalog/re/asd/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )

    def test_empty_param(self):
        response = self.__client.get("/catalog/re/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )

    def test_with_two_leading_nulls(self):
        response = self.__client.get("/catalog/re/001/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )

    def test_with_one_leading_null(self):
        response = self.__client.get("/catalog/re/01/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )

    def test_with_only_null(self):
        response = self.__client.get("/catalog/re/0/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )


class TestConverterEndpoint(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_correct_number(self):
        response = self.__client.get("/catalog/converter/1/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertEqual(
            response.content.decode(),
            "<body>1</body>",
            "Returned number is not correct",
        )

    def test_incorrect_number(self):
        response = self.__client.get("/catalog/converter/asd/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )

    def test_empty_param(self):
        response = self.__client.get("/catalog/converter/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )

    def test_with_two_leading_nulls(self):
        response = self.__client.get("/catalog/converter/001/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )

    def test_with_one_leading_null(self):
        response = self.__client.get("/catalog/converter/01/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )

    def test_with_only_null(self):
        response = self.__client.get("/catalog/converter/0/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )
