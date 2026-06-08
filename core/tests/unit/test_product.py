from django.test import TestCase

from core.models import (
    Product,
    Category,
)


class ProductModelTest(TestCase):

    def setUp(self):

        self.category = Category.objects.create(
            name="Eletrônicos"
        )

    def test_product_is_available(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=self.category,
        )

        self.assertTrue(product.available)

    def test_product_without_stock(self):

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=0,
            category=self.category,
        )

        self.assertFalse(product.available)