from rest_framework.test import APITestCase
from django.contrib.auth.models import User

from core.models import Address


class OrderApiTest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="edu"
        )

        self.address = Address.objects.create(
            user=self.user,
            cep="69000-000",
            street="Rua A",
            number="10",
            district="Centro",
            city="Manaus",
            state="AM"
        )

    def test_create_order(self):

        response = self.client.post(
            "/api/orders/",
            {
                "user": self.user.id,
                "address": self.address.id,
                "payment_method": "PIX",
                "total_amount": "100.00"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            201
        )

    def test_order_without_address(self):

        response = self.client.post(
            "/api/orders/",
            {
                "user": self.user.id,
                "payment_method": "PIX",
                "total_amount": "100.00"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            400
        )