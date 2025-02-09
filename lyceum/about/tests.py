from django.test import Client, TestCase


class TestAbout(TestCase):
    def test_correct_request(self):
        client = Client()
        response = client.get("/about/")
        self.assertEqual(response.status_code, 200, "Status code is not 200")
        self.assertEqual(
            response.content.decode(),
            "<body>О проекте</body>",
            "Content in about page is not correct"
        )
