from django.test import TestCase

from core.models import OrderItem


class OrderItemTest(TestCase):

    def test_subtotal_calculation(self):

        item = OrderItem(
            quantity=3,
            unit_price=100
        )

        item.subtotal = (
            item.quantity *
            item.unit_price
        )

        self.assertEqual(
            item.subtotal,
            300
        )