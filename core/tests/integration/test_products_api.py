from rest_framework.test import APITestCase

from core.models import (
    Category,
    Product
)


class ProductApiTest(APITestCase):

    def setUp(self):

        self.category = Category.objects.create(
            name="Eletrônicos"
        )

        self.product = Product.objects.create(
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

    def test_search_product(self):

        response = self.client.get(
            "/api/products/?search=Notebook"
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_filter_category(self):

        response = self.client.get(
            f"/api/products/?category={self.category.id}"
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_product_detail(self):

        response = self.client.get(
            f"/api/products/{self.product.id}/"
        )

        self.assertEqual(
            response.status_code,
            200
        )