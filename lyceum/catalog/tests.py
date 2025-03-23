from http import HTTPStatus
from uuid import uuid4

from django.core.exceptions import ValidationError
from django.db import connection
from django.test import Client, TestCase
from django.test import override_settings
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from django.urls.exceptions import NoReverseMatch
from parameterized import parameterized

from catalog.models import Category, Item


__all__ = [
    "TestCatalog",
    "TestRegularEndpoint",
    "TestConverterEndpoint",
    "TestCatalogModel",
]


class TestCatalog(TestCase):
    fixtures = ["data.json"]

    def setUp(self):
        self.__client = Client()

    @override_settings(ALLOW_REVERSE=False)
    def test_get_items(self):
        response = self.__client.get(reverse("catalog:list-items"))
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertTemplateUsed(response, "catalog/item_list.html")

        self.assertIn("items", response.context)
        items = response.context["items"]
        expected_count = Item.objects.filter(is_published=True).count()
        self.assertEqual(
            first=len(items),
            second=expected_count,
            msg=f"Expected {expected_count} items in context, "
            f"got {len(items)}",
        )

    def test_items_count_in_context(self):
        response = self.__client.get(reverse("catalog:list-items"))
        self.assertEqual(len(response.context["items"]), 5)

    def test_items_type_in_context(self):
        response = self.__client.get(reverse("catalog:list-items"))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertIn("items", response.context)
        items = response.context["items"]
        for item in items:
            self.assertIsInstance(
                item,
                Item,
                "Item is not instance of Item",
            )

    def test_that_is_published_field_is_not_appear(self):
        response = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.assertFalse(
            Item.is_published.field.name
            in response.context["item"].__dict__.keys(),
            "State has is_published field",
        )

    @override_settings(ALLOW_REVERSE=False)
    def test_success_get_single_item(self):
        response = self.__client.get(reverse("catalog:item-detail", args=[1]))
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.OK,
            msg="Status code is not 200",
        )
        self.assertTemplateUsed(response, "catalog/item_detail.html")
        self.assertIn("item", response.context)
        item = response.context["item"]
        self.assertIsInstance(item, Item)
        self.assertNotIn("is_published", response.context)

    def test_get_item_with_string_id(self):
        response = self.__client.get("/catalog/asd/")
        self.assertEqual(
            first=response.status_code,
            second=HTTPStatus.NOT_FOUND,
            msg="Status code is not 404",
        )

    def test_prefetched_objects_reduce_queries(self):
        with CaptureQueriesContext(connection) as ctx_no_prefetch:
            items = Item.objects.all()
            for item in items:
                category_name = item.category.name
                self.assertIsNotNone(category_name)

        with CaptureQueriesContext(connection) as ctx_prefetch:
            items = Item.objects.select_related("category").all()
            for item in items:
                category_name = item.category.name
                self.assertIsNotNone(category_name)

        self.assertLess(
            len(ctx_prefetch.captured_queries),
            len(ctx_no_prefetch.captured_queries),
            "Prefetching did not reduce the number of database queries",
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


class TestCatalogModel(TestCase):
    fixtures = ["data.json"]

    @parameterized.expand(
        [
            ("123",),
            ("пктмгшуктеуроскошноhcnrcyt",),
            ("превосходноуермтукнтмегткмнтеогтнлмтке",),
            ("р@скошно",),
            ("rtvumervuter8tl",),
            ("роскошнопревосходно",),
            ("роскошный;;;гсцьшлуцс",),
            ("превосходн",),
            ("превосходнo",),
            ("hcturetnlvlyn",),
            ("превосходнооооо",),
            ("роскооошно",),
            ("роскошный",),
            (" ",),
            ("ро с кошный",),
            (""),
            ("тесттесттест",),
            ("превосходный",),
            ("превосходный,роскошный",),
            ("роскошное",),
            ("роскош`но",),
            ("qwerty_превосходно",),
            ("роскошно_qwerty",),
        ],
    )
    def test_invalid_text(self, text):
        with self.assertRaises(ValidationError):
            item = Item.objects.get(pk=2)
            item.text = text
            item.full_clean()
            item.save()

    @parameterized.expand(
        [
            ("превосходно!",),
            ("^^^^роскошно!",),
            ("роскошно превосходно",),
            ("!!роскошно :)прекрасно",),
            ("роскошно!",),
            ("!превосходно!",),
            ("превосходно",),
            ("роскошно превосходно",),
            ("роскошно пупупупуп",),
            ("превосходно, роскошно!",),
            ("роскошно`",),
            ("очень прекрасно и роскошно",),
        ],
    )
    def test_correct_text(self, text):
        item = Item.objects.get(pk=2)
        item.text = text
        item.full_clean()
        item.save()

    @parameterized.expand(
        [
            (-1111,),
            (0,),
            (100000000,),
        ],
    )
    def test_invalid_category_weight(self, value):
        with self.assertRaises(ValidationError):
            category = Category.objects.get(pk=2)
            category.weight = int(value)
            category.full_clean()
            category.save()

    @parameterized.expand(
        [
            ("тесрьм!!",),
            ("тест-...",),
            ("gnrcyerk!@#$",),
        ],
    )
    def test_invalid_category_slug(self, text):
        with self.assertRaises(ValidationError):
            category = Category.objects.get(pk=2)
            category.slug = text
            category.full_clean()
            category.save()

    @parameterized.expand(
        [
            ("test",),
            ("tes-tsrsrf",),
            ("test1-test3",),
        ],
    )
    def test_invalid_tag_slug(self, text):
        category = Category.objects.get(pk=2)
        category.slug = text
        category.full_clean()
        category.save()

    @parameterized.expand(
        [
            "cocиски",
            "соcИски",
            "СоСиСкИ",
            "сосиски!",
            "сосисkи",
            "со сис ки",
        ],
    )
    def test_duplicated_name(self, name):
        orig_category = Category.objects.get(pk=1)
        orig_category.name = "сосиски"
        orig_category.save()

        with self.assertRaises(ValidationError):
            Category.objects.create(
                name=name,
                is_published=True,
                slug=str(uuid4()),
                weight=100,
            )

    @parameterized.expand(["Boва", "Вова", "Вoвa", "вова"])
    def test_duplicated_name_second(self, name):
        orig_category = Category.objects.get(pk=2)
        orig_category.name = "Вова"
        orig_category.save()

        with self.assertRaises(ValidationError):
            Category.objects.create(
                name=name,
                is_published=True,
                slug=str(uuid4()),
                weight=100,
            )
