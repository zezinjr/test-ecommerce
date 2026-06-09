from django.test import TestCase
from django.contrib.auth.models import User

from core.models import (
    Category,
    Product,
    Cart,
    CartItem,
    Address,
    Order
)


class CheckoutPixE2ETest(TestCase):

    def test_complete_flow(self):

        user = User.objects.create_user(
            username="edu"
        )

        category = Category.objects.create(
            name="Eletrônicos"
        )

        product = Product.objects.create(
            name="Notebook",
            description="Dell",
            price=5000,
            stock=10,
            category=category
        )

        cart = Cart.objects.create(
            user=user
        )

        CartItem.objects.create(
            cart=cart,
            product=product,
            quantity=1
        )

        address = Address.objects.create(
            user=user,
            cep="69000-000",
            street="Rua A",
            number="10",
            district="Centro",
            city="Manaus",
            state="AM"
        )

        order = Order.objects.create(
            user=user,
            address=address,
            payment_method="PIX",
            total_amount=cart.total
        )

        time.sleep(2)

        self.assertEqual(
            order.total_amount,
            cart.total
        )