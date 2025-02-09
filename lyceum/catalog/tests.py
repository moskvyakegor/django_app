from django.test import Client, TestCase


class TestCatalog(TestCase):
    def setUp(self):
        self.__client = Client()

    def test_get_items(self):
        response = self.__client.get("/catalog/")
        self.assertEqual(
            response.status_code,
            200,
            "Status code is not 200"
        )
        self.assertEqual(
            response.content.decode(),
            "<body>Список элементов</body>",
            "Text is incorrect"
        )

    def test_success_get_single_item(self):
        response = self.__client.get("/catalog/1")
        self.assertEqual(
            response.status_code,
            200,
            "Status code is not 200"
        )
        self.assertEqual(
            response.content.decode(),
            "<body>Подробно элемент</body>",
            "Text is incorrect"
        )

    def test_get_item_with_string_id(self):
        response = self.__client.get("/catalog/asd")
        self.assertEqual(
            response.status_code,
            404,
            "Status code is not 404"
        )
