from django.test import TestCase
from django.contrib.auth.models import User

from core.models import (
    Cart,
    CartItem,
    Product,
    Category,
)


class CartTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="edu",
            password="123456"
        )

        self.category = Category.objects.create(
            name="Eletrônicos"
        )

        self.product = Product.objects.create(
            name="Mouse",
            description="Mouse Gamer",
            price=100,
            stock=20,
            category=self.category
        )

        self.cart = Cart.objects.create(
            user=self.user
        )

    def test_cart_total(self):

        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )

        self.assertEqual(
            self.cart.total,
            200
        )