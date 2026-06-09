from django.test import TestCase
from django.contrib.auth.models import User

from core.models import (
    Address,
    Order,
    PaymentMethod
)


class OrderModelTest(TestCase):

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

    def test_order_pix(self):

        order = Order.objects.create(
            user=self.user,
            address=self.address,
            payment_method=PaymentMethod.PIX,
            total_amount=100
        )

        self.assertEqual(
            order.payment_method,
            PaymentMethod.PIX
        )

    def test_order_default_status(self):

        order = Order.objects.create(
            user=self.user,
            address=self.address,
            payment_method=PaymentMethod.PIX,
            total_amount=100
        )

        self.assertEqual(
            order.status,
            "PENDING"
        )