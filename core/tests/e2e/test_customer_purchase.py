def test_complete_checkout_flow(self):

    cart = Cart.objects.create(
        user=self.user
    )

    CartItem.objects.create(
        cart=cart,
        product=self.product,
        quantity=1
    )

    order = Order.objects.create(
        user=self.user,
        address=self.address,
        payment_method="PIX",
        total_amount=cart.total
    )

    self.assertEqual(
        order.total_amount,
        cart.total
    )