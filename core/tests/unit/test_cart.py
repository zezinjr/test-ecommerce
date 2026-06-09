from django.test import TestCase
from django.contrib.auth.models import User

from core.models import (
    Category,
    Product,
    Cart,
    CartItem
)


class CartModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="edu",
            password="123"
        )

        self.cart = Cart.objects.create(
            user=self.user
        )

        category = Category.objects.create(
            name="Eletrônicos"
        )

        self.product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=category
        )

    def test_add_item(self):

        item = CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )

        self.assertEqual(
            item.quantity,
            2
        )

    def test_cart_total(self):

        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )

        self.assertEqual(
            self.cart.total,
            10000
        )

    def test_remove_item(self):

        item = CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=1
        )

        item.delete()

        self.assertEqual(
            self.cart.items.count(),
            0
        )