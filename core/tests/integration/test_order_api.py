from django.contrib.auth.models import User

from rest_framework.test import APITestCase

from core.models import Address


class OrderApiTest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="edu",
            password="123456"
        )

        self.address = Address.objects.create(
            user=self.user,
            cep="69000000",
            street="Rua Teste",
            number="123",
            district="Centro",
            city="Manaus",
            state="AM"
        )

    def test_create_order(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            "/api/orders/",
            {
                "user": self.user.id,
                "address": self.address.id,
                "payment_method": "PIX",
                "total_amount": 100
            },
            format="json"
        )

        print("STATUS:", response.status_code)
        print("DATA:", response.data)

        self.assertEqual(
            response.status_code,
            201
        )