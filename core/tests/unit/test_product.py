from django.test import TestCase
from django.core.exceptions import ValidationError

from core.models import Category, Product


class ProductModelTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Eletrônicos"
        )

    def test_create_valid_product(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=self.category
        )

        self.assertEqual(
            product.name,
            "Notebook"
        )

    def test_product_without_name(self):

        product = Product(
            description="Dell",
            price=5000,
            stock=10,
            category=self.category
        )

        with self.assertRaises(
            ValidationError
        ):
            product.full_clean()

    def test_product_without_category(self):

        product = Product(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10
        )

        with self.assertRaises(
            ValidationError
        ):
            product.full_clean()

    def test_product_available(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=self.category
        )

        self.assertTrue(
            product.available
        )

    def test_product_without_stock(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=0,
            category=self.category
        )

        self.assertFalse(
            product.available
        )

    def test_product_str(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=self.category
        )

        self.assertEqual(
            str(product),
            "Notebook"
        )