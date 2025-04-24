from http import HTTPStatus

from django.test import Client, TestCase
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone

from catalog.models import Category, Item


__all__ = ()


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
