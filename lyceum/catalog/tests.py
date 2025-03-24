from http import HTTPStatus
from uuid import uuid4

from django.core.exceptions import ValidationError
from django.test import Client, TestCase
from django.test import override_settings
from django.urls import reverse
from django.urls.exceptions import NoReverseMatch
from django.utils import timezone
from parameterized import parameterized

from catalog.models import Category, Item


__all__ = [
    "TestCatalog",
    "TestRegularEndpoint",
    "TestConverterEndpoint",
    "TestCatalogModel",
]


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
    @override_settings(ALLOW_REVERSE=False)
    def test_correct_number(self, number):
        response = self.__client.get(
            reverse("catalog:re-number", args=[number]),
        )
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
        with self.assertRaises(NoReverseMatch):
            self.__client.get(reverse("catalog:re-number", args=[number]))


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
    @override_settings(ALLOW_REVERSE=False)
    def test_correct_number(self, number):
        response = self.__client.get(
            reverse("catalog:converter-number", args=[number]),
        )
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
    @override_settings(ALLOW_REVERSE=False)
    def test_incorrect_number(self, number):
        with self.assertRaises(NoReverseMatch):
            self.__client.get(
                reverse("catalog:converter-number", args=[number]),
            )
