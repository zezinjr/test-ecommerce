from rest_framework.test import APITestCase

from core.models import (
    Product,
    Category,
)


class ProductApiTest(APITestCase):

    def setUp(self):

        self.category = Category.objects.create(
            name="Eletrônicos"
        )

        Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=self.category
        )

    def test_list_products(self):

        response = self.client.get(
            "/api/products/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_search_product(self):

        response = self.client.get(
            "/api/products/?search=Notebook"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            len(response.data),
            1
        )