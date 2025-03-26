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
from rating.models import UserRate
from users.models import User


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

    def test_is_published_not_in_item_detail(self):
        response = self.__client.get(reverse("catalog:item-detail", args=[1]))
        item = response.context["item"]
        self.assertNotIn(
            "is_published",
            item.__dict__,
            "is_published field should not be accessible in the item object",
        )

    def test_images_are_loaded_in_item_detail(self):
        response = self.__client.get(reverse("catalog:item-detail", args=[1]))
        item = response.context["item"]
        self.assertIn(
            "images",
            item.__dict__["_prefetched_objects_cache"],
            "Images should be loaded with the item",
        )

    def test_tags_are_loaded_in_item_detail(self):
        response = self.__client.get(reverse("catalog:item-detail", args=[1]))
        item = response.context["item"]
        self.assertIn(
            "tags",
            item.__dict__["_prefetched_objects_cache"],
            "Tags should be loaded with the item",
        )

    def test_images_are_not_loaded_in_catalog(self):
        response = self.__client.get(reverse("catalog:list-items"))
        items = response.context["items"]
        for item in items:
            self.assertNotIn(
                "images",
                item.__dict__["_prefetched_objects_cache"],
                "Images should be loaded with the item",
            )

    def test_tags_are_loaded_in_catalog(self):
        response = self.__client.get(reverse("catalog:list-items"))
        items = response.context["items"]
        for item in items:
            self.assertIn(
                "tags",
                item.__dict__["_prefetched_objects_cache"],
                "Images should be loaded with the item",
            )

    def test_is_published_not_in_catalog(self):
        response = self.__client.get(reverse("catalog:list-items"))
        items = response.context["items"]
        for item in items:
            self.assertNotIn(
                "is_published",
                item.__dict__,
                "is_published field should not be accessible in the item",
            )


class TestDifferentCatalogPages(TestCase):
    fixtures = ["data.json"]

    def test_unverified_items(self):
        response = self.client.get(reverse("catalog:list-items"))
        items = response.context["items"]
        self.assertEqual(
            len(items),
            5,
            "There should be 5 items in the context",
        )

    def test_friday_items(self):
        # initial
        response = self.client.get(reverse("catalog:friday-items"))
        items = response.context["items"]
        self.assertEqual(
            len(items),
            0,
            "There should be 5 items in the context",
        )

        # change edited at friday
        Item.objects.filter(pk=1).update(
            updated_at=timezone.datetime(
                2025,
                3,
                21,
                0,
                12,
                0,
                tzinfo=timezone.get_current_timezone(),
            ),
        )

        # test friday items
        response = self.client.get(reverse("catalog:friday-items"))
        items = response.context["items"]
        self.assertEqual(
            len(items),
            1,
            "There should be 1 item in the context",
        )

    def test_new_items(self):
        Item.objects.create(
            name="Test item",
            text="Test text роскошно",
            is_published=True,
            category=Category.objects.get(pk=1),
        )
        response = self.client.get(reverse("catalog:new-items"))
        items = response.context["items"]
        self.assertEqual(
            len(items),
            1,
            "There should be 1 item in the context",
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


class RatingTests(TestCase):
    fixtures = ["data.json", "users.json"]

    def setUp(self):
        user = User.objects.get(pk=1)
        self.client.force_login(user)

        resp = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.csrf_token = str(resp.context["csrf_token"])

    def test_success_rating(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": 5, "csrfmiddlewaretoken": self.csrf_token},
            follow=True,
        )
        self.assertIn(
            "success",
            response.content.decode(),
            "Response should contain success key",
        )

    def test_negative_number(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": -1, "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_big_number(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": 6, "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_not_integer(self):
        response = self.client.post(
            reverse("catalog:item-detail", args=[1]),
            data={"rating": "a", "csrfmiddlewaretoken": self.csrf_token},
        )
        self.assertIn(
            "error",
            response.content.decode(),
            "Response should contain error key",
        )

    def test_form_if_not_authentificated(self):
        self.client.logout()
        response = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.assertIsNone(
            response.context["form"],
            "Rating form should null in context",
        )

    def test_form_if_authentificated(self):
        response = self.client.get(reverse("catalog:item-detail", args=[1]))
        self.assertIn(
            "form",
            response.context,
            "Rating form should be in context",
        )

    def test_feedback_deletion(self):
        rate = UserRate.objects.create(
            user=User.objects.get(pk=1),
            item=Item.objects.get(pk=1),
            rate=5,
        )
        self.client.post(
            reverse("catalog:delete-rate", args=[rate.item.pk]),
        )
        self.assertFalse(
            UserRate.objects.filter(pk=rate.pk).exists(),
            "Rate should be deleted",
        )
